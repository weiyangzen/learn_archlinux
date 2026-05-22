# Research: sources/base-system/bash/stringlib.c

## Purpose
Implements shared string and string-list utility routines used by parser, completion, and option-handling code.

## Important symbols/config
- Alist lookup helpers:
  - `find_string_in_alist` (exact/pattern)
  - `find_token_in_alist`
  - `find_index_in_alist`
- Core string operations:
  - `substring`
  - `strsub` (pattern replacement, first/all)
  - `strcreplace` (char replacement with optional glob-quoting semantics)
  - `strip_trailing`
  - `str_firstdiff`, `str_lastsame`
  - `xbcopy` wrapper
- Feature gates: `EXTENDED_GLOB`, optional `INCLUDE_UNUSED` for `strip_leading`.

## Dependencies
- Uses `shell.h`, `pathexp.h`, glob/strmatch helpers, and shell allocation macros.

## Integration role
- Utility layer reused broadly (e.g., completion filtering/substitution, option tables, text normalization).

## Risks
- `strsub`/`strcreplace` reallocation logic depends on careful size accounting.
- Quoting/globbing behavior in `strcreplace` can impact completion and expansion correctness.

## Study notes
- `strcreplace` supports backslash-escape-aware replacement and optional quoting of replacement text for glob safety.
