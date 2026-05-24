# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/json/simple.duplicates.json

Source group: `group-015361-e2369a46a1b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/json/CMakeLists.txt`
- **Purpose:** Defines the `tst_json` Qt auto-test target for JSON serialization/parsing behavior.
- **Important symbols/config:**
  - `json_resource_files` bundles test fixtures (`bom.json`, `test*.json`, duplicate-key variants).
  - `qt_internal_add_test(tst_json ...)` compiles `tst_qtjson.cpp` and wires `TESTDATA`.
  - `qt_internal_extend_target(... QT_NO_DOUBLECONVERSION)` toggles expected numeric formatting paths when double-conversion is unavailable.
- **Dependencies:** `Qt::CorePrivate`, `Qt::TestPrivate`, optional `Qt6BuildInternals` for standalone test mode.
- **Integration role:** Build-system entrypoint that ensures fixture files are deployed with the test binary.
- **Risks/study notes:** Numeric string expectations in tests are build-feature-sensitive (`QT_FEATURE_doubleconversion`); mismatched feature flags can look like parser regressions.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/json/bom.json`
- **Purpose:** Minimal JSON object with a UTF-8 BOM prefix.
- **Important content:** `{"info-version":"1.0"}` preceded by BOM bytes.
- **Integration role:** Used by `bom()` test to verify BOM-tolerant parsing.
- **Risks/study notes:** Editors or tooling may silently strip BOM and weaken coverage.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/json/simple.duplicates.json`
- **Purpose:** Tiny duplicate-key stress case (empty-string keys at two nesting levels).
- **Important content:** `{"":{"":0},"":0}`.
- **Integration role:** Used by duplicate-key/leak checks (`noLeakOnNameClash`).
- **Risks/study notes:** Encodes “last key wins” semantics for identical keys; useful for validating object overwrite + refcount cleanup paths.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/json/test.duplicates.json`
- **Purpose:** Large “realistic” JSON corpus with aggressive duplicate keys (`"a"` reused everywhere).
- **Important content:** Arrays/objects/numbers/strings mixed with repeated `"a"` names at multiple depths.
- **Integration role:** Feeds parser stress test for duplicate-resolution and memory management (`noLeakOnNameClash`).
- **Risks/study notes:** Expected parsed result is intentionally collapsed (last duplicate survives). Good file for catching leaks in overwritten nested containers.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/json/test.json`
- **Purpose:** Canonical broad JSON fixture with diverse token types and nested structures.
- **Important content:** Scalars, escapes, unicode, large exponents, nested product-like objects, spacing/format irregularities.
- **Integration role:** Baseline input for parser/roundtrip tests (`testParser`, `initTestCase` path discovery).
- **Risks/study notes:** Contains extreme numeric magnitudes and escape-heavy keys; behavior may vary only where tests already gate by numeric conversion feature support.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/json/test2.json`
- **Purpose:** Minimal object+array sample.
- **Important content:** `{ "foo": ["ab"] }`.
- **Integration role:** Simple fixture likely used for focused parse/top-level behavior checks.
- **Risks/study notes:** Low complexity; mainly sanity baseline.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/json/test3.duplicates.json`
- **Purpose:** Human-readable record-shaped JSON rewritten with duplicate key `"a"` everywhere.
- **Important content:** Person/address/phone-like structure but all names collapsed to `"a"`.
- **Integration role:** Duplicate-key overwrite and leak regression input.
- **Risks/study notes:** Demonstrates semantic loss under duplicates; expected parsed output keeps only last `"a"` entries per object.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/json/test3.json`
- **Purpose:** Normal non-duplicate counterpart to `test3.duplicates.json`.
- **Important content:** Standard person object (`firstName`, `lastName`, `address`, `phoneNumber`).
- **Integration role:** Clean nested-object/array fixture for parser correctness comparisons.
- **Risks/study notes:** Good control sample when debugging duplicate-key behaviors.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/json/tst_qtjson.cpp`
- **Purpose:** Comprehensive Qt JSON API test suite covering parse/serialize/equality/iterator/variant conversions/edge cases/regressions.
- **Important symbols/config:**
  - Test class: `tst_QtJson` with extensive `private slots`.
  - Macros/constants: `INVALID_UNICODE`, `UNICODE_NON_CHARACTER`, `UNICODE_DJE`.
  - Uses private headers (`private/qjson_p.h`, `private/qnumeric_p.h`) for deep/internal behavior checks.
  - Feature/platform gates: `QT_NO_DOUBLECONVERSION`, denormal support checks, QNX/VxWorks/WASM skips, sanitizer stack-size bump in `nesting()`.
- **Dependencies:** Qt Test framework, Core JSON types (`QJsonValue/Object/Array/Document`), `QVariant` ecosystem, `QDataStream`, C++ ranges (conditionally).
- **Integration role:** Primary regression and conformance harness for Qt Core JSON subsystem; validates API contracts and many historical bugfixes (`QTBUG-*` comments).
- **Key risk areas covered by tests:**
  - Numeric precision/formatting boundaries (int64 vs double, denormals, infinities/NaN -> `null`).
  - Parse error classification/offset accuracy.
  - Duplicate-key semantics (`last wins`) and non-leak behavior.
  - Copy-on-write/detach correctness for objects/arrays/refs/iterators.
  - Escape/unicode/surrogate handling and long-string/key boundary behavior.
- **Study notes:** Start with `fromJsonErrors`, `parseTopLevelErrors`, `noLeakOnNameClash`, `testNumbers_*`, and `objectItemsRange` to understand parser correctness, memory-safety assumptions, numeric edge policy, and modern iterator/range contracts.

