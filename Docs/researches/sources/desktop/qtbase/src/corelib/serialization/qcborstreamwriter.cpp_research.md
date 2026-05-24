# Research: sources/desktop/qtbase/src/corelib/serialization/qcborstreamwriter.cpp

Source group: `group-014237-222675bb2b59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/serialization/qcborstreamwriter.cpp`
- **Purpose:** Implements `QCborStreamWriter` (streaming CBOR encoder) over `QIODevice`/`QByteArray`, with TinyCBOR encoder C files embedded via callback-based writer.
- **Important symbols/configuration:**
  - `QCborStreamWriterPrivate` manages `CborEncoder`, container stack, and device ownership.
  - `qt_cbor_encoder_write_callback` bridges TinyCBOR writes to `QIODevice::write`.
  - Container lifecycle via `createContainer()` / `closeContainer()` with `qWarning()` on mismatch (`TooFewItems`, `TooManyItems`).
  - Compile-time gates/macros: `CBOR_ENCODER_*`, `QT_BOOTSTRAPPED` constructor/`qfloat16` exclusion.
- **Dependencies:** TinyCBOR C sources (`cborencoder*.c`), Qt core IO/string internals (`QIODevice`, `QBuffer`, `QUtf8` conversion utilities).
- **Integration role:** Low-level write backend used by higher-level `QCborValue::toCbor()` to emit canonical/non-canonical CBOR tokens incrementally.
- **Risks:**
  - Writer mostly ignores encoder return values except container close path; IO errors are signaled via callback but not surfaced as API status.
  - API allows producing structurally/semantically invalid CBOR (unpaired tags, wrong map/array counts, non-UTF8 via `appendTextString`).
  - No thread-safety guards beyond reentrancy guarantees.
- **Study notes:** Focus on `createContainer` 32-bit size fallback and warning behavior; map/array correctness is validated only at `endMap`/`endArray`.

### `sources/desktop/qtbase/src/corelib/serialization/qcborstreamwriter.h`
- **Purpose:** Public API for one-way CBOR stream emission.
- **Important symbols/configuration:**
  - Overloaded `append(...)` for integer, float, string/byte, tag, simple types.
  - `startArray/startMap` with optional explicit counts and matching `end*`.
  - `Q_DISABLE_COPY`; PIMPL via `std::unique_ptr<QCborStreamWriterPrivate>`.
  - Feature gates: `QT_BOOTSTRAPPED`, `QT_NO_CAST_FROM_ASCII`, compatibility overload guards (`QT_CORE_REMOVED_SINCE`).
- **Dependencies:** `qcborcommon.h` types (`QCborTag`, `QCborSimpleType`, etc.), `QIODevice`, Qt string views.
- **Integration role:** Stable facade around `qcborstreamwriter.cpp`; consumed by app code and `QCborValue` serialization path.
- **Risks:** API is permissive and does not enforce canonical key ordering, unique map keys, or tag correctness.
- **Study notes:** Header comments explicitly state no chunked-string encoding API.

### `sources/desktop/qtbase/src/corelib/serialization/qcborvalue.cpp`
- **Purpose:** Core CBOR value model implementation: storage, comparison, conversion, decoding, encoding, extended-tag normalization, and debug/hash/datastream integration.
- **Important symbols/configuration:**
  - Memory/safety limits: `MaxAcceptableMemoryUse`, `MaximumRecursionDepth`, `MaximumPreallocatedElementCount`.
  - Internal comparison engine: `typeOrder`, `compareElementRecursive`, UTF-8 canonical-order string comparators.
  - Decode path: `decodeValueFromCbor`, `decodeStringFromCbor`, `createContainerFromCbor`, tag post-processing (`convertToExtendedType`).
  - Encode path: `encodeToCbor`, `writeDoubleToCbor`, `EncodingOptions` handling (`UseFloat`, `UseFloat16`, `UseIntegers`).
  - Array/map mutation semantics via `operator[]`, `convertArrayToMap`, `findOrAddMapKey`.
- **Dependencies:** `QCborStreamReader`/`QCborStreamWriter`, container internals (`QCborContainerPrivate`), Qt date/url/uuid/regex facilities, UTF conversion internals.
- **Integration role:** Central bridge between raw CBOR token streams and Qt-friendly typed value semantics; shared by JSON conversion and datastream operators.
- **Risks:**
  - Complex ownership/refcount transitions (`replaceAt_complex`, detach/clone paths) are bug-prone.
  - Decoding must defend against hostile inputs; code clamps allocations/recursion but still handles many edge cases.
  - Ordering semantics intentionally CBOR-canonical, not lexical/string-natural; caller surprise risk.
  - Some invalid states survive as `QCborValue::Invalid` and may propagate if unchecked.
- **Study notes:** Read together with `qcborvalue_p.h` to understand element/byte-data layout and copy-on-write behavior.

### `sources/desktop/qtbase/src/corelib/serialization/qcborvalue.h`
- **Purpose:** Public CBOR value API (`QCborValue`, `QCborValueConstRef`, `QCborValueRef`) with type system, accessors, conversion APIs, and serialization hooks.
- **Important symbols/configuration:**
  - `Type` enum maps CBOR major types and Qt extended types (`DateTime`, `Url`, `RegularExpression`, `Uuid`).
  - `EncodingOption` / `DiagnosticNotationOption` flag sets.
  - `fromCbor`/`toCbor`, `fromVariant`/`toVariant`, `fromJsonValue`/`toJsonValue`.
  - Ref proxy classes for mutable/const access into array/map storage.
- **Dependencies:** Public Qt types (`QDateTime`, `QUrl`, `QUuid`, `QVariant`) and CBOR common types.
- **Integration role:** Main user-facing abstraction for CBOR DOM-style processing.
- **Risks:** Overloaded `operator[]` mutating semantics can implicitly convert arrays to maps; can surprise callers and alter data model.
- **Study notes:** `isTag_helper` treats extended types as tags, which affects comparison and interoperability assumptions.

### `sources/desktop/qtbase/src/corelib/serialization/qcborvalue_p.h`
- **Purpose:** Private storage/runtime internals for CBOR values and containers.
- **Important symbols/configuration:**
  - `QtCbor::Element` (16-byte tagged union entry) and flags (`IsContainer`, `HasByteData`, `StringIsUtf16`, `StringIsAscii`).
  - `QtCbor::ByteData` inline payload header abstraction.
  - `QCborContainerPrivate` shared-data container with copy-on-write, compaction, insertion/replacement/extraction helpers, map-key search/add templates, decode helpers.
- **Dependencies:** `qcborvalue.h`, optional `qcborstreamreader.h`, string converter private APIs.
- **Integration role:** Performance-critical backing store used by `QCborValue`, `QCborArray`, `QCborMap`, and JSON-private adapters.
- **Risks:**
  - Manual memory layout/alignment and `QByteArray` offset arithmetic are sensitive to overflow and corruption bugs.
  - Complex container mutation paths require strict refcount and flag discipline.
- **Study notes:** Key file for auditing memory safety and correctness of value lifetimes/views (`QAnyStringView` return paths).

### `sources/desktop/qtbase/src/corelib/serialization/qdatastream.cpp`
- **Purpose:** Implements binary stream serialization/deserialization over `QIODevice` for primitive and Qt types, with transaction support.
- **Important symbols/configuration:**
  - Status/precondition macros: `CHECK_STREAM_*`.
  - Version-dependent behavior (`version() < 6` integer format, `Qt_6_7` extended size format).
  - Transaction API: `startTransaction`, `commitTransaction`, `rollbackTransaction`, `abortTransaction`.
  - Size-encoded blob I/O: `readBytes`/`writeBytes`, `readQSizeType` integration.
- **Dependencies:** `QIODevice`, `QBuffer`, endian helpers (`qbswap`), stream-version metadata.
- **Integration role:** General Qt serialization substrate; used by CBOR operators (`operator<< >>` for `QCborValue`) and many container/type streamers.
- **Risks:**
  - Documentation explicitly warns it is not resilient to untrusted/corrupt data.
  - Memory allocation based on stream-provided lengths can be large; newer APIs add `SizeLimitExceeded`, but trust assumptions remain.
  - Status handling in nested transactions can be misused by callers.
- **Study notes:** Security posture is “trusted-input oriented”; this is important when evaluating any parser pipeline that accepts external bytes.

### `sources/desktop/qtbase/src/corelib/serialization/qdatastream.h`
- **Purpose:** Public interface for `QDataStream`, including versioning, endianness, status model, transactional reads, primitive and container operators.
- **Important symbols/configuration:**
  - `Version` enum through `Qt_6_12`, with compile-time guard requiring updates for new Qt versions.
  - `Status` includes `SizeLimitExceeded`.
  - `NullCode`/`ExtendedSize` length markers and helpers `readQSizeType`/`writeQSizeType`.
  - Template helpers for container serialization in `QtPrivate`.
- **Dependencies:** Core Qt container/type traits and `QIODeviceBase`.
- **Integration role:** Contract layer for all binary Qt streaming; extends to associative/sequential STL-like and Qt containers.
- **Risks:** API permits serializing arbitrary sizes/types; safety depends on caller trust boundary and status checks.
- **Study notes:** Inline enum and template operators are part of ABI/behavior compatibility matrix across Qt versions.

### `sources/desktop/qtbase/src/corelib/serialization/qjson_p.h`
- **Purpose:** Private glue between JSON internals and CBOR-backed storage (`QCborValue`/`QCborContainerPrivate`).
- **Important symbols/configuration:**
  - `QJsonPrivate::ObjectIterator` adapts flat key/value element arrays as pair-like iterators.
  - `QJsonPrivate::Value` exposes low-level accessors (`container`, `indexHelper`, `elementHelper`, `fromTrustedCbor`).
  - `Variant` helper declarations for QVariant->JSON object/array conversion.
- **Dependencies:** `qjsonvalue.h`, `qcborvalue.h`, private `qcborvalue_p.h`, and pre-Qt7 JSON container headers under version guards.
- **Integration role:** Internal interoperability path allowing JSON APIs to reuse CBOR container representation efficiently.
- **Risks:** Private API with layout assumptions (`key` at even index, `value` at odd index); fragile if underlying element structure changes.
- **Study notes:** Useful for understanding why JSON and CBOR container operations share behavior/perf traits in Qt internals.

