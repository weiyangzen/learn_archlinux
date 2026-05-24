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
