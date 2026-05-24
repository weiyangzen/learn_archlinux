# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qcursor/tst_qcursor.cpp

Source group: `group-016190-8121f9c95b9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qcursor/CMakeLists.txt`

**Purpose**
Defines the `tst_qcursor` auto test target in QtBase’s GUI/kernel test suite, with support for both in-tree Qt builds and standalone test builds.

**Important Symbols / Configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`:
  - Bootstraps standalone mode only when not already inside a Qt superbuild/test build.
- `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`:
  - Pulls Qt’s internal test infrastructure for standalone execution.
- `qt_internal_add_test(tst_qcursor ...)`:
  - Registers the test executable.
- `SOURCES`: `tst_qcursor.cpp`
- `LIBRARIES`: `Qt::Gui`

**Dependencies**
- Build system: CMake >= 3.16 (only for standalone path)
- Qt internals: `Qt6BuildInternals` (`STANDALONE_TEST`)
- Runtime/link: `Qt::Gui`

**Integration Role**
Acts as the minimal glue between Qt test infra and the `QCursor` behavior tests in `tst_qcursor.cpp`.

**Risks**
- Uses Qt internal CMake API (`qt_internal_add_test`), so external consumers cannot reuse this as a generic CMake pattern.
- Standalone path depends on Qt build internals package availability.

**Study Notes**
- This file is intentionally thin; most behavior and platform gating live in the C++ test source.


### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qcursor/tst_qcursor.cpp`

**Purpose**
Validates `QCursor` equality/inequality semantics across cursor construction modes (shape, pixmap, bitmap/mask, empty assets), and on Windows verifies DPI-aware override cursor sizing on mixed-DPI multi-screen setups (QTBUG-132709 regression coverage).

**Important Symbols / Configuration**
- Test class: `tst_QCursor : QObject` with slots:
  - `equality()`
  - `overrideCursorScalesOnMixedDpiScreens()` (`#if defined(Q_OS_WIN)`)
- Macros:
  - `VERIFY_EQUAL(lhs, rhs)` and `VERIFY_DIFFERENT(lhs, rhs)` enforce symmetric `==` / `!=` expectations.
- `equality()` checks:
  - Default cursor vs shape cursor behavior.
  - Copy/equality stability after `setShape`.
  - Pixmap cursor distinctness by hotspot and underlying pixmap identity.
  - Bitmap/mask cursor distinctness by bitmap/mask/hotspot combinations.
  - Empty pixmap/bitmap fallback to `Qt::ArrowCursor`, with expected warning handling via `QTest::ignoreMessage`.
- Windows-specific DPI test:
  - Detects two screens with differing `devicePixelRatio()`, else `QSKIP`.
  - Uses Win32 `GetCursor`, `GetIconInfo`, `GetObject` to infer HCURSOR bitmap width.
  - Compares measured width ratio vs DPR ratio with 15% tolerance.
  - Uses `qScopeGuard` to ensure `restoreOverrideCursor()` on exit paths.

**Dependencies**
- Qt test/runtime: `QtTest/QTest`, `QCursor`, `QPixmap`, `QBitmap`
- Windows-only: `qscopeguard`, `qt_windows.h`, `QGuiApplication`, `QScreen`, Win32 GDI/User APIs (`GetIconInfo`, `GetObject`, `DeleteObject`, `GetCursor`)
- Test harness: `QTEST_MAIN(tst_QCursor)`, MOC include

**Integration Role**
- Provides regression and contract tests for GUI kernel cursor behavior.
- Protects cross-platform semantics in core equality operators.
- Adds platform-specific guardrail for high-DPI cursor scaling correctness in Windows backend.

**Risks**
- Windows DPI test is environment-sensitive:
  - Requires two active monitors with different DPRs; otherwise skipped.
  - Uses real cursor position and global override cursor state; potential flakiness if environment changes during run.
  - 15% tolerance may still be brittle on unusual scaling/composition paths.
- Warning-count assumption (`ignoreMessage` loop of 18) is tightly coupled to expected warning emission patterns.

**Study Notes**
- Equality tests imply cursor identity is not only shape-based; pixmap/bitmap content and hotspot materially affect comparisons.
- Empty cursor resources are normalized to ArrowCursor behavior, important when reasoning about fallback paths.
- Windows section is a practical example of validating Qt abstractions through native handle-level introspection.

