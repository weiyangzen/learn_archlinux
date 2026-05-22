# Research: sources/base-system/bash/builtins/gen-helpfiles.c

## Purpose
Build helper that emits one external help file per builtin from generated builtin tables (`tmpbuiltins.h`/`shell_builtins`).

## Important symbols and config
- Entry point: `main` parses `-noproduction`, `-H`, `-S`.
- Core writer: `write_helpfiles(struct builtin *builtins)`.
- Per builtin output path: `helpfiles/<handle>` where `handle` field acts as filename token.
- Writes only first long-doc string: `write_documentation(helpfp, b.long_doc[0], 4)`.

## Dependencies
- Build-time linkage expectation: specially-generated builtins table with populated `long_doc` and `handle`.
- Uses POSIX file APIs (`mkdir`, `fopen`), libc allocation, and `num_shell_builtins` globals.

## Integration role
Decouples large builtin docs from binary by producing installable help text artifacts consumed by `help` when long-doc points to file paths.

## Risks and edge cases
- Minimal validation of `b.handle` and `b.long_doc`; malformed generated data can cause bad output paths or null dereferences.
- Ignores `separate_helpfiles`/`single_longdoc_strings` globals during write flow (mostly legacy scaffolding).
- No atomic output strategy; partial helpfiles possible on interruption.

## Study notes
- Compare behavior with `mkbuiltins.c::write_helpfiles` to track divergence.
- Confirm generation pipeline ordering so this tool sees finalized `tmpbuiltins.h` symbols.
