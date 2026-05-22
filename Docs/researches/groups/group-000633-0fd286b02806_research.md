# Group Research: group-000633-0fd286b02806

## Summary
This group covers Bash parser/globbing internals and related metadata headers under `sources/base-system/bash/`.

- `parse.y` is the dominant implementation unit: grammar, lexer/tokenizer, nested parse state management, prompt decoding, history-aware interactive behavior, and parser error/EOF handling.
- `parser-built` and `parser.h` provide parser interface/ABI surfaces: generated token/YYSTYPE contract and parser-state bit definitions.
- `pathexp.c` and `pathexp.h` implement and expose pathname expansion policy: quoting conversion, glob invocation, ignore filters, and configurable sorting.
- `patchlevel.h` and `pathnames.h.in` are compact metadata/config templates supporting version identity and path defaults.

## Per-file research docs written
1. `Docs/researches/sources/base-system/bash/parse.y_research.md`
2. `Docs/researches/sources/base-system/bash/parser-built_research.md`
3. `Docs/researches/sources/base-system/bash/parser.h_research.md`
4. `Docs/researches/sources/base-system/bash/patchlevel.h_research.md`
5. `Docs/researches/sources/base-system/bash/pathexp.c_research.md`
6. `Docs/researches/sources/base-system/bash/pathexp.h_research.md`
7. `Docs/researches/sources/base-system/bash/pathnames.h.in_research.md`

## Notes
All manifest files were readable text files; no binary/unreadable-file metadata fallback reports were needed for this group.
