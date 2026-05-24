# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/lib2/CMakeLists.txt

Source group: `group-015342-6add39f2d1b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/lib2/CMakeLists.txt`

**Purpose**
- Builds a second shared test library variant (`mylib2`) used by `tst_qlibrary` to exercise versioned-library loading and name/symlink behavior across platforms.

**Important symbols/configuration**
- `qt_internal_add_cmake_library(mylib2 SHARED ...)` with `OUTPUT_NAME mylib`:
  - Target name stays `mylib2`, produced binary name becomes `mylib` to mimic same-soname conflict scenarios.
- Versioning:
  - `VERSION 2.0.0`, `SOVERSION 2`.
- Visibility:
  - `C_VISIBILITY_PRESET` / `CXX_VISIBILITY_PRESET` set to `"default"` to keep exported symbols visible.
- Windows GNU quirk:
  - `PREFIX ""` removes unwanted `lib` prefix.
- Post-build file shaping via `add_custom_command`:
  - Apple: creates `.dylib` copies/symlinks including `libmylib.dylib`, `libmylib.2.dylib`, and `libmylib.so2.dylib`.
  - Unix (non-Android/OHOS): creates `.so` copies/symlinks including `libmylib.so`, `libmylib.so.2`, `libmylib.so2`.
  - Android/OHOS: no symlinks; copies to convention-compliant `lib*.so` names.
  - Win32: copies to `system.qt.test.mylib.dll` and `mylib.dl2`.
- `qt_internal_extend_target(... CONDITION MSVC DEFINES WIN32_MSVC)` adds MSVC-specific define.

**Dependencies**
- Qt build internals (`qt_internal_add_cmake_library`, `qt_internal_extend_target`).
- `Qt::Core`.
- CMake runtime ops (`-E copy_if_different`, `-E create_symlink`, `-E remove`).

**Integration role**
- Produces test artifacts in parent output dir so qlibrary tests can resolve multiple naming/version forms as if two same-named libs existed in one scope.

**Risks**
- Symlink creation/copy behavior is platform-filesystem sensitive.
- Manual post-build file choreography can drift if test expectations change.
- `remove` + recreate of base symlink (`libmylib.so` / `.dylib`) could race in parallelized builds if output dirs overlap.

**Study notes**
- This file is mostly a portability harness for loader-name semantics, not a normal production library build pattern.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/lib2/mylib.c`

**Purpose**
- Defines the exported version probe function for the v2 test library implementation.

**Important symbols/configuration**
- `LIB_EXPORT`:
  - Uses `__declspec(dllexport)` on MSVC/Borland-family compilers; empty elsewhere.
- `BORLAND_STDCALL`:
  - Applies `__stdcall` only for Borland compiler compatibility.
- Exported function:
  - `int mylibversion()` returns constant `2`.

**Dependencies**
- `<qglobal.h>` for Qt compiler-detection macros (`Q_CC_MSVC`, `Q_CC_BOR`, etc.).

**Integration role**
- Runtime-loaded by qlibrary tests to verify that the selected library instance is the “version 2” build (via return value).

**Risks**
- Calling-convention/export macro combinations are compiler-specific; mismatches could break symbol lookup on legacy toolchains.
- Extremely minimal API means tests rely on naming/loading path correctness more than behavioral coverage.

**Study notes**
- Return-value sentinel (`2`) is the key discriminator tying this source to the `lib2` build logic in the paired CMake file.

