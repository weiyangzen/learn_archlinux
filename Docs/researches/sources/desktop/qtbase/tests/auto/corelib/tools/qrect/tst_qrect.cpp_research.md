# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qrect/tst_qrect.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/corelib/tools/qrect/tst_qrect.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/tools/qrect/tst_qrect.cpp/chunk-424b2bde3dea-00001-of-00002_research.md` |
| 2 | 262144-279537 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/corelib/tools/qrect/tst_qrect.cpp/chunk-424b2bde3dea-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-424b2bde3dea-00001-of-00002`

## `sources/desktop/qtbase/tests/auto/corelib/tools/qrect/tst_qrect.cpp` (chunk `424b2bde3dea-00001-of-00002`)

### Purpose
Comprehensive Qt autotest coverage for `QRect`/`QRectF` behavior in `corelib/tools`.  
This chunk focuses on semantic correctness across constructors, geometry accessors, mutation APIs, conversion, movement, normalization, intersection/union, margins, and edge-case arithmetic (especially `INT_MIN`/`INT_MAX` and negative sizes).

### Important Symbols and Configuration
- `class tst_QRect : public QObject` with many `private slots` using Qt Test’s `_data()` + test-method pattern.
- Case generators:
  - `getQRectCase(QRectCases)`, `getIntCase(IntCases)`, `getQPointCase(QPointCases)`.
  - Centralize “interesting” inputs: invalid, null, empty, negative-size, extreme coordinates.
- Helpers/constants:
  - `#define LARGE 1000000000` and `isLarge(int)` gate float comparisons for huge values.
  - `static constexpr qreal qreal_min = std::numeric_limits<qreal>::min();`
- Comparison helpers:
  - `QTestPrivate::testEqualityOperatorsCompile<>`
  - `QT_TEST_EQUALITY_OPS`
  - `qFuzzyCompare`, `qFuzzyIsNull`

### Dependencies
- Public Qt headers: `QTest`, `qrect.h`, `qmargins.h`, `qdebug.h`.
- C/C++ std headers: `limits.h`, `<array>`, `<limits>`.
- Private Qt test helper: `private/qcomparisontesthelper_p.h` (test-only infra).

### Integration Role
- Serves as contract/regression suite for geometry semantics used broadly across Qt GUI/core code.
- Encodes tricky historical behaviors:
  - Integer `QRect` edge model (`right()/bottom()` inclusive) vs `QRectF` (`+1` differences in some checks).
  - Distinctions among `isNull`, `isEmpty`, and `isValid`.
  - Normalization and mutation behavior when width/height are negative.
  - Overflow-aware expectations and explicit omission of unsafe test vectors.

### Risks / Gaps Observed
- Large manually enumerated matrices are brittle and hard to audit.
- Many extreme-value scenarios are intentionally skipped due to overflow risk; coverage is strong but not exhaustive at numeric boundaries.
- Mixed strict/fuzzy float assertions require care; behavior changes could pass one style and fail another.
- Partial chunk ends mid-`unitedRectF_data()`, so remaining tests (later file portion) are not visible here.

### Study Notes
- Key learning axis: `QRect` integer geometry semantics differ subtly from `QRectF`; tests repeatedly document that boundary behavior.
- The file is a strong reference for expected outcomes of `set*`, `move*`, `adjust*`, `intersected`, `united`, and `toRectF`.
- Comments marking “not tested as it would cause an overflow” are important: they reveal deliberate safety boundaries in test design.

### Chunk 2: `chunk-424b2bde3dea-00002-of-00002`

## `sources/desktop/qtbase/tests/auto/corelib/tools/qrect/tst_qrect.cpp` (chunk `424b2bde3dea-00002-of-00002`)

### Purpose
This chunk is a data-driven Qt Test suite validating `QRect`/`QRectF` geometry semantics: union, intersection, containment, normalization behavior, conversion/rounding, debug formatting, and `constexpr` support.

### Important Symbols / Configuration
- Test data providers and executors:
  - `unitedRectF()`
  - `intersectsRect_data()` / `intersectsRect()`
  - `intersectsRectF_data()` / `intersectsRectF()`
  - `containsRect_data()` / `containsRect()`
  - `containsRectF_data()` / `containsRectF()`
  - `containsPoint_data()` / `containsPoint()`
  - `containsPointF_data()` / `containsPointF()`
- Normalization parity checks:
  - `containsRectNormalized()`
  - `containsPointNormalized()`
- Precision / conversion checks:
  - `smallRects()`
  - `toRect()`
- API behavior checks:
  - `span()` for `QRect::span(QPoint,QPoint)`
  - `debug()` for `QDebug << QRect` string format (including oversized case)
- Compile-time checks:
  - `ConstexprTests` namespace with `static_assert` on `translated()` results for both `QRect` and `QRectF`.
- Test harness:
  - `QTEST_MAIN(tst_QRect)`
  - `#include "tst_qrect.moc"`

### Dependencies
- Qt Test framework (`QTest`, `QCOMPARE`, `QVERIFY`, `QFETCH`, `QTest::newRow`).
- Qt Core geometry/value types: `QRect`, `QRectF`, `QPoint`, `QPointF`, `QString`, `QDebug`.
- Numeric helpers/constants visible in use: `qAbs`, `INT_MIN`, `INT_MAX`.

### Integration Role
This is a regression/contract test surface for core geometry APIs in `qtbase`. It codifies edge behavior relied on by higher-level rendering/UI/layout code:
- Negative-width/-height rectangles are expected to work consistently (often via normalization-equivalent behavior).
- Boundary semantics differ between `QRect` and `QRectF` and are explicitly locked by tests.
- String/debug output is treated as a compatibility contract.

### Risks / Fragile Areas
- Boundary inclusivity is subtle:
  - `QRect::contains(point)` excludes right/bottom edges in these tests.
  - `QRectF::contains(point)` includes boundary points in these tests.
  - `QRectF::intersects` edge-touching cases are expected `false`.
- Negative-dimension handling is heavily tested; implementation changes here can cause broad regressions.
- `toRect()`/`toAlignedRect()` tolerance-based assertions could mask small behavior drift unless complemented by exact-case tests.
- Debug string assertions are brittle to formatting changes.

### Study Notes
- The chunk is a strong reference for intended geometric edge-case semantics.
- If changing QRect/QRectF internals, run and inspect failures in these specific cases first:
  - touch-at-edge intersection rows
  - negative-size containment/intersection rows
  - normalization parity loops
  - oversized debug output row
