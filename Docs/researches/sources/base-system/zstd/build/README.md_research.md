# Research: sources/base-system/zstd/build/README.md

Source group: `group-009521-d2248db1d64b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/build/.gitignore`

**Purpose**
- Excludes generated build artifacts and IDE-specific metadata from version control in the `build/` area.

**Important symbols / configuration**
- Visual Studio ignores: `.vs/`, `*.suo`, `*.user`, `*.sdf`, `*.opensdf`, `*.db`, `*.opendb`, `*Copy`.
- Versioned VS output dirs ignored: `VS2008/bin/`, `VS2010/bin/`, `VS2010/zwrapbench/`, `VS2012/`, `VS2013/`, `VS2015/`, `Studio*`.
- CMake artifacts ignored: `CMakeCache.txt`, `CMakeFiles`, `CMakeScripts`, `Makefile`, `cmake_install.cmake`, `compile_commands.json`, etc.
- Generic build output ignored: `build`, `lib`.
- Explicit exceptions: `!cmake/lib`, `!meson/lib` (keeps tracked library-related content under these subpaths).

**Dependencies**
- Tied to workflows using Visual Studio and CMake.
- Also reflects Meson/CMake directory conventions via negation rules.

**Integration role**
- Maintains clean repo state across multi-toolchain builds (Windows IDE + CMake).
- Prevents accidental commits of local/generated files while preserving intentional files in `cmake/lib` and `meson/lib`.

**Risks**
- Broad patterns (`Studio*`, `build`, `lib`) can hide unexpectedly named directories/files.
- Ignoring `compile_commands.json` may hinder sharing LSP/indexing configs unless intentionally regenerated locally.

**Study notes**
- Negation ordering is meaningful: broad ignore (`lib`) is followed by explicit allowlist (`!cmake/lib`, `!meson/lib`).
- Good file to review when diagnosing “missing from git status” issues in build-related paths.

---

### FILE: `sources/base-system/zstd/build/README.md`

**Purpose**
- Documents IDE-oriented build entry points (primarily Visual Studio and CMake) for zstd, with emphasis on Windows compilation and DLL/static library usage.

**Important symbols / configuration**
- Included project families: `cmake`, legacy `VS2005`, `VS2008`, `VS2010`, `VS_scripts`.
- Visual Studio solution: `zstd.sln` (text references both `projects/VS2010` and `visual/VS2010` paths).
- Build target matrix examples: `$(Platform)_$(Configuration)` (e.g., `x64_Release`).
- Enumerated solution projects:
  - `zstd`, `datagen`, `fullbench`, `fuzzer`
  - `libzstd` (static), `libzstd-dll` (DLL + import lib), `fullbench-dll`
- VC++ integration knobs:
  - `Additional Include Directories` for headers (e.g., `lib/zstd.h`)
  - `Additional Dependencies` / `Additional Library Directories` for `libzstd.lib`
  - Runtime dependency on `libzstd.dll`

**Dependencies**
- Requires Visual Studio toolchain (examples mention VS2015 Community).
- Pulls release archive from GitHub releases.
- Depends on Windows linker/import-library model for DLL usage.

**Integration role**
- Serves as contributor/user guidance for building binaries and libraries on Windows.
- Bridges zstd library artifacts into downstream Visual C++ applications.

**Risks**
- Path naming inconsistency (`projects/...` vs `visual/...`) may confuse users or indicate doc drift.
- Mentions older VS versions and a moved/unsupported `VS2005` project; maintainability risk if users follow outdated instructions.
- Output path examples differ across sections (`bin\x64\Release` vs `bin\x64_Release`), potential ambiguity.

**Study notes**
- Treat this README as historical plus practical guidance; verify actual directory layout in current tree before scripting.
- For consumers, key takeaway is import-lib + DLL pairing and VS linker/include property locations.

