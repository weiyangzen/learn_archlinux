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
