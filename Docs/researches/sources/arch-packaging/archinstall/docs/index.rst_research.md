# Research: sources/arch-packaging/archinstall/docs/index.rst

## Purpose
Top-level documentation landing page and toctree router for `archinstall` docs.

## Important symbols/config
- Title: `archinstall Documentation`.
- Intro positioning: describes project as install library with guided installer.
- Feature bullets emphasize sequencing safety, transparent logs (`/var/log/archinstall`), and accessibility/TUI support.
- Four toctrees with explicit captions and depth:
  - Running Archinstall (`installing/guided`)
  - Getting help (`help/known_issues`, `help/report_bug`, `help/discord`)
  - Archinstall as a library (`installing/python`, `examples/python`, `archinstall/plugins`)
  - API Reference (`archinstall/Installer`)

## Dependencies
- Requires all referenced `.rst` targets to exist and build cleanly.
- Driven by `master_doc = 'index'` in `conf.py`.

## Integration role
Defines the primary documentation information architecture and sidebar contents. It is the root node consumed by Sphinx to assemble user and developer documentation flows.

## Risks
- Broken references in toctree entries will fail or degrade builds.
- Feature claims may diverge from actual behavior if product/docs drift.
- `maxdepth` choices influence discoverability; too shallow can hide nested API content.

## Study notes
- This file is the quickest place to inspect doc IA changes across releases.
- Keep feature summary synchronized with real installer capabilities and logging paths.
