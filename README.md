# Fundamentals of Signal Processing

An interactive introduction to signal processing with Python, with an eye toward
biomedical signals (EEG) and speech. Chapters are [marimo](https://marimo.io)
notebooks published as a static book with
[marimo-book](https://github.com/ljchang/marimo-book). Interactive chapters run
in the browser via Pyodide, and widgets come from
[wigglystuff](https://github.com/koaning/wigglystuff).

**Read online:** https://franciscomendozalara.github.io/fundamentals_of_signal_processing/

## Layout

```
book.yml                  # book config: TOC, theme, render modes
content/                  # chapters (.py marimo notebooks, .md pages)
.github/workflows/        # build on PRs, deploy to GitHub Pages on main
legacy/                   # first-edition material, being ported chapter by chapter
```

## Development

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync --group docs                          # install everything
uv run marimo edit content/ch06_aliasing.py   # edit a chapter
uv run marimo-book serve                      # live-reload preview at http://127.0.0.1:8000
uv run marimo-book build --strict             # build the static site into _site/
```

### Adding a chapter

1. Port the material into `content/chNN_topic.py` as a marimo notebook.
2. Add it to the `toc:` in `book.yml`. Use `mode: wasm` if its widgets need to
   re-run Python in the browser. Only use packages that Pyodide ships, or
   pure-Python ones.
3. Check with `uv run marimo check content/` and `uv run marimo-book build --strict`.

## Deployment

Pushes to `main` build and deploy via `.github/workflows/deploy.yml`. One-time
setup: in the repository's **Settings → Pages**, set **Source** to **GitHub Actions**.

## License

MIT. See [LICENSE](LICENSE).
