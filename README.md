# Portfolio

My personal website, built with a small static site generator in Python.

All the text lives in `content.toml`. `build.py` checks that nothing is missing, fills in the Jinja2 template, and writes the finished site to `dist/`. The design is based on the Indian inland letter, a single blue sheet that folds into its own envelope.

## Run it locally

Needs Python 3.11 or newer.

```
pip install -r requirements.txt
python build.py
python -m http.server --directory dist
```

Then open http://localhost:8000.

## Change the content

Edit `content.toml` and build again. If a field is missing, the build stops and names it.

## Test

```
python -m unittest discover tests
```

## Publish

Every push to `main` tests, builds and publishes the site with GitHub Actions. This needs one setting: in the repository, open Settings, then Pages, and set Source to GitHub Actions.

## Fonts

Anek Latin, Bangla and Devanagari by Ek Type, under the SIL Open Font License (`static/fonts/OFL.txt`).
