# Research: sources/arch-packaging/archinstall/docs/_static/logo.png

## Purpose
Primary documentation brand image for the archinstall Sphinx site. `docs/conf.py` sets `html_logo = '_static/logo.png'`, so this asset is the active logo in generated HTML docs.

## Metadata / Provenance
- Source path: `sources/arch-packaging/archinstall/docs/_static/logo.png`
- File size: `34560` bytes
- File type: PNG image data, `529 x 529`, 8-bit RGBA, non-interlaced
- SHA-256: `a49ad0f8ecfb38d149524c332b8b3d3b6521bc9fdfcc3749623da1166a8d94dd`
- Binary signature (first bytes): `89 50 4E 47 0D 0A 1A 0A` (valid PNG magic)

## Dependencies
- Consumed by Sphinx build output via `html_logo` in `sources/arch-packaging/archinstall/docs/conf.py`.
- Must remain inside `_static` because `html_static_path = ['_static']` controls copied static assets.

## Integration Role
- Acts as the canonical logo rendered by the selected Sphinx theme (`sphinx_rtd_theme`) across documentation pages.
- Co-located with editable design sources (`logo.psd`, `logo.pride.psd`) in the same folder, indicating PNG is export artifact used at publish time.

## Risks
- Replacing this file with different dimensions/aspect ratio can produce distorted or oversized branding in docs theme header.
- If removed or renamed without `conf.py` update, docs may build with missing logo reference.

## Study Notes
- This is the only logo explicitly wired in config; pride variant exists but is not configured by default.
- As a binary artifact, provenance tracking via hash is important for review and reproducibility.
