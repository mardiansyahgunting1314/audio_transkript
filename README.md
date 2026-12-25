# Audio Transkript

[![CI](https://github.com/mardiansyahgunting1314/audio_transkript/actions/workflows/ci.yml/badge.svg)](https://github.com/mardiansyahgunting1314/audio_transkript/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/mardiansyahgunting1314/audio_transkript/blob/main/notebooks/audio_transkript.ipynb)

A small Python utility that transcribes audio files into a Word (`.docx`) transcript with an automatic extractive summary. Long recordings are split into 45-second segments, each segment is transcribed, and the result is saved as a structured document with timestamps, key terms, and the full transcript.

> **Note:** Transcription uses the `SpeechRecognition` package's default Google Web Speech API backend and requires an internet connection. Quality depends on audio clarity and the recognition service.

## Features

- **Chunked transcription** — splits long audio into 45-second segments to handle longer recordings.
- **Timestamped transcript** — each segment is labeled with start/end timestamps.
- **Automatic extractive summary** — picks representative passages across the recording and lists frequent key terms.
- **Word output** — generates a `.docx` report (title, summary, key terms, full transcript).
- **Multiple formats** — supports common audio formats via `pydub` + `ffmpeg` (e.g. `.m4a`, `.mp3`, `.wav`, `.flac`, `.ogg`).
- **Configurable language** — set a BCP-47 language tag (default: `id-ID`).
- **CLI + notebook** — run from the command line or use the included Jupyter/Colab notebook.

## Quick start (notebook)

The easiest way to try the project is the notebook:

- **Open in Colab:** [notebooks/audio_transkript.ipynb](https://colab.research.google.com/github/mardiansyahgunting1314/audio_transkript/blob/main/notebooks/audio_transkript.ipynb)
- **Notebook in this repo:** [`notebooks/audio_transkript.ipynb`](notebooks/audio_transkript.ipynb)

The notebook guides you through installing dependencies, uploading an audio file, running transcription, and downloading the `.docx` result.

## Requirements

- Python 3.9+
- **ffmpeg** installed and available on your `PATH` (required by pydub for many formats)
- Network access while transcribing (default recognizer uses an online service)

### Install ffmpeg

- **macOS (Homebrew):** `brew install ffmpeg`
- **Ubuntu/Debian:** `sudo apt-get update && sudo apt-get install -y ffmpeg`
- **Windows:** install ffmpeg and add its `bin` folder to your `PATH`

Verify:

```bash
ffmpeg -version
```

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/mardiansyahgunting1314/audio_transkript.git
   cd audio_transkript
   ```

2. Create and activate a virtual environment (recommended):

   **macOS / Linux**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install --upgrade pip
   ```

   **Windows (PowerShell)**

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   ```

3. Install Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Transcribe a single file

```bash
python code/main.py path/to/audio.m4a path/to/output.docx
```

Optional language (BCP-47 tag), for example US English:

```bash
python code/main.py interview.wav transcript.docx --language en-US
```

Control the number of summary passages:

```bash
python code/main.py interview.wav transcript.docx --language en-US --summary-points 12
```

If the output path is omitted, the `.docx` is written to the current working directory using the audio file name:

```bash
python code/main.py interview.wav
```

### Batch mode (folder-based)

Running with no arguments processes audio files from `audio/` and writes `.docx` files to `docx/`:

```bash
python code/main.py
```

- Input folder: `audio/` (create it locally; audio files are gitignored)
- Output folder: `docx/` (gitignored)
- Existing outputs are skipped (delete an existing `.docx` to regenerate it)

### CLI options

```bash
python code/main.py --help
```

| Option | Description | Default |
|---|---|---|
| `input` | Path to an audio file (omit for batch mode) | — |
| `output` | Output `.docx` path (single-file mode) | `<input-name>.docx` |
| `--language` | BCP-47 language tag for recognition | `id-ID` |
| `--summary-points` | Number of passages in the extractive summary | `10` |

## Output

The generated `.docx` contains:

- source file name, duration, and recognized-segment count
- an **automatic extractive summary** (representative passages in chronological order)
- **key terms** (frequent content words)
- a **full timestamped transcript** (with markers for segments where no speech was recognized)

## Project structure

```text
.
├── .github/workflows/ci.yml      # Basic CI (syntax + CLI smoke test)
├── code/
│   └── main.py                   # Transcription CLI and classes
├── notebooks/
│   └── audio_transkript.ipynb    # Colab-friendly notebook version
├── tests/                        # Unit tests (no network needed)
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── requirements.txt
└── TODO.md
```

Local (gitignored) working folders:

- `audio/` — place audio files here for batch mode
- `docx/` — generated transcripts
- `audio_input/` / `venv/` / `.venv/` — local-only

## How it works

1. Audio is loaded with `pydub` (via `ffmpeg`) and normalized to mono 16 kHz.
2. The recording is split into fixed 45-second chunks.
3. Each chunk is transcribed with `speech_recognition` using the selected language.
4. An offline extractive summary scores passages by frequent content words and selects representative passages across the recording.
5. A `.docx` report is written with `python-docx`.

In `code/main.py` these steps are handled by `SpeechTranscriber`, `ExtractiveSummarizer` and `WordReportWriter`, coordinated by `TranscriptionJob`.

## Tests

```bash
python -m unittest discover -s tests
```

## Limitations

- Requires a stable internet connection for the default cloud-based recognition.
- Transcription accuracy depends on audio quality, accents, and the recognition service.
- The summary is extractive (selects passages) rather than abstractive (it does not rewrite content).
- No speaker diarization (speaker labels) is included.
- Large files are processed sequentially in fixed-size chunks.

## Roadmap

See [`TODO.md`](TODO.md) for planned improvements.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
