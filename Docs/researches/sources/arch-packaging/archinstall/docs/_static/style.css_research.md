# Research: sources/arch-packaging/archinstall/docs/_static/style.css

## Purpose
Small Sphinx docs stylesheet override that removes the default max-width constraint from main content area in the Read the Docs theme.

## Important Symbols / Config
- CSS selector: `.wy-nav-content`
- Override: `max-width: none;`
- Full file content is a single rule block:
  - `.wy-nav-content { max-width: none; }`

## Dependencies
- Depends on `sphinx_rtd_theme` DOM/class naming (`.wy-nav-content`).
- Injected via custom template `sources/arch-packaging/archinstall/docs/_templates/layout.html` using:
  - `<link href="{{ pathto("_static/style.css", True) }}" ...>`
- Served from static path configured in `sources/arch-packaging/archinstall/docs/conf.py`:
  - `html_static_path = ['_static']`

## Integration Role
- Theme-level UX customization for documentation readability/layout width.
- Applied globally to docs pages through template extension, not per-page.

## Risks
- Upstream theme class rename would silently break this override.
- Unlimited width can reduce readability on very wide displays and may expose layout edge cases for tables/code blocks.
- Minimal file size means accidental edits are hard to notice without visual regression checks.

## Study Notes
- This is intentionally narrow scope customization; no other style overrides found in this file.
- If further styling is needed, keeping overrides in this file centralizes docs presentation changes.
