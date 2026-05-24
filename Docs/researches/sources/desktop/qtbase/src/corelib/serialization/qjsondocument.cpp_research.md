# Research: sources/desktop/qtbase/src/corelib/serialization/qjsondocument.cpp

Source group: `group-014238-5f40ef380273`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/serialization/qjsonarray.cpp`
- **Purpose:** Implements `QJsonArray` behavior (storage, mutation, conversion, equality, hashing, debug/datastream I/O) on top of CBOR-backed container data.
- **Important symbols/config:** `QJsonArray::insert/removeAt/takeAt/replace/contains`, `detach(qsizetype reserve)`, `comparesEqual`, `qHash`, `operator<<` (`QDebug`, `QDataStream`); `QT_NO_VARIANT`, `QT_NO_DEBUG_STREAM`, `QT_NO_DATASTREAM`.
- **Dependencies:** `QCborContainerPrivate`, `QCborArray`, `QJsonPrivate::Value`, `QJsonPrivate::Writer`, `QJsonDocument`.
- **Integration role:** Core JSON array API; bridges JSON<->variant and JSON<->CBOR; shared by `QJsonValue`, `QJsonDocument`, and stream/debug serialization.
- **Risks:** Heavy reliance on implicit sharing + detach; iterator invalidation on mutation; `Q_ASSERT`-guarded bounds in some mutators (release builds rely on caller correctness).
- **Study notes:** Track when Undefined maps to JSON null (`insert` special-cases undefined); verify COW behavior through `begin()/end()` (non-const detaches).

## `sources/desktop/qtbase/src/corelib/serialization/qjsonarray.h`
- **Purpose:** Public API and iterator definitions for `QJsonArray`.
- **Important symbols/config:** STL-style iterator/const_iterator, strong ordering helpers (`compareThreeWay`), `Q_DECLARE_EQUALITY_COMPARABLE...`, move ops, `fromVariantList/toVariantList`.
- **Dependencies:** `QJsonValueRef/QJsonValueConstRef`, `QCborContainerPrivate`, `QJsonDocument`, `QCborArray`.
- **Integration role:** Contract layer exposing array semantics while hiding CBOR internals; provides ABI/version-gated behavior (`QT_CORE_REMOVED_SINCE`, Qt 7 inline paths).
- **Risks:** Iterator arithmetic uses shared internal index state; misuse after mutation is undefined; version guards can change behavior across Qt 6/7.
- **Study notes:** Compare pre-Qt7 vs Qt7 `QJsonValueConstRef` backing and ordering macro usage for ABI compatibility.

## `sources/desktop/qtbase/src/corelib/serialization/qjsoncbor.cpp`
- **Purpose:** Implements JSON↔CBOR↔QVariant conversion logic for `QCborValue/Array/Map` and `QJsonValue/Object/Array`.
- **Important symbols/config:** `ConversionMode`, `qt_convertToJson`, `makeString`, `maybeEncodeTag/encodeTag`, special tag handling (`ExpectedBase*`, `Url`, `Uuid`), `QCborValue::fromJsonValue/fromVariant/toVariant`.
- **Dependencies:** `QCborValue` internals (`QCborContainerPrivate`, `Element`, `ByteData`), `QJsonPrivate::Value`, `QUrl`, `QUuid`, `qnumeric`.
- **Integration role:** Central normalization point for lossy/lossless type mapping and recursive conversion semantics.
- **Risks:** Intentional information loss (tags, undefined/null conflation in containers, key stringification, numeric precision edges); behavior differs under `QT_BOOTSTRAPPED` and `QT_NO_VARIANT`.
- **Study notes:** Validate edge cases: NaN/Inf, large integers, byte-array encodings, tagged URL/UUID conversion, map key canonicalization.

## `sources/desktop/qtbase/src/corelib/serialization/qjsondocument.cpp`
- **Purpose:** Implements document wrapper for top-level JSON object/array, parsing, serialization, variant conversion, and indexing helpers.
- **Important symbols/config:** `QJsonDocumentPrivate{QCborValue value}`, constructors from object/array, `fromJson`, `toJson`, `operator[]`, datastream operators.
- **Dependencies:** `QJsonPrivate::Parser`, `QJsonPrivate::Value`, `QCborMap/Array`, `QJsonObject/Array/Value`.
- **Integration role:** Entry point for full-document parse/emit and container ownership boundary.
- **Risks:** `fromJson` rejects valid primitive top-level JSON for document use (sets `IllegalValue`); `isEmpty()` effectively mirrors nullness (`d` only), which can surprise callers.
- **Study notes:** Distinguish `isNull`, `isEmpty`, `isArray/isObject` semantics; verify datastream corruption handling via parse error propagation.

## `sources/desktop/qtbase/src/corelib/serialization/qjsondocument.h`
- **Purpose:** Public interface for `QJsonDocument`.
- **Important symbols/config:** `JsonFormat` compatibility aliasing (`QJsonDocument` vs `QJsonValue` enum by version), move/swap inline since 6.12, equality declarations.
- **Dependencies:** `QJsonParseError`, forward-declared JSON types, private parser friendship.
- **Integration role:** API boundary for document-level JSON workflows with stable ABI wrappers around internal CBOR value.
- **Risks:** Version-conditional API surface can affect downstream source compatibility.
- **Study notes:** Track Qt version branches (`QT_VERSION_CHECK`, `QT_BOOTSTRAPPED`) when auditing behavior differences.

## `sources/desktop/qtbase/src/corelib/serialization/qjsonobject.cpp`
- **Purpose:** Implements `QJsonObject` map semantics, sorted-key lookup/insert/remove/take/find, conversions, equality, hashing, and stream/debug output.
- **Important symbols/config:** `indexOf` (binary search over sorted keys), `insertImpl/insertAt`, `removeImpl/takeImpl`, `detach(reserve*2)`, `removeAt(index)` pair-removal.
- **Dependencies:** `QCborContainerPrivate`, `QJsonPrivate::ConstKeyIterator`, `QJsonValueRef`, `QCborMap`, writer/debug helpers.
- **Integration role:** Core object storage/manipulation layer; guarantees deterministic key order and duplicate-key overwrite behavior through parser+sorted storage model.
- **Risks:** Pair-index math (`key,value` interleaving) is error-prone; detach discipline is critical for COW correctness; `Undefined` insertion deletes key.
- **Study notes:** Verify key ordering assumptions and iterator invalidation rules; inspect `fromVariantHash` note (not most efficient) for performance-sensitive paths.

## `sources/desktop/qtbase/src/corelib/serialization/qjsonobject.h`
- **Purpose:** Public API/iterators/key-value iterators for `QJsonObject`.
- **Important symbols/config:** iterator/const_iterator with strong ordering, `keyValueBegin/End`, `asKeyValueRange`, overloads for `QStringView`/`QLatin1StringView`.
- **Dependencies:** `QJsonValueRef/ConstRef`, `QKeyValueIterator`, `QCborContainerPrivate`.
- **Integration role:** Exposes object operations and iteration ergonomics while binding to CBOR-backed shared storage.
- **Risks:** Non-const iterators detach on `begin()/end()`, so accidental COW/cost possible; cross-version compatibility branches around comparison operators and internals.
- **Study notes:** Prefer view-based APIs to avoid allocations; watch ABI-guarded members (`keyAt/valueAt` only pre-Qt7).

## `sources/desktop/qtbase/src/corelib/serialization/qjsonparseerror.h`
- **Purpose:** Declares parse error structure and error enum for JSON parser failures.
- **Important symbols/config:** `ParseError` enum (`DeepNesting`, `DocumentTooLarge`, etc.), `offset` type switch (`int` vs `qint64` for Qt7), `errorString()`.
- **Dependencies:** core type/config headers only.
- **Integration role:** Shared error-reporting contract between parser and public APIs (`QJsonDocument::fromJson`, `QJsonValue::fromJson`).
- **Risks:** Offset width change across major version can affect downstream assumptions.
- **Study notes:** Map enum values to parser call-sites in `qjsonparser.cpp` for diagnostics coverage.

## `sources/desktop/qtbase/src/corelib/serialization/qjsonparser.cpp`
- **Purpose:** Implements UTF-8 JSON parser producing CBOR-backed `QCborValue`.
- **Important symbols/config:** `nestingLimit=1024`, tokenization (`eatBOM/eatSpace/nextToken`), recursive `parseObject/parseArray/parseValue/parseNumber/parseString`, `sortContainer` + duplicate-key resolution (“keep last”).
- **Dependencies:** `QJsonPrivate::Parser` private header, `QCborContainerPrivate`, UTF-8 helpers (`QUtf8Functions`), numeric helpers.
- **Integration role:** Security-critical ingestion path for all JSON text parsing in this module family.
- **Risks:** Parser is intentionally permissive for unknown escape sequences; recursion depth bounded but still heavy on deeply nested inputs; numeric parsing delegates to `QByteArray` conversions and may have edge-case costs.
- **Study notes:** Fuzz priorities: malformed UTF-8, escape handling, boundary numbers, duplicate keys, trailing garbage, nesting-depth enforcement.

## `sources/desktop/qtbase/src/corelib/serialization/qjsonparser_p.h`
- **Purpose:** Private declaration of `QJsonPrivate::Parser`.
- **Important symbols/config:** parser state (`head/json/end`, `nestingLevel`, `lastError`, shared `container`) and core parse methods.
- **Dependencies:** private global/CBOR headers, `QJsonDocument`, `QUtf8StringView`.
- **Integration role:** Internal contract enabling parser use without exposing internals in public API.
- **Risks:** Private header stability not guaranteed; external use would be brittle.
- **Study notes:** Keep in sync with implementation when auditing parse state transitions and error offset behavior.

## `sources/desktop/qtbase/src/corelib/serialization/qjsonvalue.cpp`
- **Purpose:** Implements `QJsonValue` type system, conversions, parsing/serialization, equality, hashing, datastream/debug, and `QJsonValueRef` mutation mechanics.
- **Important symbols/config:** `convertFromCborType`, `doubleValueHelper`, `fromVariant/toVariant`, `fromJson/toJson`, `toInt/toInteger/toDouble`, `QJsonValueRef::detach/assignToRef`.
- **Dependencies:** `QCborValue` storage, `QJsonObject/Array/Document`, parser/writer private helpers, numeric conversion helpers.
- **Integration role:** Central scalar/composite value abstraction used by arrays/objects/documents and CBOR bridge paths.
- **Risks:** Numeric equivalence rules (int vs double) are subtle; variant fallback-to-string may silently lose semantics; ref mutation depends on correct detach and object/array index interpretation.
- **Study notes:** Audit precision and type-roundtrip behavior (`toInteger` vs `toDouble`), plus Qt6/Qt7 differences in `QJsonValueRef` implementation.

## `sources/desktop/qtbase/src/corelib/serialization/qjsonvalue.h`
- **Purpose:** Public declarations for `QJsonValue`, `QJsonValueConstRef`, `QJsonValueRef`.
- **Important symbols/config:** `Type` enum incl. `Undefined`, `JsonFormat` version aliasing, API overloads, ref proxy classes, equality/hash declarations, Qt-version-conditional layouts.
- **Dependencies:** `QCborValue`, `QJsonParseError`, forward declarations for array/object/container internals.
- **Integration role:** Defines user-facing typed JSON value API and proxy-reference mechanics for mutable object/array elements.
- **Risks:** Proxy ref lifetimes are easy to misuse; compile-time branches (`QT_VERSION`, `QT_BOOTSTRAPPED`) alter ABI/layout.
- **Study notes:** Understand ref class differences pre/post Qt7 before changing iterator/ref code.

## `sources/desktop/qtbase/src/corelib/serialization/qjsonwriter.cpp`
- **Purpose:** Implements JSON text emission from CBOR-backed values/containers.
- **Important symbols/config:** `escapedString`, `valueContentToJson`, `arrayContentToJson`, `objectContentToJson`, `Writer::{objectToJson,arrayToJson,valueToJson}`.
- **Dependencies:** `QJsonPrivate::Value` container access, UTF-8 conversion helpers, floating-point checks (`qt_is_finite`), locale-independent shortest formatting.
- **Integration role:** Serialization backend used by `QJsonValue::toJson`, debug output helpers, and document/object/array emit paths.
- **Risks:** Output correctness depends on escaping and UTF-8 handling; non-finite doubles become `null` (intentional but lossy); recursion cost on deep trees.
- **Study notes:** Test escaping matrix (control chars, surrogate edge cases) and compact vs indented output determinism.

## `sources/desktop/qtbase/src/corelib/serialization/qjsonwriter_p.h`
- **Purpose:** Private declaration for JSON writer utility class.
- **Important symbols/config:** Static entry points `objectToJson/arrayToJson/valueToJson`.
- **Dependencies:** private global header, `qjsonvalue.h`.
- **Integration role:** Internal serialization interface used across JSON classes without exposing writer internals publicly.
- **Risks:** Private API stability only; misuse outside module risks breakage.
- **Study notes:** Minimal surface; main analysis value is mapping callers to these three entry points.

