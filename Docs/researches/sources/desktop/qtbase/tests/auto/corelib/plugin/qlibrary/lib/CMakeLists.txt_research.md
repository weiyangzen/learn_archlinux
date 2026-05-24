# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/lib/CMakeLists.txt

Source group: `group-015341-eabcc5366041`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/lib/CMakeLists.txt`

- **Purpose**: Defines a test shared library target `mylib` for Qt’s `qlibrary` auto-tests, and normalizes output filenames/layout across platforms so loader behavior can be tested consistently.
- **Important symbols/configuration**:
  - `qt_internal_add_cmake_library(mylib SHARED ...)` creates shared lib from `mylib.c`, links `Qt::Core`, installs under `${INSTALL_TESTSDIR}/tst_qlibrary`.
  - `VERSION 1.0.0`, `SOVERSION 1` set ABI/version metadata.
  - `C_VISIBILITY_PRESET` and `CXX_VISIBILITY_PRESET` set to `default` to keep symbols visible for dynamic loading tests.
  - `WIN32` block removes GNU Windows `lib` prefix (`PREFIX ""`) to keep expected DLL naming.
  - Post-build copy/symlink logic creates platform-specific filename variants:
    - Apple: `libmylib.1.0.0.dylib`, symlink `libmylib.1.dylib`.
    - Unix (non-Android/OHOS): `.so.1.0.0`, symlinks `.so.1` and `so1`.
    - Android/OHOS: copy to plain `libmylib.so` (no symlinks).
    - Windows: copy DLL as `../mylib.dll`.
  - `qt_internal_extend_target(... CONDITION MSVC DEFINES WIN32_MSVC)` adds MSVC-only define.
- **Dependencies**:
  - Qt internal CMake API (`qt_internal_add_cmake_library`, `qt_internal_extend_target`).
  - `Qt::Core`.
  - CMake generator expressions and `cmake -E` helper commands.
- **Integration role**: Produces controlled test artifacts in predictable sibling paths/names used by `qlibrary` tests to validate runtime library discovery/loading and versioned-soname handling.
- **Risks**:
  - Filename/symlink assumptions are brittle across toolchains/distros.
  - Post-build copy/symlink failures can create false negatives in loader tests.
  - Platform-condition complexity (`WIN32` vs `UNIX`/`APPLE`/`ANDROID`/`OHOS`) is easy to regress.
- **Study notes**:
  - Trace consuming tests under `tests/auto/corelib/plugin/qlibrary` to see which exact filenames are asserted.
  - Verify why both `libmylib.so.1` and `libmylib.so1` are needed (likely coverage of alternate lookup patterns).

### `sources/desktop/qtbase/tests/auto/corelib/plugin/qlibrary/lib/mylib.c`

- **Purpose**: Minimal exported-symbol shared library used as a load target for `qlibrary` tests.
- **Important symbols/configuration**:
  - Includes `<qglobal.h>` for Qt compiler-detection macros.
  - `LIB_EXPORT` expands to `__declspec(dllexport)` on MSVC/MSVC_NET/Borland; empty elsewhere.
  - `BORLAND_STDCALL` is `__stdcall` only for Borland.
  - Exports `int mylibversion()` returning constant `1`.
- **Dependencies**:
  - Qt global macro header (`qglobal.h`); no other runtime logic.
- **Integration role**: Provides a simple, deterministic function symbol to confirm successful dynamic load + symbol resolution and expected calling convention handling on legacy Windows compilers.
- **Risks**:
  - Export logic is compiler-macro specific and includes legacy branches; accidental macro changes can break symbol visibility.
  - Constant return value means tests only verify presence/callability, not richer ABI behavior.
- **Study notes**:
  - Cross-check tests for expected symbol name (`mylibversion`) and whether calling convention differences are explicitly validated.
  - Confirm if any non-Windows visibility flags are required beyond CMake visibility presets.

