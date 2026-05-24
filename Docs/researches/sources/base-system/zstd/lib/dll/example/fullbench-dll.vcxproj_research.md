# Research: sources/base-system/zstd/lib/dll/example/fullbench-dll.vcxproj

Source group: `group-009595-38fe976a48e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/lib/dll/example/Makefile`

- **Purpose:** Builds two benchmark executables (`fullbench-dll`, `fullbench-lib`) to demonstrate linking Zstd as DLL vs static library with gcc/MinGW.
- **Important symbols/configuration:**
  - `ZSTDDIR`, `LIBDIR`, `DLLDIR` define include/library locations.
  - `CFLAGS` defaults to `-O3` plus strict warning set; `MOREFLAGS` is an extension hook.
  - `CPPFLAGS` sets `-DXXH_NAMESPACE=ZSTD_` to namespace xxHash symbols.
  - Windows detection via `$(OS)` adds `.exe` extension.
  - `fullbench-dll` adds `-DZSTD_DLL_IMPORT=1` and links `libzstd.dll`; `fullbench-lib` links `libzstd_static.lib`.
- **Dependencies:** `fullbench.c`, `datagen.c`, compiler `$(CC)`, headers under `../include`, binaries in `../static` and `../dll`.
- **Integration role:** Acts as the portable GNU make example in the Windows binary package’s `example/` folder.
- **Risks:** Directly linking a `.dll` can be toolchain-sensitive; path assumptions (`../static`, `../dll`) must match packaged layout.
- **Study notes:** Good minimal reference for compile/link flag differences between import and static usage.

## FILE: `sources/base-system/zstd/lib/dll/example/README.md`

- **Purpose:** User-facing guide for Windows binary package contents and how to consume Zstd via CLI, MinGW, and Visual C++.
- **Important symbols/configuration:**
  - Documents package tree (`dll\libzstd.dll`, `dll\libzstd.lib`, `static\libzstd_static.lib`, `include\`).
  - CLI usage/benchmark flags (`-b`, `-e`, `-i`, compression levels).
  - Distinguishes MinGW linking against `dll\libzstd.dll` and MSVC linking against `dll\libzstd.lib`.
- **Dependencies:** Assumes shipped artifacts exist with documented names/paths; references `example\fullbench-dll.sln`.
- **Integration role:** Primary operational doc tying together package artifacts and example projects.
- **Risks:** Naming/path drift across build systems can invalidate instructions (notably import library filename differences).
- **Study notes:** Use this as expected-behavior spec when validating packaging scripts and project files.

## FILE: `sources/base-system/zstd/lib/dll/example/build_package.bat`

- **Purpose:** Assembles distributable Windows package under `bin\` from either Make-based or CMake-based build outputs.
- **Important symbols/configuration:**
  - `BUILD_TYPE` auto-detected by existence of `build\cmake\build\lib\Release\zstd_static.lib`.
  - Creates `bin\dll`, `bin\static`, `bin\example`, `bin\include`.
  - `:copyFile` subroutine centralizes copy + failure handling.
  - CMake branch copies `zstd.lib` as import lib; Make branch copies `lib\dll\libzstd.*`.
- **Dependencies:** Requires built artifacts in expected tree, plus source files from `tests`, `programs`, `lib\common`, `lib\dll\example`.
- **Integration role:** Packaging bridge from build outputs to the layout described in README.
- **Risks:**
  - Import library naming mismatch risk (`zstd.lib` vs documented `libzstd.lib`).
  - `exit 1` inside subroutine exits cmd process (hard stop); intentional but not composable if called from larger scripts.
  - Fragile glob/path assumptions across build variants.
- **Study notes:** Key file for diagnosing “package missing file/wrong name” issues.

## FILE: `sources/base-system/zstd/lib/dll/example/fullbench-dll.sln`

- **Purpose:** Visual Studio solution container for building `fullbench-dll` example.
- **Important symbols/configuration:**
  - VS solution format 12.00 (VS 2012 era).
  - Defines 4 configs: `Debug/Release` × `Win32/x64`.
  - Maps one project: `fullbench-dll.vcxproj`.
- **Dependencies:** Depends on `fullbench-dll.vcxproj` and its referenced sources/libs.
- **Integration role:** Entry point for MSVC users to open/build the DLL-linked benchmark example.
- **Risks:** Project GUID in solution differs from GUID in `.vcxproj`, which can confuse tooling/automation relying on GUID consistency.
- **Study notes:** Mostly orchestration metadata; real build behavior lives in `.vcxproj`.

## FILE: `sources/base-system/zstd/lib/dll/example/fullbench-dll.vcxproj`

- **Purpose:** MSBuild project defining compile/link settings for DLL-linked `fullbench` example on Win32/x64.
- **Important symbols/configuration:**
  - Output dirs under `bin\$(Platform)_$(Configuration)\`.
  - Includes `datagen.c` and `fullbench.c`; includes `..\include\zstd.h`.
  - Sets `ZSTD_DLL_IMPORT=1` in preprocessor definitions for all configs.
  - Links `libzstd.lib` from `$(SolutionDir)..\dll`.
  - Uses `RuntimeLibrary=MultiThreaded` in Release (static CRT).
- **Dependencies:** Requires headers from `..\include` and import library `..\dll\libzstd.lib`; relies on additional include paths into repository (`..\..\lib`, `..\..\programs`, etc.).
- **Integration role:** Canonical MSVC build recipe matching README’s “dynamic library with Visual C++” path.
- **Risks:**
  - Release configs still define `_DEBUG`, likely unintended and can alter conditional compilation behavior.
  - Mixed include strategy (package-local and repo-relative) may break when moved out of source tree.
  - `ImageHasSafeExceptionHandlers=false` on Win32 weakens safety hardening.
- **Study notes:** Main place to verify ABI/link expectations for Windows DLL consumption (macro + import lib + runtime settings).

