# Research: sources/base-system/btrfs-progs/Documentation/man-index.rst

## Purpose
Index page for generated Btrfs manual pages.

## Important symbols/config
- Single `toctree` listing CLI/topic man sources (`btrfs`, subcommands, `mkfs.btrfs`, `fsck.btrfs`, etc.).
- `maxdepth: 1` keeps index flat and command-centric.

## Dependencies
- Must stay synchronized with available man-source RST files and `conf.py` `man_pages` mapping.

## Integration role
- Navigation hub for users focused on command reference rather than topical chapters.

## Risks
- Divergence from `man_pages` table can create orphaned or missing docs.
- Renamed command files require coordinated update here.

## Study notes
- Treat this index and `conf.py` man mapping as a pair during refactors.
