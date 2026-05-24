# Research: sources/desktop/qtbase/src/3rdparty/tinycbor/tests/parser/tst_parser.cpp

Source group: `group-014047-f2a9dab8cead`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/tinycbor/tests/parser/data.cpp`

**Purpose**
- Central test-vector catalog for TinyCBOR parser tests.
- Defines reusable `QTest` data tables covering valid decoding, pretty-print expectations, chunked/indefinite strings, map/array forms, and extensive invalid/error cases.

**Important symbols / configuration**
- `raw(const char (&)[N])`: builds `QByteArray` from binary literals without copy.
- `Q_DECLARE_METATYPE(CborError)` / `Q_DECLARE_METATYPE(CborType)`: enables these types in Qt test columns.
- Data-builder functions:
  - Value categories: `addIntegers`, `addFloatingPoint`, `addFixedData`, `addStringsData`, `addTagsData`.
  - Container/mixed cases: `addEmptyContainersData`, `addMapMixedData`, `addChunkedStringData`.
  - Validation/error suites: `addValidationColumns`, `addValidationData(size_t minInvalid = ~size_t(0))`.
- `addValidationData` includes architecture-sensitive wraparound logic via `minInvalid` and `wraparoundError(...)` to distinguish `CborErrorUnexpectedEOF` vs `CborErrorDataTooLarge`.

**Dependencies**
- Qt Test (`QTest::addColumn`, `QTest::newRow`), Qt containers (`QByteArray`, `QString`, `QStringList`).
- TinyCBOR API enums/types from `cbor.h`.
- `<limits>` for boundary constants.

**Integration role**
- Not a standalone test executable; it is included directly by `tst_parser.cpp` (`#include "data.cpp"`).
- Supplies all row fixtures consumed by `*_data()` slots in the parser test class.

**Risks / caveats**
- Very large literal matrix: easy to introduce drift between expected pretty output and parser behavior when formatting rules change.
- Many edge rows are intentional non-canonical or malformed encodings; readers can misinterpret them as production examples.
- Architecture-dependent expectations (32-bit vs 64-bit size behavior) rely on caller-provided thresholds.

**Study notes**
- Row names encode semantics (`overlong`, `too-short`, `wraparound`, `_` for indefinite-length forms).
- Expected strings mirror TinyCBOR pretty-printer conventions (e.g., `_0/_1` overlong markers, `[_ ...]`, `{_ ...}`, `(_ ...)`).
- Good map of CBOR spec surface area: major types, tags, chunk boundaries, UTF-8 correctness, canonicalization constraints.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/tinycbor/tests/parser/tst_parser.cpp`

**Purpose**
- Main QtTest harness validating TinyCBOR parser behavior end-to-end:
  - Parsing primitives/containers/tags.
  - Reader API and incremental reparse.
  - Chunked string iteration/copy APIs.
  - Validation modes (basic, canonical, strict, exclusions).
  - Error reporting and recursion-limit behavior.

**Important symbols / configuration**
- Platform/config macros:
  - `_XOPEN_SOURCE`, `_DARWIN_C_SOURCE` for mmap APIs.
  - `CBOR_PARSER_MAX_RECURSIONS` default `1024` if not provided.
  - `QCOMPARE_EQ` fallback for older Qt.
- `ParserWrapper`:
  - Owns backing buffer and parser state.
  - Optional guard-page allocation (`mmap`/`VirtualAlloc`) to catch out-of-bounds reads.
  - Controlled by env var `PARSER_NO_MMAP`.
- Helpers:
  - `parseOne(...)` uses `cbor_value_to_pretty_stream` with flags:
    `CborPrettyShowStringFragments | CborPrettyIndicateIndeterminateLength | CborPrettyIndicateOverlongNumbers`.
  - `parseOneChunk(...)` validates chunk iteration APIs for byte/text strings.
  - `compareOne_real(...)` common assertion path for decode + validation + full-consumption checks.
- Reader abstraction:
  - `Input` + `byteArrayOps` test `cbor_parser_init_reader` and `cbor_value_reparse`.

**Dependencies**
- Qt Test framework (`QObject`, slots, `QFETCH`, `QVERIFY`, `QCOMPARE`).
- TinyCBOR parser/validator API from `cbor.h`.
- OS virtual-memory primitives (`mmap`/`mprotect`/`munmap` or `VirtualAlloc`/`VirtualProtect`/`VirtualFree`).

**Integration role**
- Includes `data.cpp` fixture builders and binds them to test slots.
- Acts as the executable test entrypoint via `QTEST_MAIN(tst_Parser)`.

**Risks / caveats**
- `compareOne_real` appears to contain tautological checks:
  - `QCOMPARE(len, size_t(len));` for array/map length in `n >= 0` path likely intended to compare against `n`.
  - This can mask wrong container-length expectations in those checks.
- Global `compareFailed` controls early-return flow across helper calls; functional but brittle pattern for future parallelization/refactoring.
- Guard-page logic is platform-dependent and env-switchable; behavior differs when `PARSER_NO_MMAP` is set.

**Study notes**
- Test organization is API-centric: each `*_data()` defines matrix, `*()` performs behavior/assertion checks.
- `strictValidation_data()` is effectively a compact policy table for all validation flags; useful reference for expected `CborError` mapping.
- `recursionLimit()` distinguishes pretty-print validity from traversal limits (`cbor_value_advance` / map-find can return `CborErrorNestingTooDeep`).

