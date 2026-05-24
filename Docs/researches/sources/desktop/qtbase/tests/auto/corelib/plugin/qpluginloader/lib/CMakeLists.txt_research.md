# Research: sources/desktop/qtbase/tests/auto/corelib/plugin/qpluginloader/lib/CMakeLists.txt

Source group: `group-015352-3057bd14a033`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qpluginloader/lib/CMakeLists.txt`

**Purpose**
- Defines a small shared test library target `tst_qpluginloaderlib` used by `qpluginloader` auto-tests.

**Important symbols / configuration**
- `qt_internal_add_cmake_library(tst_qpluginloaderlib SHARED ...)` creates the DLL/.so with source `mylib.c`.
- `INSTALL_DIRECTORY "${INSTALL_TESTSDIR}/tst_qpluginloader/bin"` and `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/../bin"` place the artifact where the test expects to load it.
- Links `Qt::Core`.
- `if(WIN32) set_property(... PREFIX "")` removes `lib` prefix on Windows-GNU to normalize expected library filename.
- `qt_internal_extend_target(... CONDITION MSVC DEFINES WIN32_MSVC)` adds MSVC-specific define.
- `C_VISIBILITY_PRESET` and `CXX_VISIBILITY_PRESET` set to `"default"` to ensure symbols stay visible for dynamic loading checks.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_cmake_library`, `qt_internal_extend_target`).
- Qt Core target and test-install directory variables.

**Integration role**
- Build-system side of a fixture plugin/library used by `QPluginLoader` tests to validate runtime loading and symbol access across toolchains/platforms.

**Risks**
- Platform naming differences (prefix/suffix) can break tests if naming assumptions drift.
- Visibility/export behavior is compiler/platform-sensitive; misconfiguration could make symbols undiscoverable at runtime.
- Reliance on Qt internal CMake helpers makes this tightly coupled to Qt’s build infrastructure.

**Study notes**
- For loader tests, artifact path + exact filename conventions are as important as code.
- The Windows prefix override indicates historical cross-toolchain inconsistency that tests intentionally guard against.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/plugin/qpluginloader/lib/mylib.c`

**Purpose**
- Minimal exported-symbol library used as a deterministic payload for plugin-loader tests.

**Important symbols / configuration**
- `LIB_EXPORT` maps to `__declspec(dllexport)` for MSVC/Borland, empty elsewhere.
- `BORLAND_STDCALL` applies `__stdcall` only for Borland builds.
- `static int pluginVariable = 0xc0ffee;` provides stable internal state.
- Exported functions:
  - `int *pointerAddress()` returns address of `pluginVariable`.
  - `int BORLAND_STDCALL version()` returns constant `1`.

**Dependencies**
- Includes `<qglobal.h>` for Qt compiler-detection macros (`Q_CC_MSVC`, `Q_CC_BOR`, etc.).
- No Qt runtime API usage; mostly C ABI/compiler-attribute behavior.

**Integration role**
- Supplies known exported entry points for tests to resolve after dynamic load.
- `pointerAddress()` enables validating symbol resolution and writable/static storage behavior.
- `version()` gives a simple ABI/function-call sanity check, including calling convention on Borland.

**Risks**
- Returning raw pointer to internal static variable is test-friendly but unsafe as a general plugin API pattern.
- Export macro coverage is legacy-compiler oriented; missing modern visibility attributes could matter on non-Windows if default visibility changes.
- Calling-convention conditional (`BORLAND_STDCALL`) is niche and could be overlooked during refactors.

**Study notes**
- This file is intentionally tiny: it isolates loader mechanics from business logic.
- Magic value `0xc0ffee` acts as an easy marker when debugging symbol/address correctness.

