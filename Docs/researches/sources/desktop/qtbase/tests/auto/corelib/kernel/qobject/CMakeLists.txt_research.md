# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qobject/CMakeLists.txt

Source group: `group-015290-a235a04568d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qobject/.gitignore`

**Purpose**
- Excludes test-produced binaries for the `qobject` autotest area, especially `tst_qobject` and the `signalbug_helper` helper executable across platform/build-layout variants.

**Important symbols / configuration**
- Ignored targets:
  - `tst_qobject`
  - `signalbug_helper` (+ `.exe`)
  - `debug/...` and `release/...` helper paths
- Covers both Unix-like and Windows naming/layout patterns.

**Dependencies**
- No code dependency; this is Git hygiene configuration.
- Implicitly tied to build outputs produced by the CMake targets in this directory and `signalbug` subdirectory.

**Integration role**
- Prevents accidental commit of local build artifacts generated while running `tst_qobject` and helper builds.
- Supports multi-generator behavior (single-config and multi-config output dirs).

**Risks**
- If build output paths change (e.g., new config dirs like `RelWithDebInfo`), artifacts may no longer be ignored.
- Broad ignore entries can hide unexpected locally generated files if names collide.

**Study notes**
- Compare with current generator output structure to ensure ignore patterns still match modern CMake/Ninja/MSVC layouts.
- Check whether additional helper binaries from `signalbug` now exist and need ignore coverage.

---

### `sources/desktop/qtbase/tests/auto/corelib/kernel/qobject/CMakeLists.txt`

**Purpose**
- Defines and wires the `tst_qobject` Qt autotest, including setup for standalone test builds and a required helper executable dependency.

**Important symbols / configuration**
- Standalone guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then bootstrap minimal project and `Qt6BuildInternals` with `STANDALONE_TEST`.
- Main test target:
  - `qt_internal_add_test(tst_qobject ...)`
  - Sources: `tst_qobject.cpp`
  - Libraries: `Qt::CorePrivate`, `Qt::Network`, `Qt::TestPrivate`
- Helper integration:
  - `add_subdirectory(signalbug)`
  - `add_dependencies(tst_qobject signalbug_helper)`

**Dependencies**
- Build-system/tooling: CMake >= 3.16 (in standalone path), Qt internal test macros.
- Link-time: private Qt internals and network/test private libs.
- Runtime/build-order: `signalbug_helper` must be built before executing/packaging `tst_qobject`.

**Integration role**
- Acts as the orchestration point for this test module:
  - registers the test with Qt’s internal test framework
  - ensures helper executable from `signalbug/` is available.
- Indicates that `tst_qobject` includes scenarios involving subprocess/helper behavior (signal bug repro flows).

**Risks**
- Use of private Qt libs (`CorePrivate`, `TestPrivate`) increases fragility against internal API churn.
- `add_dependencies` enforces build order but not necessarily runtime path correctness; helper discovery issues can still occur in custom runners.
- Standalone/non-standalone branching can diverge over time if not regularly validated in both modes.

**Study notes**
- Inspect `signalbug/CMakeLists.txt` and helper source to confirm how `tst_qobject` locates/executes `signalbug_helper`.
- Review `tst_qobject.cpp` for assumptions about helper binary name/path and platform-specific handling.
- Validate whether `Qt::Network` is still required by active test cases or is legacy linkage.

