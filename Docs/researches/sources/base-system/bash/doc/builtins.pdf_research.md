# Research: sources/base-system/bash/doc/builtins.pdf

## Purpose
`builtins.pdf` is a generated PDF manual artifact for Bash builtins, intended for distribution/reading rather than source editing.

## Metadata and provenance
- Path: `sources/base-system/bash/doc/builtins.pdf`
- Size: `143906` bytes
- Type: `PDF document, version 1.4` (binary)
- Producer chain: `groff 1.23.0` + `gropdf 1.23.0`
- Pages: `30`
- Page size: US Letter (`612 x 792 pts`)
- Created/modified: `Fri May 30 20:52:48 2025 CST`
- Encryption/active content: none (`Encrypted: no`, `JavaScript: no`)

## Important symbols/config
- No inspectable source symbols in binary form.
- Build provenance implies roff/man-style source pipeline (likely from Bash docs/manpages) into final PDF.

## Dependencies
- Runtime/document consumer dependency: a PDF reader.
- Build-time provenance dependencies (inferred): `groff`, `gropdf`, and upstream builtins documentation sources.

## Integration role
- Serves as packaged reference documentation in `sources/base-system/bash/doc` alongside text/man variants (`rbash.*`, `fdl.*`).
- Useful for offline/manual distribution where formatted output is preferred over editable text.

## Risks
- Binary doc is harder to diff/review in version control than text sources.
- Potential drift risk if source manpages change but PDF is not regenerated.
- Accessibility/searchability can be poorer than plain text depending on generation settings.

## Study notes
- For behavioral or policy details, prefer corresponding text sources (`*.0`, `*.1`, `fdl.*`) for easier grep/diff.
- Treat this file as a release artifact; audit freshness via creation timestamp and neighboring source revisions.
