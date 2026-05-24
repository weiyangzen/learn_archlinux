# Research: sources/gaming/wine/dlls/msvcp71/Makefile.in

Source group: `group-019154-fe632427e141`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msvcp71/Makefile.in`

### Purpose
Defines how Wine builds the `msvcp71.dll` module (Microsoft C++ runtime STL layer, version 7.1-compatible) from shared source files.

### Important symbols / configuration
- `MODULE = msvcp71.dll`: output DLL target name.
- `IMPORTS = msvcr71`: links/imports against the matching C runtime DLL implementation.
- `EXTRADEFS = -D_MSVCP_VER=71`: compile-time version switch; likely gates ABI/version-specific behavior in shared code.
- `PARENTSRC = ../msvcp90`: reuses source layout/code from the `msvcp90` tree rather than a fully separate copy.
- `SOURCES = ...`: translation units included in this build:
  - `exception.c`, `ios.c`, `locale.c`, `math.c`, `memory.c`, `misc.c`, `msvcp_main.c`, `string.c`.

### Dependencies
- Hard dependency on `msvcr71` runtime module.
- Structural dependency on parent source directory `../msvcp90` (shared implementation pattern).

### Integration role
Acts as a versioned build wrapper selecting:
1. correct DLL identity (`msvcp71.dll`),
2. correct runtime import (`msvcr71`),
3. correct version macro (`_MSVCP_VER=71`),
while reusing common STL/runtime glue code files.

### Risks / maintenance concerns
- Version-macro coupling risk: shared files may accidentally drift toward newer behavior if `_MSVCP_VER` guards are incomplete.
- Parent-source coupling risk: changes in `msvcp90`-shared code can regress 71 compatibility.
- Import mismatch risk: wrong or changed `msvcr71` expectations can break runtime symbol resolution.

### Study notes
- Next verification step is to inspect how `_MSVCP_VER` is used inside listed source files to confirm 71-specific code paths.
- Check exported symbol surface of resulting `msvcp71.dll` against expected MSVCP71 ABI when validating compatibility.

