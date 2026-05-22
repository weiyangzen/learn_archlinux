# filelist.h Research

## Purpose
Declares internal filelist difference/intersection/sort functions.

## Important Symbols And Config
- `_alpm_filelist_difference`
- `_alpm_filelist_intersection`
- `_alpm_filelist_sort`
- Include guard: `ALPM_FILELIST_H`

## Dependencies
- Includes `alpm.h`.

## Integration Role
- Utility API consumed by transaction/conflict code.

## Risks
- Returned lists contain borrowed payload pointers; callers must free nodes, not payload strings.

## Study Notes
- Minimal interface; behavior details are in `filelist.c`.
