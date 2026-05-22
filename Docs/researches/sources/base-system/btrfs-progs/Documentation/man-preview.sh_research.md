# Research: sources/base-system/btrfs-progs/Documentation/man-preview.sh

## Purpose
CI utility to render generated man pages into plain terminal text wrapped in HTML `<details>` blocks.

## Important symbols/config
- Input: `.rst` source path; output: markdown-like fenced block with `man -P cat` text.
- Resolves page file from `_build/man`; special-case for `btrfs-man5` -> `btrfs.5`.
- Uses fixed `COLUMNS=120` for stable wrapping.

## Dependencies
- POSIX shell tooling plus `find`, `basename`, `man` command availability.
- Requires prior man build artifacts (`make man`).

## Integration role
- Enables lightweight preview of manpage rendering in CI summaries and review workflows.

## Risks
- Depends on local man formatting behavior; output can vary by environment.
- Silent exits on missing artifacts reduce observability of build failures.

## Study notes
- If adopted in strict CI, add explicit diagnostics when target man page is absent.
- Keep `btrfs-man5` special-case documented when changing naming conventions.
