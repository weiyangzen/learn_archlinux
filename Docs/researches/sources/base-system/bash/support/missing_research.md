# Research: sources/base-system/bash/support/missing

## Purpose
Legacy GNU "missing tool" shim that provides warnings and placeholder outputs when autotools-related programs are unavailable.

## Important symbols/config
- Supported pseudo-commands: `aclocal`, `autoconf`, `autoheader`, `automake`, `bison|yacc`, `flex|lex`, `makeinfo`.
- Behavior pattern:
  - Warn user about missing dependency.
  - Touch/generate expected files (`configure`, `config.h.in`, `Makefile.in`, parser/lexer outputs).
- Exit codes: returns non-zero on unknown options/unsupported tools.

## Dependencies
- Shell utilities: `touch`, `sed`, `find`, `cp`, `sh`.
- Presence of files like `configure.in` to derive fallback output names.

## Integration role
Bootstrap compatibility helper for environments lacking full GNU build toolchain; allows downstream make/configure steps to proceed with pre-generated artifacts.

## Risks
- Can mask real regeneration requirements by creating dummy outputs.
- Uses very old assumptions (`configure.in`, fixed output naming) that may not match modern autotools projects.

## Study notes
- Suitable for release tarball users, not for maintainers regenerating build system.
- If build quality matters, install real autotools instead of relying on this shim.
