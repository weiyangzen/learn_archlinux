# Research: sources/arch-packaging/devtools/src/lib/valid-search.sh

## Purpose
Defines supported output formats for `pkgctl search`.

## Important symbols/config
- `valid_search_output_format=(pretty plain json)`.

## Dependencies
- Used by `search.sh` option validation (`in_array` check).

## Integration role
Single-source enum for search formatter compatibility.

## Risks
- Format additions must be synchronized with rendering branches in `search.sh`.

## Study notes
Naming convention differs from other `DEVTOOLS_*` arrays (`valid_search_output_format` is lowercase).
