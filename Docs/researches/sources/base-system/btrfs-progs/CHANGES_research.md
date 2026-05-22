# Research: sources/base-system/btrfs-progs/CHANGES

## Purpose
Primary historical changelog for btrfs-progs releases and point releases.

## Important Symbols/Config
- 158 release headers from `btrfs-progs-3.12 (2013-11-25)` through `btrfs-progs-7.0 (2026-05-09)`.
- Includes skipped release markers (for example 6.18, 6.4, 5.8, 5.5, 4.18, 3.15, 3.13).
- Flags a known bad release: `btrfs-progs-4.1.1 ... -- Do not use this version!`.
- Recent highlights: remap-tree experimental support, block-group-tree defaults, offline resize/device stats improvements, extensive check/mkfs/scrub/convert fixes.

## Dependencies
- Cross-references user docs/RTD release notes and release process.

## Integration Role
Serves as release provenance and compatibility context for operators, packagers, and developers.

## Risks
- Very large manual changelog can drift from code reality if entries are missed.
- “Skipped” tags and backfilled point releases require careful interpretation during bisects.

## Study Notes
When debugging regressions, start with version band around affected command (`mkfs`, `check`, `convert`, `scrub`) and scan adjacent point releases first.
