# Research: sources/base-system/attr/po/update-potfiles

## Purpose
Maintainer helper script that regenerates `po/POTFILES.in` from source tree file discovery.

## Important symbols/config
- Shebang: `#!/bin/sh -e` (exit on error).
- Emits a provenance header line into generated file.
- Scans `include`, `libattr`, `libmisc`, `tools` for `*.[ch]`.
- Excludes `include/config.h` and enforces deterministic ordering via `LC_ALL=C sort`.

## Dependencies
- Requires standard POSIX tools: `find`, `grep`, `sort`, shell redirection.
- Output consumed by gettext extraction pipeline.

## Integration role
Keeps translatable source file manifest aligned with codebase changes.

## Risks
- New translatable files outside listed directories/extensions are silently missed.
- `grep -v include/config.h` is pattern-based and could overmatch similarly named paths.

## Study notes
- Minimal script with high impact on translation completeness.
