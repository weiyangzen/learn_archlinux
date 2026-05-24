# Research: sources/desktop/qtbase/tests/benchmarks/corelib/json/tst_bench_qtjson.cpp

Source group: `group-016889-becd0dc2ee50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/corelib/json/CMakeLists.txt`
- **Purpose:** Declares a Qt benchmark executable `tst_bench_qtjson` for JSON performance tests in `corelib/json`.
- **Important symbols/config:** `qt_internal_add_benchmark(...)`, `SOURCES tst_bench_qtjson.cpp`, `LIBRARIES Qt::Test`.
- **Dependencies:** Build-time dependency on Qt’s internal CMake API and `Qt::Test`.
- **Integration role:** Wires this benchmark into QtBase’s benchmark test suite so it is discoverable/run with Qt test infrastructure.
- **Risks:** Minimal in this file; any runtime behavior is entirely in the C++ benchmark source.

### `sources/desktop/qtbase/tests/benchmarks/corelib/json/numbers.json`
- **Purpose:** Numeric-focused JSON fixture for parser benchmarking and numeric token coverage.
- **Important contents:** Integers, negative reals, scientific notation (`e`/`E`), zero/one literals, top-level array containing object + numeric array.
- **Dependencies:** Consumed by `parseNumbers()` via `QFINDTESTDATA`.
- **Integration role:** Provides a compact dataset to isolate number parsing overhead from broader JSON structure complexity.
- **Risks:** Top-level type is array, so code paths assuming object semantics may silently produce empty objects if not checked.
- **Study notes:** Useful for validating float/exponent parsing behavior and conversion stability under Qt JSON parser.

### `sources/desktop/qtbase/tests/benchmarks/corelib/json/test.json`
- **Purpose:** Large, heterogeneous stress fixture for JSON parsing, traversal, and variant conversion.
- **Important contents:** Mixed scalar/object/array roots, escapes/control chars/unicode, spaced/compact arrays, deeply nested product-like records, repeated large subtrees.
- **Dependencies:** Used by `parseJson()`, `parseJsonToVariant()`, and iterator traversal benchmarks.
- **Integration role:** Simulates real-world noisy payloads plus edge-case syntax/features to exercise parser and iterator APIs under load.
- **Risks:** Large size and repeated payloads can dominate benchmark by allocation/cache effects; includes encoding-looking artifacts (`IphoneÂ®`) that may reflect source-data quality issues rather than parser defects.
- **Study notes:** Good corpus for comparing `QJsonDocument::fromJson` vs `toVariant` overhead and key/value access API costs.

### `sources/desktop/qtbase/tests/benchmarks/corelib/json/tst_bench_qtjson.cpp`
- **Purpose:** Implements QtTest benchmarks for JSON parse, conversion, insertion, and iterator access patterns.
- **Important symbols/config:**
- `BenchmarkQtJson` test class with slots: `parseNumbers`, `parseJson`, `parseJsonToVariant`, `jsonObjectInsert`, `variantMapInsert`, and iterator variants.
- `QBENCHMARK` blocks define measured regions.
- `QFINDTESTDATA` locates fixture files.
- `Iteration::visitObject/visitArray` recursively traverse nested JSON.
- `iteratorKeyImpl` template benchmarks combinations of `key()`/`keyView()` and `toString()`/`toStringView()`.
- **Dependencies:** `Qt::Test`, `QJsonDocument/QJsonObject/QJsonArray`, `QFile`, `QVariantMap`.
- **Integration role:** Core executable logic behind the CMake benchmark target; produces comparative microbenchmarks for Qt JSON APIs.
- **Risks:**
- `parseNumbers()` and `parseJson()` call `doc.object()` even though fixtures are top-level arrays, so object extraction is effectively empty and unvalidated.
- `jsonObjectInsert()`/`variantMapInsert()` keep containers outside `QBENCHMARK`; repeated iterations likely overwrite existing keys, potentially skewing insertion cost after first pass.
- Unused locals (`test`) suggest leftover code/noise.
- Recursive traversal could be stack-sensitive on deeply nested inputs (not extreme in current fixture).
- **Study notes:** Main experimental axis is API-level cost comparison (`QString` vs view APIs, JSON object insert vs QVariantMap insert, parse-only vs parse+variant conversion).

