# Research: sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/tst_qcolorspace.cpp

Source group: `group-016232-827c335ae5a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/BLACKLIST`

- **Purpose:** Test exclusion list for known failing `tst_qcolorspace` cases.
- **Important entries:** References `QTBUG-130076`; disables `imageConversionOverLargerGamut2` rows `rgbx16x4`, `rgba16x4`, `rgba16x4PM` on `vxworks`.
- **Integration role:** Applied by Qt test infrastructure to skip unstable/known-broken platform-specific subtests while keeping the suite enabled elsewhere.
- **Risks:** Can hide real regressions on VxWorks if left stale; bug linkage is critical for future re-enable work.
- **Study notes:** The blacklist targets FP16x4 conversion variants only, not FP32 rows, which hints at precision/implementation-specific issues rather than total feature absence.

## FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/CMakeLists.txt`

- **Purpose:** Build definition for `tst_qcolorspace` auto-test and packaging of ICC/image resources.
- **Important symbols/configuration:**  
  `qt_internal_add_test(tst_qcolorspace ...)`, `TESTDATA ${test_data}`, `BUILTIN_TESTDATA`, and standalone-test bootstrap via `Qt6BuildInternals`.
- **Dependencies:** Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`; recursively includes `resources/*` with `QT_RESOURCE_ALIAS`.
- **Integration role:** Ensures test binary has both runtime dependencies and embedded/available resource data for ICC-profile/image-based assertions.
- **Risks:** `GLOB_RECURSE` can silently alter test input set as files are added/removed; private Qt libs increase sensitivity to internal API changes.
- **Study notes:** `BUILTIN_TESTDATA` indicates tests are intended to run without external data deployment complexity.

## FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/tst_qcolorspace.cpp`

- **Purpose:** Comprehensive validation of `QColorSpace` behavior: construction, ICC round-trips, transform correctness, gamut conversion, grayscale/HDR handling, and format-specific conversion semantics.
- **Important symbols/configuration:**  
  `class tst_QColorSpace`, many `*_data()` + test slot pairs (Qt data-driven pattern), `Q_DECLARE_METATYPE` for enums, `QTEST_MAIN`, optional `#ifdef QT_BUILD_INTERNAL` block (`primaries2`).  
  Uses warnings expectation via `QTest::ignoreMessage` for invalid enum/primaries construction checks.
- **Dependencies:** `QTest`, `QColorSpace`, `QImage`, `QImageReader`, `QRgbaFloat`; private dependency on `<private/qcolorspace_p.h>` for matrix internals (`QColorSpacePrivate`, `QColorMatrix`).
- **Integration role:** Acts as a regression/net test for Qt GUI painting color pipeline across:
  - Named spaces (`SRgb`, `DisplayP3`, `AdobeRgb`, `ProPhotoRgb`, `Bt2020`, `Bt2100Pq`, `Bt2100Hlg`)
  - ICC parsing/serialization and metadata (`description`, `colorModel`, `transformModel`)
  - Multi-format image conversion (`RGB32`, `RGBX64`, premultiplied, FP16x4/FP32x4)
  - Non-3x3-transform ICC profiles (`ElementListProcessing`)
  - Gray-space behavior and HDR transfer-function mapping correctness.
- **Risks:**  
  Strict pixel equality and monotonicity checks may be platform/precision sensitive (consistent with blacklist hints).  
  Depends on bundled ICC/JPEG resources and exact warning strings/regex.  
  Uses private headers, so internal refactors can break tests without public API changes.
- **Study notes:**  
  Strong emphasis on round-trip invariants (`A -> B -> A`) and transfer/primaries mutability semantics.  
  HDR tests encode expected absolute linear-light values (HLG white `12`, PQ white `64`) as key behavioral anchors.  
  FP conversions intentionally verify out-of-range values beyond `[0,1]` for wide-gamut-to-sRGB transforms, documenting unclamped float-path expectations.

