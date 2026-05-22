# Research: sources/base-system/bash/lib/readline/doc/rluserman.vrs

## Purpose
Alphabetically sorted variable index for Readline documentation.

## Important Symbols / Config
- Organized by `\initial` groups with `\entry{\code {var}}{page}` records.
- Includes key completion/history/display tuning variables documented in the manual.

## Dependencies
- Sorted output derived from `rluserman.vr` during Texinfo index processing.

## Integration Role
Reader-facing index that improves discoverability of configuration variables without scanning full chapter text.

## Risks
- Sorting/collation differences across toolchains may perturb order.
- Generated content should not be edited directly.

## Study Notes
- Useful quick reference for operational tuning priorities (`completion-*`, `history-*`, mode-display variables).
