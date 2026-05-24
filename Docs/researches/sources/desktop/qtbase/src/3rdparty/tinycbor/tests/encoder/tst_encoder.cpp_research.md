# Research: sources/desktop/qtbase/src/3rdparty/tinycbor/tests/encoder/tst_encoder.cpp

Source group: `group-014046-973ac4534bd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/tinycbor/tests/encoder/data.cpp`

**Purpose**
- Defines reusable test data builders for TinyCBOR encoder tests using `QTest::newRow`.
- Encodes expected CBOR bytes plus Qt-side input values (`QVariant`) for fixed scalars, strings, arrays/maps, indefinite containers, tags, and half-float cases.

**Important symbols / configuration**
- Custom metatypes: `NegativeInteger`, `SimpleType`, `Float16Standin`, `Tag`, `Map`, `IndeterminateLengthArray`, `IndeterminateLengthMap` with `Q_DECLARE_METATYPE`.
- Bit-pattern float helpers: `myNaNf/myInff/myNInff/myNaN/myInf/myNInf` ensure deterministic IEEE values via `memcpy`.
- Fixture helpers: `raw()`, `make_list()`, `make_map()`, `make_ilarray()`, `make_ilmap()`.
- Dataset builders: `addHalfFloat`, `addColumns`, `addFixedData`, `addStringsData`, `addArraysAndMaps`.
- Qt-version gate:
  - `QT_VERSION < 5.9`: uses `Float16Standin`.
  - `>= 5.9`: uses real `qfloat16` rows.

**Dependencies**
- `QtTest` and Qt Core containers/types (`QVariant`, `QByteArray`, `QString`, `QVector`, `QPair`).
- CBOR tag type `CborTag` is referenced, relying on surrounding translation unit includes.

**Integration role**
- Not a standalone compilation unit; intended to be `#include`d by test driver (`tst_encoder.cpp`) to populate QTest data tables.
- Supplies the canonical expected byte sequences used by multiple test slots.

**Risks / caveats**
- Coverage is broad but hand-curated; maintenance risk if CBOR encoding policy changes.
- `QVariant`-based type dispatch in downstream code depends on exact metatype registration and conversion behavior.
- NaN behavior is non-comparable numerically; dataset correctly uses explicit NaN constructors, but validation must be bit/semantic aware.

**Study notes**
- Strong boundary-value coverage: integer cutovers (23/24, 255/256, etc.), signed/negative CBOR major type 1 semantics, infinities/NaNs, short/long strings, nested containers.
- Indefinite-length container rows explicitly exercise break byte (`0xff`) handling and nesting interactions.
- Map rows preserve insertion order via `QVector<QPair<...>>`, useful for deterministic expected bytes.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/tinycbor/tests/encoder/tst_encoder.cpp`

**Purpose**
- Main QtTest suite for TinyCBOR encoding API behavior.
- Verifies both value encoding correctness and error-path behavior (OOM, too few/many items, illegal simple types, writer callback failures).

**Important symbols / configuration**
- `tst_Encoder` test slots cover:
  - Half-float conversion/encoding (`floatAsHalfFloat*`, `halfFloat*`).
  - Core scalar/strings/containers/tags (`fixed`, `strings`, `arraysAndMaps`, `tags`, `arrays`, `maps`).
  - API-level behavior (`writerApi`, `writerApiFail`, `shortBuffer`, `tooShort*`, `tooBig*`, `encodeRaw`, `illegalSimpleType`).
- `encodeVariant(CborEncoder*, const QVariant&)`:
  - Central recursive adapter from Qt dynamic types to TinyCBOR C API calls.
  - Handles custom wrapper types (`NegativeInteger`, `SimpleType`, `Tag`, indefinite array/map wrappers).
- Utilities:
  - `encodeOne` initializes encoder and checks postconditions.
  - `compare` overloads for generic function testing vs expected byte array.
- Compatibility shims:
  - `qfloat16` include under `QT_VERSION >= 5.9`.
  - `t17::as_const` fallback for pre-C++17.

**Dependencies**
- TinyCBOR C API (`cbor.h`) and error strings.
- Qt Test framework, Qt metaobject/metatype system, `QBuffer`/`QIODevice` for writer-callback tests.
- In-file inclusion of `data.cpp` for row generation.

**Integration role**
- Serves as conformance/regression guard for Qt’s vendored TinyCBOR encoder behavior under Qt-type inputs.
- Exercises both “buffer-backed encoder” and “writer callback encoder” modes, aligning test coverage with primary integration surfaces.

**Risks / caveats**
- `encodeVariant` is test-side logic; if it diverges from intended production usage patterns, tests may pass while real callers differ.
- Error aggregation uses bitwise OR in recursive paths; acceptable for these tests but can blur first-failure provenance.
- Deeply nested structures are recursive and could stress stack in extreme cases (not targeted here).
- Map encoding checks byte order as inserted; does not test canonical CBOR key ordering policy.

**Study notes**
- `shortBuffer` validates `cbor_encoder_get_extra_bytes_needed`, giving strong confidence in partial-buffer diagnostics.
- `tooShort*`/`tooBig*` specifically test `cbor_encoder_close_container_checked` contract for fixed-length containers.
- `floatAsHalfFloatNaN` validates NaN class/shape instead of exact payload, which is appropriate for cross-platform floating behavior.
- `QTEST_MAIN(tst_Encoder)` confirms this is an executable QtTest entrypoint.

