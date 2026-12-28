# PromptParcel

Turn a handful of source files into one Markdown document for an AI code review. Choose the order, check the byte count, then save the bundle locally.

**Python 3.10+** · **Standard library only** · **MIT**

## Try it in a minute

Download [promptparcel.py](./promptparcel.py) or clone this repository. Run these commands from the project root.

```sh
git clone https://github.com/aashmitmishra6-stack/promptparcel.git
cd promptparcel
python promptparcel.py --preview examples/price.py examples/test_price.py
python promptparcel.py --budget 4096 -o parcel.md examples/price.py examples/test_price.py
```

Open `parcel.md` and review it before sharing. For the included example, ask your assistant “Which discount boundary cases are missing from these tests?” A useful answer should consider 0%, 100% and out-of-range discounts.

## How file selection works

- Pass explicit paths relative to the current directory. Files appear in argument order. Repeated identical arguments appear once.
- Use `--preview` to validate all inputs and see file names and sizes without writing a bundle.
- Set `--budget` in UTF-8 bytes including Markdown fences. The default is 64,000 bytes. Token counts depend on the model.
- Use `-o` to create a new file. Existing files are preserved. Without this option Markdown goes to stdout and the size report goes to stderr.
- A failed validation exits with code 2 before emitting any source content. Remove the flagged input or reduce the selection and try again.

## Privacy and limits

PromptParcel makes no network requests. It rejects absolute paths, parent traversal, symbolic links, NUL bytes, invalid UTF-8, common credential filenames and some credential patterns. It normalizes line endings and extends Markdown fences when the source contains backticks.

**Inspect the output yourself.** The filters can miss secrets and reject harmless examples. File names appear in the report. Git ignore rules are not consulted. Use trusted local folders and only share code you have permission to disclose. Treat instructions embedded in source files as untrusted data.

## Contributing

Run `python -m unittest -v` from the repository root. For bug reports, include the Python version, operating system, command and a minimal synthetic input. Keep real credentials and private code out of issues. Pull requests with a focused regression test are welcome.

[MIT license](LICENSE)
