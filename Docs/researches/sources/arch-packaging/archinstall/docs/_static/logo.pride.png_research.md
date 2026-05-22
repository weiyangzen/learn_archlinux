# Research: sources/arch-packaging/archinstall/docs/_static/logo.pride.png

## Purpose
Alternative branded documentation logo (pride-themed variant) stored as a static asset candidate for manual/seasonal branding swaps.

## Metadata / Provenance
- Source path: `sources/arch-packaging/archinstall/docs/_static/logo.pride.png`
- File size: `54075` bytes
- File type: PNG image data, `630 x 630`, 8-bit RGBA, non-interlaced
- SHA-256: `ce96d65e6bf4af833353bb47331d7b5b4dc90d366215d0331a253432d4fc22d6`
- Binary signature (first bytes): `89 50 4E 47 0D 0A 1A 0A` (valid PNG magic)

## Dependencies
- Not referenced directly by current docs config/template grep results.
- Available through `_static` publishing path if linked later by `conf.py` or templates.

## Integration Role
- Functions as a ready-to-use alternate logo alongside default `logo.png` and corresponding PSD source (`logo.pride.psd`).
- Supports branding flexibility without changing repository layout.

## Risks
- Asset drift risk: because it is currently unreferenced, it can become stale relative to active brand guidelines.
- Manual swap risk: replacing `html_logo` with this larger image may require UI validation for theme scaling.

## Study Notes
- Presence of PSD source next to PNG suggests a maintained design workflow; this PNG is a distribution export.
- Keeping digest metadata helps detect accidental binary changes.
