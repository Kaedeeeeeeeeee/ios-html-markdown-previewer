# Website

Static site for https://htmlpreview.zhangshifeng.dev (Japanese, English, Simplified Chinese).

- `content/*.py`: the copy for each language. Edit here, not in the generated HTML.
- `build.py`: writes `public/`. Run it after every copy change and commit the result. Update `UPDATED` when the pages change.
- `check.py`: checks links, hreflang pairs, canonicals, the sitemap and structured data.
- `public/`: the only directory that `.github/workflows/website.yml` publishes.
- `content/guides_ja.py`: the Japanese guide articles. `build.py` turns each entry into `/ja/guide/<slug>/` and adds it to the guide index and the sitemap. Give every article its own `guide_<topic>` ct value.

`docs/` contains internal material, so GitHub Pages must use the "GitHub Actions" source, never "Deploy from a branch".

Screenshots come from `docs/aso/2026-10-07-duo/materials/sources`, resized only. Claims on the pages describe app version 1.9.0; check them again when limits, formats or preview modes change.
