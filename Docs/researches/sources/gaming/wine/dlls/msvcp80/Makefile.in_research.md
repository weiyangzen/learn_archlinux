# Research: sources/gaming/wine/dlls/msvcp80/Makefile.in

Source group: `group-019155-8b8f8b360402`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msvcp80/Makefile.in`

**Purpose**
- Build definition for Wine’s `msvcp80.dll` implementation (MSVC++ runtime C++ stdlib layer for version 80).
- Declares module identity, source files to compile, imported runtime dependency, and version macro used during compilation.

**Important symbols / configuration**
- `MODULE = msvcp80.dll`: output DLL target.
- `IMPORTS = msvcr80`: links/imports against corresponding C runtime (`msvcr80`), indicating tight coupling with CRT 80 ABI.
- `EXTRADEFS = -D_MSVCP_VER=80`: forces compile-time version selection for shared codepaths.
- `PARENTSRC = ../msvcp90`: reuses build/source structure from `msvcp90` tree; suggests versioned code sharing/backporting.
- `SOURCES`:
  - `exception.c`, `ios.c`, `locale.c`, `math.c`, `memory.c`, `misc.c`, `msvcp_main.c`, `string.c`
  - These map to core C++ stdlib/runtime feature areas.

**Dependencies**
- Direct: `msvcr80` import library/runtime.
- Indirect: parent source relationship with `../msvcp90` (build inheritance/shared implementation assumptions).
- Build-system dependency on Wine’s `Makefile.in` conventions/macros for module generation.

**Integration role**
- Serves as the wiring layer that assembles version-80 C++ runtime behavior from shared and local source units.
- Bridges C++ STL/runtime-facing APIs (`ios`, `string`, `locale`, etc.) to Wine’s CRT and loader ecosystem.

**Risks**
- Version drift risk from `PARENTSRC = ../msvcp90`: shared code may unintentionally reflect 90-era behavior unless guarded by `_MSVCP_VER`.
- ABI/behavior mismatch risk if `msvcp80` expectations differ from implemented shared logic.
- Tight dependency on `msvcr80`; incorrect CRT interaction can cause subtle runtime incompatibilities.

**Study notes**
- Next high-value verification points:
  - Check how `_MSVCP_VER` is consumed in listed source files.
  - Compare `msvcp80` vs `msvcp90` Makefiles and symbol exports to spot intentional divergences.
  - Inspect `msvcp_main.c` for initialization/registration flow and dependency boundaries.

