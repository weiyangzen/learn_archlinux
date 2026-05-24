# Research: sources/desktop/qtbase/src/corelib/serialization/qcborstreamreader.cpp

Source group: `group-014236-f909cefb7aa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/serialization/.gitignore`
- **Purpose**: Ignores generated parser artifacts under `out/` in this serialization subdir.
- **Important symbols/config**: Single rule `out/`.
- **Dependencies**: Coupled to `make-xml-parser.sh` output path.
- **Integration role**: Keeps generated intermediate files out of VCS diffs.
- **Risks**: Low; accidental local artifacts outside `out/` still tracked.
- **Study notes**: Check parser generation flow before changing ignore patterns.

## `sources/desktop/qtbase/src/corelib/serialization/make-xml-parser.sh`
- **Purpose**: Regenerates XML parser headers from grammar `qxmlstream.g` using `qlalr`.
- **Important symbols/config**:
  - Requires `qlalr` in `PATH`.
  - Uses flags `--qt --no-debug --no-lines`.
  - Writes to `out/`, then copies generated `*.h` to script directory.
  - Ends with `git diff .` to show changes.
- **Dependencies**: Shell tools (`mkdir`, `cp`, `git`), `qlalr`, grammar file.
- **Integration role**: Build-time maintenance tool for generated parser headers consumed by Qt serialization/XML code.
- **Risks**:
  - Toolchain/version drift in `qlalr` can alter generated output.
  - Blind `cp` into source dir can overwrite checked-in headers.
- **Study notes**: Reproducibility depends on exact `qlalr` version; record version when auditing changes.

## `sources/desktop/qtbase/src/corelib/serialization/qcborarray.cpp`
- **Purpose**: Implements `QCborArray` behavior (CBOR array container), iterators, hashing, debug output, and datastream serialization.
- **Important symbols/config**:
  - Copy-on-write via `QExplicitlySharedDataPointer<QCborContainerPrivate> d`.
  - Mutation paths call `detach()` / `QCborContainerPrivate::grow()`.
  - `operator>>(QDataStream&, QCborArray&)` decodes with `QCborValue::fromCbor` and sets `ReadCorruptData` on parse error.
- **Dependencies**: `qcborarray.h`, `qcborvalue_p.h`, `QDataStream`, internal container/private CBOR logic.
- **Integration role**: Core CBOR array representation used by `QCborValue`, map/array conversions, and stream transport.
- **Risks**:
  - Untrusted CBOR parsing path in datastream operator.
  - Iterator invalidation on non-const ops can cause misuse bugs.
  - `at()`/`operator[] const` returns undefined-value sentinel, which can hide bounds mistakes.
- **Study notes**: Focus on detach/grow semantics and parse-error propagation paths in stream operators.

## `sources/desktop/qtbase/src/corelib/serialization/qcborarray.h`
- **Purpose**: Public API for `QCborArray`, including iterator classes and conversion helpers.
- **Important symbols/config**:
  - `Iterator`/`ConstIterator` are random-access wrappers over `QCborValueRef`/`QCborValueConstRef`.
  - `operator[](qsizetype)` (non-const) auto-grows and fills with undefined values.
  - Strong ordering support via `Q_DECLARE_STRONGLY_ORDERED`.
  - Conversions: variant/json/string-list factory and export methods.
- **Dependencies**: `qcborvalue.h`, Qt ordering/macros, `QCborContainerPrivate`, `QJsonArray`, `QDataStream`.
- **Integration role**: Main consumer-facing CBOR array API, bridged to `QCborValue` and Qt container ecosystem.
- **Risks**:
  - Auto-growth on index access may produce accidental sparse/large arrays.
  - Assertions guard some preconditions only in debug builds.
- **Study notes**: Compare API behavior with `QJsonArray`/`QVariantList` to spot semantic mismatches during conversions.

## `sources/desktop/qtbase/src/corelib/serialization/qcborcommon.cpp`
- **Purpose**: Implements common CBOR utilities: metatype hookup, datastream ops for `QCborSimpleType`, and `QCborError::toString()`.
- **Important symbols/config**:
  - Includes TinyCBOR error-string table (`cborerrorstrings.c`).
  - `QCborError::toString()` maps Qt error enum to user-facing text; fallback to TinyCBOR `cbor_error_string`.
  - Static assertions enforce enum value alignment with TinyCBOR constants.
- **Dependencies**: `qcborcommon_p.h` (TinyCBOR integration), `QDataStream`.
- **Integration role**: Shared error/reporting layer for `QCborStreamReader`, `QCborValue`, and related APIs.
- **Risks**:
  - Enum mapping must stay synced with TinyCBOR; drift would misreport errors.
- **Study notes**: Any TinyCBOR upgrade requires revalidating static_assert mappings and fallback behavior.

## `sources/desktop/qtbase/src/corelib/serialization/qcborcommon.h`
- **Purpose**: Public common CBOR type declarations (`QCborSimpleType`, `QCborTag`, `QCborKnownTags`, `QCborError`).
- **Important symbols/config**:
  - Typed tag wrappers and known-tag enum values.
  - `QCborError::Code` numeric ranges grouped by category.
  - Hash helpers for tag/simple type; datastream operator declarations.
  - X11 macro conflict guard for `True`/`False`.
- **Dependencies**: Qt meta/object/type system (`Q_GADGET`, `Q_ENUM`, metatype externs).
- **Integration role**: Shared public contract across stream reader/writer and value/container layers.
- **Risks**:
  - Public enum values are ABI/API-sensitive; changes are high impact.
- **Study notes**: Tag constants affect JSON conversion semantics and extended-type interpretation elsewhere.

## `sources/desktop/qtbase/src/corelib/serialization/qcborcommon_p.h`
- **Purpose**: Private bridge header configuring TinyCBOR integration inside Qt.
- **Important symbols/config**:
  - Not public API warning block.
  - Redirects `assert` to `Q_ASSERT`.
  - Disables selected TinyCBOR APIs (`CBOR_NO_HALF_FLOAT_TYPE`, `CBOR_NO_VALIDATION_API`, `CBOR_NO_PRETTY_API`).
  - Includes `<cbor.h>` with warning suppression.
- **Dependencies**: `qcborcommon.h`, `qglobal_p.h`, TinyCBOR headers.
- **Integration role**: Central internal compile-time policy for CBOR backend footprint/features.
- **Risks**:
  - Macro configuration mismatch can silently change parser/feature behavior.
- **Study notes**: This file is key for understanding what TinyCBOR surface Qt intentionally excludes.

## `sources/desktop/qtbase/src/corelib/serialization/qcbordiagnostic.cpp`
- **Purpose**: Implements `QCborValue::toDiagnosticNotation()` formatting (human-readable CBOR diagnostic text).
- **Important symbols/config**:
  - `DiagnosticNotation` helper class with recursion/indent control.
  - Supports extended byte-array formatting tags (base16/base64/base64url).
  - Escaping logic for strings and Unicode surrogates.
  - `makeFpString()` handles `inf`, `nan`, integral floats, and shortest representation.
- **Dependencies**: `QCborValue`, `QCborArray`, `QCborMap`, UTF/number helpers.
- **Integration role**: Debugging/inspection output for CBOR values and streams.
- **Risks**:
  - Deeply nested or huge inputs can create large output/memory pressure.
  - Correctness-sensitive escaping/encoding logic.
- **Study notes**: Verify behavior differences between default and `ExtendedFormat|LineWrapped` options.

## `sources/desktop/qtbase/src/corelib/serialization/qcbormap.cpp`
- **Purpose**: Implements `QCborMap` operations, key lookup/insert/erase, iterators, hashing, debug and datastream operators.
- **Important symbols/config**:
  - Internal storage is sequential key/value entries (`size() = elements.size()/2`).
  - Lookups and `find*` overloads support integer, `QLatin1StringView`, `QString`, `QCborValue`.
  - Non-const access paths use `QCborContainerPrivate::findOrAddMapKey`.
  - Datastream input decodes through `QCborValue::fromCbor(...).toMap()`.
- **Dependencies**: `qcbormap.h`, `qcborvalue_p.h`, private container helpers.
- **Integration role**: Core CBOR map container used by `QCborValue` and conversion/streaming APIs.
- **Risks**:
  - Linear search complexity (`O(n)`) for key operations.
  - Duplicate keys from decoded wire data are possible and behavior is documented as undefined selection.
  - Parser entry points through datastream are security-sensitive for untrusted input.
- **Study notes**: Pay attention to insertion-order semantics vs canonical CBOR expectations (sorted keys).

## `sources/desktop/qtbase/src/corelib/serialization/qcbormap.h`
- **Purpose**: Public API for `QCborMap`, iterators, key/value range adapters, and conversion helpers.
- **Important symbols/config**:
  - `Iterator` points to value slot; key accessed via `item.i - 1`; stepping by `2`.
  - Overloaded key APIs for multiple key types and ASCII convenience templates.
  - `keyValueBegin/End` and `asKeyValueRange()` for structured iteration.
  - Strong ordering support and interoperability with `QCborValue`/`QCborValueConstRef`.
- **Dependencies**: `qcborvalue.h`, `qpair.h`, `QKeyValueIterator`, `QCborContainerPrivate`.
- **Integration role**: Main external map abstraction bridging CBOR maps with Qt idioms.
- **Risks**:
  - Iterator arithmetic is tightly coupled to alternating key/value internal layout.
  - Non-const `operator[]` inserts missing keys (side effects on read-like code).
- **Study notes**: Understand iterator index model before modifying erase/extract or traversal behavior.

## `sources/desktop/qtbase/src/corelib/serialization/qcborstream.h`
- **Purpose**: Thin umbrella header exposing stream reader/writer APIs based on feature flags.
- **Important symbols/config**:
  - Conditional includes via `QT_CONFIG(cborstreamreader)` / `QT_CONFIG(cborstreamwriter)`.
- **Dependencies**: Build configuration system and corresponding stream headers.
- **Integration role**: Stable include entry point for CBOR streaming APIs.
- **Risks**: Feature-flag mismatch can hide APIs at compile time.
- **Study notes**: Useful for consumers that want a single include with config-gated availability.

## `sources/desktop/qtbase/src/corelib/serialization/qcborstreamreader.cpp`
- **Purpose**: Full implementation of pull-style CBOR decoder (`QCborStreamReader`) over `QByteArray` or `QIODevice`.
- **Important symbols/config**:
  - Embeds TinyCBOR parser C sources with custom reader callbacks.
  - `QCborStreamReaderPrivate` manages buffer, incremental preread, device syncing, container stack, and error state.
  - `next()` recursively skips/advances elements (including nested containers and chunked strings).
  - String decoding pipeline:
    - chunk iteration (`ensureStringIteration`)
    - safe transfer checks
    - byte/UTF-8/UTF-16 conversion paths
    - UTF-8 validation for text.
  - Handles recoverable `EndOfFile` vs fatal corruption.
- **Dependencies**: TinyCBOR internals (`cborparser.c`, internal helper calls), `QIODevice`, UTF conversion internals, numeric helpers.
- **Integration role**: Low-level streaming decoder underpinning higher-level `QCborValue` parsing workflows.
- **Risks**:
  - High-risk parser surface (malformed input, deep nesting, huge claimed lengths).
  - Uses internal TinyCBOR APIs (`_cbor_value_*`), increasing upgrade fragility.
  - Memory/IO pressure from large strings and recursive traversal.
- **Study notes**: Key audit points are length/overflow checks, buffer/device synchronization, and UTF validation/error propagation.

## `sources/desktop/qtbase/src/corelib/serialization/qcborstreamreader.h`
- **Purpose**: Public interface for streaming CBOR decode with typed inspection and incremental reads.
- **Important symbols/config**:
  - `Type` enum mirrors CBOR major/special types.
  - `StringResult` + `StringResultCode` for chunk-based string/byte-array reads.
  - Supports incremental feeds (`addData`, `reparse`) and container traversal (`enterContainer`/`leaveContainer`).
  - Accessor preconditions guarded by `Q_ASSERT`.
  - Floating-point reconstruction via bit-cast/memcpy template.
- **Dependencies**: `qcborcommon.h`, `QByteArray`, `QString`, `QIODevice` (forward), private impl pointer.
- **Integration role**: User-facing streaming parser API for efficient, pull-based CBOR handling.
- **Risks**:
  - Misuse of stateful API (missing leaveContainer, wrong accessor by type) can break decode flow.
  - `Q_ASSERT` checks vanish in release builds; caller discipline required.
- **Study notes**: For robust callers, pair every type check with matching accessor and always gate on `lastError()`/`hasNext()`.

