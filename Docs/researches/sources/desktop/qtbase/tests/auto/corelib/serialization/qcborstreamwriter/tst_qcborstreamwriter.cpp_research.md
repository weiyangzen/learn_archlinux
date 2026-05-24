# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qcborstreamwriter/tst_qcborstreamwriter.cpp

Source group: `group-015363-6ab4bf9f24b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qcborstreamwriter/CMakeLists.txt`

**Purpose**
- Defines the `tst_qcborstreamwriter` Qt auto-test target and its build context for standalone and in-tree Qt builds.

**Important symbols / configuration**
- Conditional bootstrap:
  - If not building inside Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), sets `cmake_minimum_required(3.16)`, project name, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- `qt_internal_add_test(tst_qcborstreamwriter ...)`:
  - Source: `tst_qcborstreamwriter.cpp`
  - Extra include dir: TinyCBOR test data path (`src/3rdparty/tinycbor/tests`)
  - `NO_BATCH` with comment `QTBUG-121815` (test execution mode workaround)
  - Defines: `QTEST_THROW_ON_FAIL`, `QTEST_THROW_ON_SKIP`

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`), Qt6 build internals for standalone mode.
- TinyCBOR test data headers/sources reachable via include path.

**Integration role**
- Wires this test into Qt’s corelib serialization test suite, ensuring the test can run both as part of Qt and standalone.

**Risks**
- Relative include path to TinyCBOR tests is brittle to tree layout changes.
- `NO_BATCH` indicates known infrastructure instability/history (tracked by bug ref).
- Hard requirement on throw-on-fail behavior can break if defines/config drift.

**Study notes**
- This file is mostly harness config; behavioral expectations are in the `.cpp` test logic and TinyCBOR shared test vectors.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qcborstreamwriter/tst_qcborstreamwriter.cpp`

**Purpose**
- Validates `QCborStreamWriter` encoding correctness against known vectors (sourced from TinyCBOR tests), across primitive types, strings, arrays/maps, and tags.
- Verifies both writer backends: direct `QByteArray*` and `QIODevice*` (`QBuffer`).

**Important symbols / behavior**
- `tst_QCborStreamWriter` test object with data-driven slots:
  - `fixed`, `strings`, `nonAsciiStrings`, `arraysAndMaps`, `tags`, `arrays`, `maps`.
- `#include "encoder/data.cpp"` pulls shared test vectors/helpers/types:
  - Used symbols include `addColumns`, `addFixedData`, `addStringsData`, `addArraysAndMaps`, `Tag`, `Map`, `IndeterminateLengthArray`, `IndeterminateLengthMap`, `NegativeInteger`, `SimpleType`, etc.
- `encodeVariant(QCborStreamWriter&, const QVariant&)`:
  - Manual dispatch by `QMetaType` + custom metatype IDs.
  - Covers ints/uints/bool/double/float/string/bytearray/null/undefined.
  - Recurses for tags and nested arrays/maps.
  - Explicit `startArray/startMap` with fixed or indeterminate length; enforces `endArray/endMap` success via `QVERIFY`.
- `compare(...)`:
  - Global data column `useDevice` toggles backend and compares binary output.
- `nonAsciiStrings()`:
  - Tests UTF-8 and Latin-1 append overloads (`QString`, `QUtf8StringView`, `QLatin1String`) and validates CBOR string-length prefixes/content.

**Dependencies**
- Qt Test (`QTest`), `QCborStreamWriter`, `QBuffer`, Qt metatype system (`QMetaType`, `qMetaTypeId`, `QVariant`).
- TinyCBOR test dataset (`encoder/data.cpp`) through CMake-added include directory.

**Integration role**
- Acts as compatibility/correctness guard between Qt CBOR writer behavior and established TinyCBOR encoding expectations.
- Exercises API overloads and container/tag recursion paths likely used by higher-level serialization code.

**Risks**
- Strong coupling to included `.cpp` test data file (non-modular include pattern).
- Manual type-switch in `encodeVariant` can miss new/changed metatypes (falls into `QFAIL`).
- Binary literals in expected outputs are precise but brittle; small spec/implementation changes may produce broad test churn.
- Latin-1 pathway intentionally conditional (`isLatin1`), so non-Latin1 misuse risk is acknowledged but only indirectly tested.

**Study notes**
- Good focal point to understand Qt’s CBOR writer contract and expected canonical byte layout.
- For further source research, inspect TinyCBOR `encoder/data.cpp` definitions to map every custom helper/type used here.

