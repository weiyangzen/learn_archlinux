# Research: sources/gaming/wine/dlls/msvcp100/Makefile.in

Source group: `group-019135-6370ecb600ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msvcp100/Makefile.in`

### Purpose
Build manifest for Wine’s `msvcp100.dll` implementation (MSVC++ runtime v10 C++ STL/IO support layer), defining module identity, compile-time versioning, source set, and upstream/shared source relationship.

### Important symbols / configuration
- `MODULE = msvcp100.dll`
  - Names the produced DLL target.
- `IMPORTS = msvcr100`
  - Declares runtime dependency on the corresponding C runtime DLL import library.
- `EXTRADEFS = -D_MSVCP_VER=100`
  - Injects version macro used by shared C/C++ runtime code paths to specialize behavior for v100.
- `PARENTSRC = ../msvcp90`
  - Indicates code reuse/inheritance from the `msvcp90` source tree (Wine build system parent-source pattern).
- `SOURCES = ...`
  - Compiles these translation units: `details.c`, `exception.c`, `ios.c`, `locale.c`, `math.c`, `memory.c`, `misc.c`, `msvcp_main.c`, `string.c`.

### Dependencies
- Direct build-time/runtime coupling to `msvcr100`.
- Implicit dependency on Wine’s make/build rules and parent-source resolution mechanism.
- Functional dependency on sibling source files listed in `SOURCES` and inherited code in `../msvcp90`.

### Integration role
- Acts as the assembly point for the `msvcp100` DLL in the Wine tree.
- Connects version-specific compile flags (`_MSVCP_VER=100`) with a mostly shared implementation layout, enabling per-runtime-version compatibility behavior while reusing older baseline code (`msvcp90`).

### Risks
- Parent-source drift risk: changes in `../msvcp90` may alter `msvcp100` behavior unexpectedly.
- ABI/behavior mismatch risk if `_MSVCP_VER`-guarded code is incomplete in reused files.
- Missing/incorrect `IMPORTS` could produce link/load failures against `msvcr100`.
- Source list omissions can silently exclude needed runtime features.

### Study notes
- Next high-value verification steps:
  1. Inspect how `_MSVCP_VER` is consumed in listed sources and parent sources.
  2. Compare exported symbols vs native `msvcp100` expectations.
  3. Check whether `msvcp100` has local overrides vs inherited `msvcp90` implementations for exception/locale/string behavior.


