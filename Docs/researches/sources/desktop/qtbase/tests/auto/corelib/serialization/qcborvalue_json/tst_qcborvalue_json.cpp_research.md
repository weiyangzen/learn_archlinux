# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qcborvalue_json/tst_qcborvalue_json.cpp

Source group: `group-015365-601e4f36c8d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qcborvalue_json/CMakeLists.txt`

**Purpose**
- Defines the `tst_qcborvalue_json` Qt autotest target for CBOR/JSON conversion behavior in Qt Core serialization tests.

**Important symbols / configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` initializes a minimal standalone test project.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)` pulls Qt test build internals when outside full Qt build.
- Test registration:
  - `qt_internal_add_test(tst_qcborvalue_json SOURCES tst_qcborvalue_json.cpp)` creates the test binary and wires source.

**Dependencies**
- CMake `>= 3.16` in standalone mode.
- Qt internal CMake API (`qt_internal_add_test`) and `Qt6BuildInternals`.

**Integration role**
- Build-system entrypoint connecting this specific test source into Qt’s test infrastructure in both in-tree and standalone contexts.

**Risks**
- Uses Qt internal CMake functions/components; portability outside Qt’s expected build environment is limited.
- Standalone condition logic is easy to misread; incorrect flags could skip needed project/package setup.

**Study notes**
- This file is intentionally minimal; most behavior is delegated to Qt’s internal test macros.
- Key thing to verify when debugging build failures: whether test is being built in-tree vs standalone, since dependency path changes.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qcborvalue_json/tst_qcborvalue_json.cpp`

**Purpose**
- Validates round-trip and conversion semantics among `QCborValue`, `QVariant`, and `QJsonValue` (plus arrays/maps) including tagged data and non-string CBOR map keys.

**Important symbols / test surface**
- Test class: `tst_QCborValue_Json` with data-driven slots:
  - `toVariant_data` / `toVariant`
  - `toJson_data` / `toJson`
  - `taggedByteArrayToJson_data` / `taggedByteArrayToJson`
  - `fromVariant_data` / `fromVariant`
  - `fromJson_data` / `fromJson`
  - `nonStringKeysInMaps_data` / `nonStringKeysInMaps`
- Meta registration: `Q_DECLARE_METATYPE(QCborValue)` enables typed columns/fetching in QTest.
- Entry point: `QTEST_MAIN(tst_QCborValue_Json)`.

**Key behaviors being asserted**
- Canonical primitive conversions (null/bool/int/double/string).
- Edge numeric handling:
  - `NaN` handled via classification check (`qIsNaN`) due to non-equality semantics.
  - `±Inf`/`NaN` to JSON expected as invalid/default `QJsonValue`.
- Extended CBOR types mapped to JSON strings:
  - `QByteArray` base64url by default.
  - `QDateTime` ISO format with ms.
  - `QUrl` fully encoded in JSON.
  - `QRegularExpression`, `QUuid` string forms.
- Tag behavior:
  - Most tags ignored in generic conversion (`Signature` case).
  - Byte-array expectation tags (`ExpectedBase64url`, `ExpectedBase64`, `ExpectedBase16`) drive JSON string encoding.
- Container propagation:
  - Single and repeated values in `QCborArray`/`QCborMap` converted to `QVariantList/Map/Hash` and `QJsonArray/Object`.
  - Nested map/array structures verified.
- `fromVariant` coverage includes multiple integer widths/signs and `float`/`qfloat16`.
- Non-string map keys:
  - Confirm stringification in `toVariantMap()` and `toJsonObject()` for numbers, bool/null/undefined, simple type, byte arrays/tags, arrays/maps, and Qt types.

**Dependencies**
- Qt Core + Test stack:
  - `QCborValue`, `QCborArray`, `QCborMap`, `QCborKnownTags`, `QCborSimpleType`
  - `QVariant`, `QJsonValue/Object/Array`, `QMetaEnum`, `QMetaType`
  - `QDateTime`, `QUrl`, `QRegularExpression`, `QUuid`
  - QTest framework macros/utilities.

**Integration role**
- Acts as a regression/contract test for serialization boundary rules between CBOR, QVariant, and JSON in Qt Core.
- Guards behavior relied on by higher-level Qt code that serializes heterogeneous data.

**Risks / fragility**
- Some cases use runtime-generated values (`currentDateTimeUtc`, `createUuid`), but comparisons are internal and deterministic per test row; still can complicate failure triage.
- Stringification expectations for non-string keys (notably `undefined`) encode policy decisions that may be debated (`"undefined"` comment hints ambiguity).
- JSON handling of non-finite doubles is policy-sensitive and can regress if Qt JSON semantics change.

**Study notes**
- This is a strong example of Qt’s table-driven testing style; `toVariant_data()` is reused by `toJson_data()` to keep expectations aligned.
- The file documents practical conversion policy, especially where CBOR expresses types JSON cannot represent directly.

