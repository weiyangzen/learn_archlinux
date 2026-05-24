# Research: sources/desktop/qtbase/tests/auto/gui/painting/qcolor/tst_qcolor.cpp

Source group: `group-016231-f67f8895a7e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/painting/qcolor/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qcolor` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qcolor`.
- **Dependencies:** None (Git ignore behavior only).
- **Integration role:** Keeps local/build artifacts out of source control for this auto-test target.
- **Risks:** If build output name changes, ignore rule may miss artifacts or become stale.
- **Study notes:** Minimal file; tied directly to target name declared in CMake.

## `sources/desktop/qtbase/tests/auto/gui/painting/qcolor/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_qcolor` Qt auto-test target.
- **Important symbols/config:**
  - Standalone-test guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Standalone bootstrap: `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qcolor ...)`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
- **Dependencies:** Qt internal test infrastructure and private Qt modules.
- **Integration role:** Registers this test into Qt’s test suite in both in-tree and standalone modes.
- **Risks:** Private library linkage (`*Private`) can break with internal refactors.
- **Study notes:** This file confirms the test intentionally validates private/internal behavior, not only public API.

## `sources/desktop/qtbase/tests/auto/gui/painting/qcolor/tst_qcolor.cpp`
- **Purpose:** Comprehensive behavioral/regression test suite for `QColor` parsing, representation, conversion, precision, edge cases, and warning/error semantics.
- **Important symbols/config:**
  - `class tst_QColor : public QObject` with many `private slots` covering API surface.
  - `DEPRECATED_IN_6_6(...)` macro to keep deprecated-path checks conditionally compiled.
  - `using ColorFactory = std::function<QColor()>;` + `Q_DECLARE_METATYPE(ColorFactory)` for data-driven invalid/range tests.
  - `rgbTbl[]` + `rgbTblSize`: canonical CSS/SVG color-name expectations.
  - `QTEST_MAIN(tst_QColor)` test entrypoint.
- **Dependencies:**
  - Public: `QTest`, `QColor`, `QRegularExpression`, `QRgba64`, `QFloat16`.
  - Private/internal: `qcolortrclut_p.h`, `qdrawingprimitive_sse2_p.h`.
  - CPU feature path: SSE4.1 checks via `qCpuHasFeature(SSE4_1)`.
- **Integration role:**
  - Locks down API contracts across constructors/setters/factories (`fromRgb*`, `set*`, conversions).
  - Verifies legacy/deprecated parsing routes vs `QColor::fromString`.
  - Guards platform/optimization parity (scalar vs SSE unpremultiply).
  - Validates precision paths for `QRgba64` and gamma LUT round-trip behavior.
- **Risks:**
  - High brittleness to exact warning text (`QTest::ignoreMessage` with literal strings/regex).
  - Uses private headers/APIs; internal changes can break tests even if public API is stable.
  - Large exhaustive loops can increase runtime; potential CI cost.
  - Architecture-dependent branch (`unpremultiply_sse4`) may skip on unsupported CPUs.
- **Study notes:**
  - Key semantic distinctions tested: constructor vs `from*` warning behavior, invalid-state propagation, and `ExtendedRgb` handling.
  - Special edge cases include NaN channel inputs, hue boundary/wrapping behavior, and fuzz-discovered malformed hex input.
  - Equality semantics intentionally encode `Spec` sensitivity (`Rgb` vs `Hsv` unequal), except `Rgb` vs `ExtendedRgb` compatibility.

