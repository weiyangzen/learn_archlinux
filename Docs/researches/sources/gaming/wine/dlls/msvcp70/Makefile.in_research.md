# Research: sources/gaming/wine/dlls/msvcp70/Makefile.in

Source group: `group-019153-f2e4a4424198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcp70/Makefile.in`

### Purpose
Build definition for Wine’s `msvcp70.dll` implementation (Microsoft C++ runtime STL/support DLL for VC7 era), wiring module identity, imports, source list, and shared-source inheritance.

### Important symbols / configuration
- `MODULE = msvcp70.dll`
  - Declares output DLL target name.
- `IMPORTS = msvcr70`
  - Links against/imports `msvcr70` runtime layer; indicates dependency on C runtime symbols from the matching VC7 CRT.
- `EXTRADEFS = -D_MSVCP_VER=70`
  - Compile-time version macro; likely gates version-specific behavior in shared code.
- `PARENTSRC = ../msvcp90`
  - Reuses source/layout from `msvcp90` tree as parent baseline, suggesting backported/adapted implementation model.
- `SOURCES = ...`
  - Local compilation units: `exception.c`, `ios.c`, `locale.c`, `math.c`, `memory.c`, `misc.c`, `msvcp_main.c`, `string.c`.

### Dependencies
- Direct runtime import dependency: `msvcr70`.
- Structural/source dependency: parent source tree `../msvcp90`.
- Build-system dependency: Wine make infrastructure interpreting `MODULE`, `IMPORTS`, `EXTRADEFS`, `PARENTSRC`, `SOURCES`.

### Integration role
Acts as the module-level build contract integrating this DLL into Wine’s larger MSVC runtime compatibility stack. It pins this variant to VC7 semantics (`_MSVCP_VER=70`) while leveraging shared implementation patterns from newer `msvcp90` sources.

### Risks / attention points
- Version skew risk: using `PARENTSRC` from `msvcp90` may accidentally expose newer behavior unless guarded correctly by `_MSVCP_VER`.
- ABI/API mismatch risk with `msvcr70` if symbol expectations diverge.
- Source coverage risk: only listed source files participate; omissions here silently drop functionality.

### Study notes
- Next verification step: inspect where `_MSVCP_VER` is consumed in listed C files to confirm VC7-specific branches.
- Compare this Makefile with neighboring `msvcpXX` versions to identify intentional deltas (imports, source list, defines).
- Check `msvcp_main.c` and `exception.c` first for entry points and compatibility-critical behavior.

