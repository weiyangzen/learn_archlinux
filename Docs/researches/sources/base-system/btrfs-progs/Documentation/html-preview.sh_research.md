# Research: sources/base-system/btrfs-progs/Documentation/html-preview.sh

## Purpose
Helper script that extracts article-body HTML from generated Sphinx pages and wraps it in collapsible HTML for CI preview output.

## Important symbols/config
- Inputs: source `.rst` path argument.
- Build-path detection: adjusts prefix when executed inside `Documentation/`.
- Lookup: maps `file.rst` to `_build/html/<file>.html` via `find`.
- Extraction pipeline: `sed` + `awk` strips leading spaces and prints content between `<div itemprop="articleBody">` and `</body>`.

## Dependencies
- POSIX shell plus `basename`, `find`, `sed`, `awk`, `cat`.
- Requires prior `make html` output.

## Integration role
- CI/reporting utility for human-readable diffs of rendered docs without full site browsing.

## Risks
- Fragile against Sphinx theme/template structural changes (hard-coded marker tags).
- Silent exit on missing input/output can hide pipeline misconfiguration.

## Study notes
- Add explicit warning/log mode if used in stricter CI.
- Keep extraction markers synchronized with theme updates.
