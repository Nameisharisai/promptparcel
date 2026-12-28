# Contributing to PromptParcel

[Pick a starter task](https://github.com/aashmitmishra6-stack/promptparcel/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22) or try the quickstart and tell us where you got stuck. Documentation fixes and Hindi translation improvements are welcome.

1. Fork the repository and clone your fork. Create a branch with `git switch -c fix-short-description`.
2. In the project root, use Python 3.10+ to run `python -m unittest -v test_promptparcel examples.test_price`. No development packages are needed.
3. Make one focused change. For a bug, add a small failing example first. Use temporary files and synthetic values. Keep tests portable across Windows and Linux.
4. Run the suite again and try `python promptparcel.py --json --number --lines 3:5 examples/price.py`.
5. Push your branch and open a pull request against main. Link the issue, describe the behavior change and list the checks you ran.

Keep the CLI offline, preserve the byte limit and avoid printing source content in errors or previews. Never attach private source or real credentials to a public report.
