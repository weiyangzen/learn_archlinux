# Research: sources/desktop/qtbase/tests/auto/gui/text/qstatictext/tst_qstatictext.cpp

Source group: `group-016287-53617b31f295`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qstatictext/BLACKLIST`

- **Purpose**: Platform-specific test suppression list for this test target.
- **Important symbols/config**:
- `# QTBUG-130068`: links the blacklist entry to a tracked bug.
- `[setFont]` on `vxworks`: disables only the `setFont` test case on VxWorks.
- **Dependencies**: Qt test blacklist mechanism (parsed by Qt test infrastructure at runtime/CI).
- **Integration role**: Keeps CI signal usable by excluding a known failing scenario instead of failing the full suite on that platform.
- **Risks**:
- Blacklist can hide regressions if bug is fixed but entry remains.
- Narrow scope is good, but stale bug references reduce trust over time.
- **Study notes**:
- Verify QTBUG-130068 status periodically and remove entry when resolved.
- Confirm whether any adjacent font-related tests should also be platform-conditioned or fixed.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qstatictext/CMakeLists.txt`

- **Purpose**: Builds the `tst_qstatictext` auto-test and wires required Qt modules.
- **Important symbols/config**:
- Conditional standalone setup:
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test registration via `qt_internal_add_test(tst_qstatictext ...)`.
- Base link dependency: `Qt::Gui`.
- Developer-build-only private links via `qt_internal_extend_target(... QT_FEATURE_developer_build ...)`:
- `Qt::CorePrivate`, `Qt::GuiPrivate`.
- **Dependencies**: CMake 3.16+, Qt internal build macros, Qt GUI module, optionally Qt private modules for internal-only test cases.
- **Integration role**: Ensures public API tests always build, while private-API validation compiles only in developer/internal builds.
- **Risks**:
- Private-module gating can let internal regressions escape non-developer CI paths.
- Build behavior differs between standalone/internal contexts; misconfig can silently skip private coverage.
- **Study notes**:
- Cross-check CI matrix to ensure at least one job enables `QT_FEATURE_developer_build` so internal tests run.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qstatictext/tst_qstatictext.cpp`

- **Purpose**: End-to-end rendering and behavior validation for `QStaticText` versus `QPainter::drawText`, including formatting, transforms, caching hints, and selected bug regressions.
- **Important symbols/config**:
- Test class: `tst_QStaticText` with many `private slots` test cases.
- Visual baseline helper: `blankSquare()` and `m_whiteSquare` to ensure something was actually rendered.
- Data-driven tests:
- `drawToPoint_data/drawToPoint`, `drawToRect_data/drawToRect` with `QStaticText::PerformanceHint` variants.
- `compareToDrawText_data/compareToDrawText` across font families.
- Transform handling:
- `prepareToCorrectData`, `prepareToWrongData`, `translatedPainter`, `rotatedPainter`, `scaledPainter`, `projectedPainter`, `transformationChanged`.
- Platform capability guard: `supportsTransformations()` + `QEXPECT_FAIL` when paint engine is OpenGL.
- Pen/color behavior:
- `setPenPlainText`, `setPenRichText`, `richTextOverridesPen`, with strict pixel checks via `checkPixels(...)`.
- Internal-only coverage (`#ifdef QT_BUILD_INTERNAL`):
- `underlinedColor_qtbug20159`, `textDocumentColor` using `QStaticTextPrivate`.
- Custom paint-engine probes:
- `TestPaintEngine`, `TestPixmap`, used by `multiLine()` to verify line-separator layout emits multiple vertical positions.
- Regression case: `size_qtbug65836` checks `size()` consistency between plain/rich text with and without wrap width.
- **Dependencies**:
- Qt Test (`QTest`), Qt GUI (`QPainter`, `QPixmap`, `QImage`, `QTransform`, `QFontMetricsF`), optional private header `qstatictext_p.h`.
- Paint engine behavior is backend-dependent.
- **Integration role**:
- Serves as correctness guardrail for text rendering equivalence and `QStaticText` cache/layout semantics.
- Protects known historical bugs from reintroduction (QTBUG references in test names/comments).
- **Risks**:
- Pixel-perfect comparisons are sensitive to backend/platform/font differences; potential flakiness.
- Reliance on default/system fonts (`defaultFamily`, app font) can vary across environments.
- OpenGL/backend divergence is acknowledged via expected failures; coverage may be weaker on those paths.
- Internal tests depend on private structure (`QStaticTextPrivate`) and can break with refactors even if public behavior is unchanged.
- **Study notes**:
- Distinguish intentional behavior equivalence tests from backend limitation workarounds (`QEXPECT_FAIL` blocks).
- When triaging failures, first classify by backend/font/environment before assuming logic regression.
- For future hardening, consider deterministic font setup or tolerance-based image checks where exact raster equality is brittle.

