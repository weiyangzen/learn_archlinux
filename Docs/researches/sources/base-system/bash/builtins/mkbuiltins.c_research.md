# Research: sources/base-system/bash/builtins/mkbuiltins.c

## Purpose
Generator tool that parses `.def` builtin source files and emits build artifacts (`builtins.c`, extern declarations, long-doc arrays, optional texinfo/helpfiles).

## Important symbols and config
- Entry point: `main` with flags such as `-externfile`, `-structfile`, `-includefile`, `-noproduction`, `-nofunctions`, `-document`, `-documentonly`, `-H`, `-S`, `-D`.
- Core models:
  - `ARRAY` dynamic container
  - `BUILTIN_DESC` metadata (`name`, `function`, `shortdoc`, `docname`, `longdoc`, `dependencies`, flags)
  - `DEF_FILE` per-input parser context.
- Directive dispatch table (`handlers`) for `$BUILTIN`, `$FUNCTION`, `$SHORT_DOC`, `$DEPENDS_ON`, `$PRODUCES`, `$END`, etc.
- Output routines:
  - `write_builtins`, `write_longdocs`, `write_file_headers/footers`
  - `write_documentation` (string arrays, texinfo, plaintext)
  - conditional emit wrappers `write_ifdefs`/`write_endifs`.
- Builtin classification tables: special/assignment/localvar/POSIX/arrayref builtins.

## Dependencies
- Build tool, not runtime builtin.
- Uses filesystem and C stdlib heavily; portability shims for `rename` and cross-compiling cases.
- Assumes `.def` grammar and directive discipline.

## Integration role
Single source-of-truth compiler for builtin registry and help metadata. It controls emitted builtin flags that affect shell search semantics and parser/runtime behavior.

## Risks and edge cases
- Parser is line-based and mutates input buffer in place; malformed directives can produce cascading errors.
- Global state (`building_builtin`, `saved_builtins`) means order sensitivity and limited reentrancy.
- Output staging uses temporary struct filename + rename, but other outputs are direct writes.
- Help/doc formatting logic has many mode branches (`single_longdoc_strings`, `separate_helpfiles`, i18n wrappers).

## Study notes
- Any change to `.def` directive semantics requires synchronized updates here and in build scripts.
- Audit emitted builtin flags carefully; they influence command resolution and assignment handling at runtime.
- Compare generated artifacts in CI to detect accidental ordering/format churn.
