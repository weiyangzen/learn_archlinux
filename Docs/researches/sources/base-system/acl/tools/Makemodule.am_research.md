# Research: sources/base-system/acl/tools/Makemodule.am

## Purpose
Defines Automake build wiring for ACL command-line tools in this subtree.

## Important symbols/config
- `tools_ldadd = libacl.la libmisc.la $(LTLIBINTL)` centralizes link deps.
- Declares 3 binaries via `bin_PROGRAMS`: `chacl`, `getfacl`, `setfacl`.
- Source mappings:
  - `chacl_SOURCES = tools/chacl.c`
  - `getfacl` includes `getfacl.c` + `user_group.[ch]`
  - `setfacl` includes parser/sequence/apply modules (`parse`, `sequence`, `do_set`).

## Dependencies
- Internal libs: `libacl.la`, `libmisc.la`.
- i18n link var: `$(LTLIBINTL)`.

## Integration role
This file is the tool-layer manifest tying together shared ACL library code and executable entrypoints.

## Risks
- Build list is explicit; forgetting to add new source modules here causes link/build drift.
- `chacl` remains built though feature overlap with `setfacl` is high.

## Study notes
- Good orientation file for understanding module boundaries: `getfacl` consumes name-resolution helpers; `setfacl` consumes parser + command-sequence engine.
