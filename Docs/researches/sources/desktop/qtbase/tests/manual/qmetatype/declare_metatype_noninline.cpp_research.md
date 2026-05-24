# Research: sources/desktop/qtbase/tests/manual/qmetatype/declare_metatype_noninline.cpp

Source group: `group-017240-290e4b4bf449`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qmetatype/CMakeLists.txt`
- **Purpose**: Defines a manual Qt test target `tst_qmetatype_expect_fail` for qmetatype behavior around type declaration/registration.
- **Important symbols/config**:
  - `qt_internal_add_test(...)`: internal Qt build macro for test targets.
  - `GUI`: test is configured as a GUI-capable test target (even though code uses core APIs).
  - Source set includes `tst_qmetatype.cpp` plus non-inline declaration pair.
- **Dependencies**: Qt internal CMake infrastructure; QtCore/Qt meta-type system through source files.
- **Integration role**: CMake-side equivalent of the `.pro` test definition; keeps this manual test buildable in modern Qt build flows.
- **Risks**:
  - Manual test (not auto CI-style) can silently drift in expectations.
  - `GUI` flag may be broader than needed and can affect runtime/build env assumptions.
- **Study notes**: Compare with `qmetatype.pro` to understand legacy qmake vs CMake parity.

### `sources/desktop/qtbase/tests/manual/qmetatype/declare_metatype_noninline.cpp`
- **Purpose**: Provides out-of-line (`.cpp`) metatype declaration and registration trigger for `ToBeDeclaredMetaTypeNonInline`.
- **Important symbols/config**:
  - `Q_DECLARE_METATYPE(ToBeDeclaredMetaTypeNonInline)`: declares Qt metatype support.
  - `ToBeDeclaredMetaTypeNonInline::triggerRegistration()`: calls `qMetaTypeId<T>()` to force/get registration/id.
- **Dependencies**: Header declaration, Qt metatype APIs/macros.
- **Integration role**: Creates a cross-TU scenario (declaration in cpp, usage elsewhere) used to test warning/fatal behavior in `tst_qmetatype.cpp`.
- **Risks**:
  - Placement of `Q_DECLARE_METATYPE` in `.cpp` can create visibility/order pitfalls across translation units.
  - Test relies on runtime side effects of metatype registration internals.
- **Study notes**: Key file for understanding the “non-inline declaration” test intent.

### `sources/desktop/qtbase/tests/manual/qmetatype/declare_metatype_noninline.h`
- **Purpose**: Declares a minimal struct used as custom metatype in the manual test.
- **Important symbols/config**:
  - `struct ToBeDeclaredMetaTypeNonInline`.
  - `static int triggerRegistration();`
  - Includes `<QtCore/qmetatype.h>` to support metatype APIs.
- **Dependencies**: QtCore metatype header; companion `.cpp` definition.
- **Integration role**: Shared type contract between main test TU and out-of-line registration TU.
- **Risks**:
  - Header does **not** declare `Q_DECLARE_METATYPE`; intentional for test, but atypical for production patterns.
- **Study notes**: This split (type in header, declaration macro in cpp) is central to the expected-failure scenario.

### `sources/desktop/qtbase/tests/manual/qmetatype/qmetatype.pro`
- **Purpose**: Legacy qmake project file for same manual test target.
- **Important symbols/config**:
  - `CONFIG += testcase`
  - `TARGET = tst_qmetatype_expect_fail`
  - `QT = core`
  - Lists same header/sources as CMake target.
- **Dependencies**: qmake toolchain; QtCore module.
- **Integration role**: Backward-compatible build entry for qmake-based workflows.
- **Risks**:
  - Potential divergence from CMake definition over time (module flags, sources, test settings).
- **Study notes**: Useful for migration/comparison checks; currently appears aligned with CMake source list.

### `sources/desktop/qtbase/tests/manual/qmetatype/tst_qmetatype.cpp`
- **Purpose**: Manual executable test probing metatype registration flow and expected fatal/warning behavior.
- **Important symbols/config**:
  - `qRegisterMetaType<ToBeDeclaredMetaTypeNonInline>("ToBeDeclaredMetaTypeNonInline")`
  - `ToBeDeclaredMetaTypeNonInline::triggerRegistration()` -> `qMetaTypeId<T>()`
  - `Q_ASSERT(id == result)` validates ID consistency if execution continues.
  - `qDebug(...)` strings document expected runtime sequence (“expect a qfatal now”).
- **Dependencies**: QtCore umbrella include (`<QtCore>`), custom type header, Qt logging/assert.
- **Integration role**: Driver program for this manual test scenario; validates behavior when explicit registration and declaration-triggered lookup interact.
- **Risks**:
  - `main` ignores `argc/argv`; harmless but indicates this is not QTest harness style.
  - Expected fatal behavior is only documented via debug text, not structured pass/fail assertions around process termination.
  - Semantics may vary across Qt versions, making this a fragile “expect-fail” style check.
- **Study notes**: Read alongside `declare_metatype_noninline.cpp`; the core experiment is “register first, then trigger metatype id retrieval from another TU with non-inline declaration macro placement.”

