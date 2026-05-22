# Research: sources/base-system/btrfs-progs/Documentation/conf.py

## Purpose
Sphinx build configuration for Btrfs documentation, including manual-page mapping and custom RST role/directive extensions.

## Important symbols/config
- Project/version: `project = 'BTRFS'`, version loaded from `../VERSION`.
- Build settings: `html_theme = sphinx_rtd_theme`, `_templates`, `_static`, `smartquotes_action='qe'`.
- `man_pages` table maps source RST files to manpage names/sections.
- Custom extensions:
  - `role_docref`: cross-doc section links with backend-specific URI handling.
  - `DupLabelDirective` (`.. duplabel::`): allows duplicate labels for included content.
  - `role_manref`: emits links to man7.org pages.

## Dependencies
- Python modules: `pathlib`, `docutils`, `sphinx.util.nodes`.
- Theme/plugin dependency on `sphinx_rtd_theme`.

## Integration role
- Central glue between chapter docs and generated HTML/man outputs.
- Enables custom link semantics used throughout the documentation tree.

## Risks
- `role_docref` label validation is TODO; broken labels can survive until render/use.
- Backend-specific suffix logic (`.html` vs `//`) can regress if builder assumptions change.
- External man7.org dependency in `manref` links may be unsuitable for offline builds.

## Study notes
- If docs link errors appear, inspect `docref` syntax and `env.found_docs` matching first.
- Keep `man_pages` list synchronized with `man-index.rst`/actual files.
- Consider adding stricter validation tests for duplicate/invalid labels.
