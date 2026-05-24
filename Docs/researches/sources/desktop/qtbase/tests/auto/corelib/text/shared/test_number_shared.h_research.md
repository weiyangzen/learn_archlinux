# Research: sources/desktop/qtbase/tests/auto/corelib/text/shared/test_number_shared.h

Source group: `group-016003-9a623649550e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/text/shared/test_number_shared.h`

**Purpose**
- Defines reusable test vectors for double-to-string formatting behavior in Qt Core text/locale tests.
- Centralizes expected outputs so multiple test units can share identical numeric-format coverage.

**Important symbols / configuration**
- `struct NumberDoubleTestData`
- Fields: `d` (input double), `f` (format char like `'f'/'e'/'g'`), `p` (precision), `expected` (`QLatin1String`), `optTitle` (optional row disambiguation label).
- `template<typename Fun> inline void add_number_double_shared_data(Fun addTestRowFunction)`
- Contains static table of cases and pushes each row to caller callback.
- Uses `QLocale::FloatingPointShortest` sentinel precision for shortest-roundtrip formatting cases.

**Coverage encoded in test data**
- Fixed (`f`), scientific (`e`), and general (`g`) format behavior.
- Edge magnitudes: very large (`~1.79e308`), very small (`1e-308`), high precision (up to 350 digits).
- Threshold behavior for `'g'` switching to scientific notation.
- Special values: `inf`, `-inf`, `nan`.
- Negative precision fallback behavior (non-`FloatingPointShortest` expected default precision 6).
- Rounding-sensitive inputs near .5 boundaries.

**Dependencies**
- C++: `<limits>` for `quiet_NaN()` and `infinity()`.
- Qt Core: `QString` include path and `QLocale` for constants and formatting semantics.
- Callback integration contract: caller supplies `addTestRowFunction` accepting `NumberDoubleTestData`.

**Integration role**
- Shared fixture-like header under `tests/auto/.../shared`, intended to be included by multiple numeric formatting test files.
- Reduces duplication and keeps formatting expectations consistent across APIs relying on Qt number formatting.

**Risks / fragility**
- Long literal expected strings are brittle and hard to manually validate.
- Behavior may differ if underlying formatting implementation/locale policies change, causing broad regressions.
- `nan` textual form is assumed as lowercase `"nan"`; platform/library deviations could fail tests.
- Precision/rounding edge cases can be sensitive to implementation details and compiler/runtime differences.

**Study notes**
- Good focal points for understanding Qt formatting contracts: `'g'` exponent threshold, shortest-mode expectations, and negative-precision fallback semantics.
- `optTitle` exists specifically to avoid duplicate data tags when `(f, p, expected)` collide; useful for test-row naming logic in consumers.

