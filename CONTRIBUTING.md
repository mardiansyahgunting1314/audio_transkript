# Contributing

Thanks for your interest in improving Audio Transkript.

## Getting started

1. Fork the repository and clone your fork.
2. Create a virtual environment and install dependencies:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Make sure `ffmpeg` is installed and available on your `PATH`.

## Making changes

- Keep changes focused and easy to review.
- Follow the existing code style in `code/main.py` (type hints, clear function names, small functions).
- Update `README.md` when you change user-facing behavior or CLI options.
- Do not commit audio files, generated `.docx` outputs, or local environment folders (see `.gitignore`).

## Testing your change

Before opening a pull request, at minimum run:

```bash
python -m py_compile code/main.py
python code/main.py --help
python -m unittest discover -s tests
```

If you have a small sample audio file locally, also do a quick end-to-end run:

```bash
python code/main.py path/to/sample.m4a sample.docx --language id-ID
```

## Reporting issues

When reporting a bug, please include:
- your OS and Python version
- the command you ran
- the full error output
- the audio format you used (do not attach private recordings)

## Pull requests

- Describe what changed and why.
- Link the related issue when applicable.
- Keep PRs small when possible.
