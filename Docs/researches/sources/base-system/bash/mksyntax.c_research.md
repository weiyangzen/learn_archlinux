# Research: sources/base-system/bash/mksyntax.c

## Purpose
Standalone code generator that emits Bash lexical syntax tables (`sh_syntaxtab`, `sh_syntabsiz`) used for fast per-byte character classification.

## Important symbols
- `wordflags[]`: maps syntax flag bits (`CWORD`, `CSHMETA`, `CSHBRK`, `CQUOTE`, `CGLOB`, `CBLANK`, etc.) to names.
- Builder functions: `addcstr`, `addcchar`, `addblanks`, `load_lsyntax`.
- Output functions: `dump_lflags`, `dump_lsyntax`, plus comments via `cdesc`/`wcomment`.
- CLI entrypoint: `main` with `-d` debug and `-o` output file.

## Dependencies
- Uses `chartypes.h`/`syntax.h` constants and character sets (`shell_meta_chars`, `shell_break_chars`, glob/quote/slashify sets).

## Integration role
Build-time tool (not runtime shell path) that materializes generated C source consumed by lexer/parser builds.

## Risks and study notes
- Locale-independent by design (`C` locale assumptions for blank generation).
- Any mismatch between runtime char-class expectations and generated table requires regenerating artifacts; avoid manual edits of generated outputs.
