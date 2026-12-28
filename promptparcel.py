"""Pack explicitly selected files into one Markdown document, offline."""

import argparse
import re
import sys
from pathlib import Path

CREDENTIAL_PATTERN = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"(?:gh[pousr]_|github_pat_|sk-)[\w-]{16,}|"
    r"""(?i:\b(?:password|passwd|api[_-]?key|secret|token|access_token)["']?\s*[:=]\s*\S)"""
)
BLOCKED = {".git", ".aws", ".ssh", ".npmrc", ".pypirc", ".netrc",
           "id_rsa", "id_ed25519", "credentials", "credentials.json"}


def section(name, limit):
    path = Path(name)
    if path.anchor or ".." in path.parts or ":" in name:
        raise ValueError("use a relative file inside the current directory")
    for part in path.parts:
        lower = part.lower().rstrip(" .")
        if lower in BLOCKED or lower.startswith(".env") or lower.endswith(
                (".pem", ".key", ".pfx", ".p12", ".jks")):
            raise ValueError("sensitive path")
    label = path.as_posix()
    if not label.isprintable() or chr(96) in label:
        raise ValueError("unsupported file name")
    current = Path.cwd()
    for part in path.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError("symbolic link")
    if not current.resolve().is_relative_to(Path.cwd().resolve()) or not path.is_file():
        raise ValueError("expected a regular file under the current directory")
    with path.open("rb") as source:
        raw = source.read(limit + 1)
    if len(raw) > limit:
        raise ValueError("over budget")
    if b"\0" in raw:
        raise ValueError("binary file")
    body = raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    if CREDENTIAL_PATTERN.search(body):
        raise ValueError("possible secret")
    tick = chr(96)
    longest = max((len(m[0]) for m in re.finditer(tick + "+", body)), default=0)
    fence = tick * max(3, longest + 1)
    lang = re.sub("[^a-z0-9]", "", path.suffix.lower())[:16]
    if body and not body.endswith("\n"):
        body += "\n"
    return f"## {tick}{label}{tick}\n\n{fence}{lang}\n{body}{fence}\n\n".encode()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", help="relative paths, in review order")
    parser.add_argument("--budget", type=int, default=64000, help="maximum UTF-8 bytes")
    parser.add_argument("--preview", action="store_true", help="show only the manifest")
    parser.add_argument("-o", "--output", type=Path, help="create a new Markdown file")
    args = parser.parse_args(argv)
    if args.budget < 1:
        parser.error("budget must be positive")
    bundle = bytearray()
    for name in dict.fromkeys(args.files):
        try:
            block = section(name, args.budget - len(bundle))
            if len(bundle) + len(block) > args.budget:
                raise ValueError("over budget including Markdown")
        except (ValueError, OSError, OverflowError, RuntimeError) as exc:
            parser.error(f"{name!r} failed validation ({exc})")
        bundle.extend(block)
        print(f"{len(block):>8} B  {name}", file=sys.stderr)
    print(f"{len(bundle)} / {args.budget} bytes", file=sys.stderr)
    if args.preview:
        return
    if args.output:
        try:
            with args.output.open("xb") as target:
                target.write(bundle)
        except OSError as exc:
            parser.error(str(exc))
    else:
        sys.stdout.buffer.write(bundle)


if __name__ == "__main__":
    main()
