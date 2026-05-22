# Research: sources/base-system/bash/support/mkconffiles

## Purpose
Extracts distribution and patchlevel info from `configure` and writes `_distribution` and `_patchlevel` helper files.

## Important symbols/config
- Options: `-s srcdir`, `-d outdir`, `-v`, `-n` (no-create dry-ish mode).
- Reads values by grepping `configure`:
  - `BASHVERS`
  - `BASHPATCH`
- Output files default into source dir unless `-d` specified.

## Dependencies
- Requires existing `${srcdir}/configure`.
- Uses `grep`, `sed`, redirection.

## Integration role
Prepares version marker files for workflows that recreate or package configure-derived metadata.

## Risks
- Fragile parsing: assumes exact variable spellings and assignment patterns in `configure`.
- No strict quoting on output write paths (legacy shell style).

## Study notes
- Primarily release engineering/helper script, not runtime logic.
- Verify generated values against `configure` after autoconf updates.
