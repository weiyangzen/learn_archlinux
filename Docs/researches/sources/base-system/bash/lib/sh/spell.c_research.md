# Research: sources/base-system/bash/lib/sh/spell.c

## Purpose
Path spelling correction heuristics for directory/name typos.

## Important symbols/config
- `spname(oldname, newname)` walks path components and attempts nearest match.
- `mindist(dir, guess, best)` scans directory entries and picks lowest distance.
- `spdist(cur, new)` distance metric:
  - 0 exact
  - 1 transposition
  - 2 one-char mismatch/add/drop
  - 3 otherwise (hopeless)
- `dirspell(dirname)` returns allocated guessed path or NULL.

## Dependencies
- directory iteration and stat headers.

## Integration role
Supports shell features like directory spelling correction (interactive convenience behavior).

## Risks
- Heuristic can choose unintended similarly named entries.
- Directory scan cost scales with entry count.

## Study notes
Inspired by Kernighan & Pike algorithm patterns; intentionally simple edit-distance model.
