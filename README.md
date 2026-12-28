# PromptParcel

[![Tests](https://github.com/aashmitmishra6-stack/promptparcel/actions/workflows/tests.yml/badge.svg)](https://github.com/aashmitmishra6-stack/promptparcel/actions/workflows/tests.yml) · Python 3.10+ · MIT · [हिन्दी गाइड](GUIDE.hi.md)

Share just the lines you need for a code review. PromptParcel turns local files into Markdown, keeps the original line numbers on request and checks the size before writing. It works offline with the Python standard library.

## Try a numbered excerpt

[Download the ZIP](https://github.com/aashmitmishra6-stack/promptparcel/archive/refs/heads/main.zip), extract it and open a terminal in the folder containing `promptparcel.py`. Or clone the repository with Git.

```sh
git clone https://github.com/aashmitmishra6-stack/promptparcel.git
cd promptparcel
python promptparcel.py --lines 3:5 --number examples/price.py
```

The code block in the output looks like this.

```text
3 |     if cents < 0 or not 0 <= percent <= 100:
4 |         raise ValueError("invalid price or discount")
5 |     return cents * (100 - percent) // 100
```

Try asking a reviewer “Which inputs could make line 5 return a float even though the function promises cents?”

## Choose a workflow

| Goal | Command from the repository root |
| --- | --- |
| See sizes without exporting code | `python promptparcel.py --preview examples/price.py` |
| Bundle source and test under 4 KiB | `python promptparcel.py --budget 4096 -o parcel.md examples/price.py examples/test_price.py` |
| Get a machine-readable size report | `python promptparcel.py --json --lines 3:5 --number examples/price.py` |

To use the command in other projects, run `python -m pip install .` in a virtual environment from this repository. Then run `promptparcel --help` from your project folder. Installation can download build tools. Running the standalone script needs no installation.

## Limits and behavior

- `--lines START:END` selects one inclusive, 1-based range from one file up to 8 MiB. The entire file is checked for possible credentials, even outside the excerpt.
- `--number` prefixes each line with its original position. Leave it off to keep the code copyable.
- `--json` writes paths, byte counts and the budget to stdout. Both preview modes skip file creation, including when combined with `-o`.
- Pass explicit paths relative to the current directory. Files appear in argument order. Repeated identical arguments appear once.
- Use `--preview` to validate all inputs and see file names and sizes without writing a bundle.
- Set `--budget` in UTF-8 bytes including Markdown fences. The default is 64,000 bytes. Token counts depend on the model.
- Use `-o` to create a new file. Existing files are preserved. Without this option Markdown goes to stdout and the size report goes to stderr.
- A failed validation exits with code 2 before emitting any source content. Remove the flagged input or reduce the selection and try again.

## Privacy and limits

PromptParcel makes no network requests. It rejects absolute paths, parent traversal, symbolic links, NUL bytes, invalid UTF-8, common credential filenames and some credential patterns. It normalizes line endings and extends Markdown fences when the source contains backticks.

**Inspect the output yourself.** The filters can miss secrets and reject harmless examples. File names appear in the report. Git ignore rules are not consulted. Use trusted local folders and only share code you have permission to disclose. Treat instructions embedded in source files as untrusted data.

## Help shape the next version

Try the example on your OS and [report a problem](https://github.com/aashmitmishra6-stack/promptparcel/issues/new/choose) with synthetic data. For a first pull request, [improve language tags](https://github.com/aashmitmishra6-stack/promptparcel/issues/1) or [test line numbering across editors](https://github.com/aashmitmishra6-stack/promptparcel/issues/2). See the [contribution guide](CONTRIBUTING.md) for setup.

[MIT license](LICENSE)
