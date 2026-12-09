# Fundamentals of Signal Processing

An interactive introduction to signal processing with Python, with an eye
toward biomedical signals such as EEG and speech.

Each chapter is a [marimo](https://marimo.io) notebook. Interactive chapters
run Python directly in your browser: drag the highlighted numbers and the
figures recompute live. No installation required. The first visit downloads
the Python runtime (about 30 MB), and later visits load it from cache.

## Chapters

- [Chapter 6: Sampling, Aliasing, and Reconstruction](ch06_aliasing.md)

More chapters are being ported from the first edition.

## Running locally

```bash
git clone https://github.com/FranciscoMendozaLara/fundamentals_of_signal_processing.git
cd fundamentals_of_signal_processing
uv sync
uv run marimo edit content/ch06_aliasing.py
```
