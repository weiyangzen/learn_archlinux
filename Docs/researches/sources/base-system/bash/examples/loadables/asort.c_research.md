# Research: sources/base-system/bash/examples/loadables/asort.c

## Purpose
Adds `asort` builtin for sorting indexed arrays in place, and producing sorted index/key lists from indexed or associative arrays.

## Important Symbols/Config
- Flags: `-n` numeric sort (`strtod`), `-r` reverse, `-i dest source` key/index extraction mode.
- `sort_element` captures value plus source element/key metadata.
- `sort_inplace` rewires Bash internal doubly-linked array element chain.
- `sort_index` builds destination indexed array of sorted keys/indices.

## Dependencies
- Bash array internals (`ARRAY`, `ARRAY_ELEMENT`, associative hash buckets).
- `qsort`, locale-aware `strcoll` for string ordering.

## Integration Role
Provides a shell-native sortable array primitive absent in core builtin set.

## Risks
- In-place linked-list rewiring is sensitive to structural invariants; corruption checks are minimal.
- Numeric mode uses `strtod` without strict validation for malformed values.
- Associative arrays are not sortable in place by design.

## Study Notes
Useful example of manipulating Bash variable internals directly, beyond public shell syntax.
