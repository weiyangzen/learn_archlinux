# Research: sources/desktop/qtbase/tests/auto/widgets/styles/qmacstyle/tst_qmacstyle.cpp

Source group: `group-016779-0399e7c546a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/styles/qmacstyle/.gitignore`
- **Purpose:** Ignores the built test binary `tst_qmacstyle` in this test directory.
- **Important config:** Single ignore entry keeps local/CI build artifacts out of version control.
- **Integration role:** Standard hygiene for Qt autotest build outputs.
- **Risks:** If binary naming changes, stale artifacts may stop being ignored.
- **Study notes:** No logic; only repository cleanliness.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/styles/qmacstyle/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_qmacstyle` autotest target.
- **Important symbols/configuration:**  
  - Conditional standalone setup when not building inside full Qt (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`).  
  - `qt_internal_add_test(tst_qmacstyle ...)` with source `tst_qmacstyle.cpp`.  
  - Links `Qt::Gui` and `Qt::WidgetsPrivate`.
- **Dependencies:** Qt internal test infrastructure (`Qt6BuildInternals` for standalone mode), GUI/widgets internals.
- **Integration role:** Registers this macOS style regression/behavior test into QtBase test suite.
- **Risks:** Uses private widgets API (`Qt::WidgetsPrivate`), so internals churn can break build/tests.
- **Study notes:** This is a typical Qt internal autotest CMake pattern.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/styles/qmacstyle/tst_qmacstyle.cpp`
- **Purpose:** Validates QMacStyle widget sizing, spacing, attribute-based size policy behavior, and password masking behavior.
- **Important symbols/configuration:**  
  - `QStyleHelper::WidgetSizePolicy` metatype registration and `SIZE(x,y,z)` macro for large/small/mini expectations.  
  - `bigSurOrAbove()` adjusts slider expected size for macOS Big Sur+.  
  - Data-driven tests: `sizeHints_data`, `layoutSpacings_data`, `smallMiniNormalExclusivity_data`.  
  - Helpers: `setSize(...)`, `spacing/hspacing/vspacing(...)` using `QApplication::style()->layoutSpacing(...)`.  
  - `QEXPECT_FAIL("QTBUG-25296", Abort)` marks known failing exclusivity behavior path.
- **Dependencies:** `QTest`, `QtWidgets`, private header `<private/qstylehelper_p.h>`, runtime style engine, OS version API.
- **Integration role:** Protects platform style conformance in Qt widgets/mac style path (AHIG/Builder-based constants and sanity ranges).
- **Risks:**  
  - Hardcoded pixel expectations are brittle across OS/theme/style metric changes.  
  - Small/mini size rows are commented out in `sizeHints_data`, reducing coverage to large size there.  
  - Uses private API and platform-dependent behavior; portability is intentionally limited.  
  - `msh()` duplicates `sh()` behavior (both return `sizeHint()`), which may be accidental dead helper duplication.
- **Study notes:**  
  - `layoutMargins()` is currently empty despite data setup, so margins are not asserted yet.  
  - Tests mix strict equality and bounded/sanity assertions where Apple guidance and observed behavior diverge.  
  - `passwordCharacter()` explicitly checks immediate masking with bullet `U+2022` (no reveal-delay behavior).

