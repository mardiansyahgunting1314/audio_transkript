# Roadmap / TODO

A short checklist of maintenance and improvement ideas for this repository.

## Done

- [x] `requirements.txt` with pinned dependency ranges
- [x] `.gitignore` for local audio/output/env artifacts
- [x] README rewritten (English, usage, structure, limitations)
- [x] `code/main.py` refactored (CLI args, single-file + batch mode)
- [x] `LICENSE` (MIT)
- [x] `CONTRIBUTING.md`
- [x] GitHub Actions CI (syntax + CLI smoke test)
- [x] Jupyter/Colab notebook (`notebooks/audio_transkript.ipynb`)
- [x] GitHub Release with notebook link

## Next ideas

- [ ] Add automated tests for chunking, summarization, and document export
- [ ] Add optional offline/local transcription backend (e.g. Whisper) behind a flag
- [ ] Add speaker diarization / speaker labels
- [ ] Export formats beyond `.docx` (e.g. `.txt`, `.srt`, `.json`)
- [ ] Add a small sample audio + expected output for demos (non-sensitive)
- [ ] Package as an installable CLI (`pyproject.toml` / console script entry point)
