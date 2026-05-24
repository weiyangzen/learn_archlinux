# Research: sources/desktop/qtbase/tests/auto/gui/painting/qcolortransform/tst_qcolortransform.cpp

Source group: `group-016234-4bea1307b5d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolortransform/CMakeLists.txt`

**Purpose**
- Declares and wires the `tst_qcolortransform` Qt auto-test target.

**Important symbols / configuration**
- Guard for standalone test setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qcolortransform LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_qcolortransform ...)`
  - Sources: `tst_qcolortransform.cpp`
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`

**Dependencies**
- Qt internal build macros (`qt_internal_add_test`)
- Public GUI API + private GUI API (`Qt::GuiPrivate`), indicating internal-path test coverage.

**Integration role**
- Integrates this test into QtBase’s GUI painting test suite and enables both in-tree and standalone execution paths.

**Risks**
- Use of `Qt::GuiPrivate` ties test behavior to private internals that may change.
- Build behavior depends on Qt’s internal test infrastructure flags.

**Study notes**
- This file is mostly build plumbing; functional test intent lives entirely in the companion `.cpp`.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolortransform/tst_qcolortransform.cpp`

**Purpose**
- Validates `QColorTransform::map(...)` behavior across multiple pixel/storage formats and color-space pairs, including identity detection and LUT-prepared path.

**Important symbols / configuration**
- Test class: `tst_QColorTransform` (`Q_OBJECT`, `QTEST_MAIN`).
- Data-driven setup in `mapRGB32_data()`:
  - Adds columns: `QColorTransform transform`, `bool sharesRed`.
  - Builds transforms among `SRgb`, `SRgbLinear`, `AdobeRgb`, linearized AdobeRGB, `DisplayP3`, linearized DP3.
  - `sharesRed` marks cases where red primary is expected to stay pinned at max for specific edge colors.
- Tested map overloads:
  - `QRgb` (`mapRGB32`)
  - `QRgba64` (`mapRGB64`)
  - `QRgbaFloat16` (`mapRGBAFP16x4`)
  - `QRgbaFloat32` (`mapRGBAFP32x4`)
  - `QColor` (`mapQColor`)
- Internal/LUT path:
  - `mapRGB32Prepared()` calls `QColorTransformPrivate::get(transform)->prepare()` for non-identity transforms, then repeats RGB32 assertions.
- Identity semantics:
  - `transformIsIdentity()` checks default transform, same-space transform, transfer-function-only differences, and linear-to-linear equivalence.

**Dependencies**
- Qt Test (`QTest`, `QVERIFY`, `QCOMPARE`, `QFETCH`).
- Qt GUI color types/APIs: `QColorSpace`, `QColorTransform`, `QRgba64`, `QRgbaFloat16`, `QRgbaFloat32`, `QColor`.
- Private API include: `<QtGui/private/qcolortransform_p.h>` for explicit prepare/LUT code path.

**Integration role**
- Regression/sanity coverage for color conversion correctness and alpha preservation across integer and float pipelines.
- Verifies both normal transform path and prepared (LUT) internal optimization path produce expected invariants.

**Risks**
- Assertions are mostly invariant-based (ordering, exact 0/1, saturation) rather than precise numeric tolerances; subtle matrix/rounding regressions may escape.
- Uses exact float comparisons in several places (`== 1.0f`, `== 0.0f`), which is safe here for boundary values but not generalizable.
- Reliance on private API (`prepare`) makes test sensitive to internal refactors.
- Comments reference gamut overflow/saturation behavior; expectations may be implementation-specific for edge clipping.

**Study notes**
- `*_data()` reuse pattern keeps transform cases consistent across all format-specific tests.
- `sharesRed` is key to understanding conditional expectations for primary-preservation checks.
- Prepared-path test is intentionally duplicated to ensure LUT and non-LUT paths stay behaviorally aligned.

