# Research: sources/desktop/qtbase/tests/auto/network/access/hpack/CMakeLists.txt

Source group: `group-016323-bb39199b7615`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/network/access/hpack/CMakeLists.txt`

**Purpose**
- Declares the `tst_hpack` Qt autotest target for HPACK-related network/access tests.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then initializes a standalone CMake project and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
- Test target:
  - `qt_internal_add_test(tst_hpack ...)`
  - Source: `tst_hpack.cpp`
  - Linked libs: `Qt::CorePrivate`, `Qt::Network`, `Qt::NetworkPrivate`

**Dependencies**
- Qt internal test infrastructure (`qt_internal_add_test`, `Qt6BuildInternals`)
- Private Qt modules (`CorePrivate`, `NetworkPrivate`), not just public APIs.

**Integration role**
- Hooks this HPACK test into QtBase’s automated test suite and allows both in-tree and standalone-style test builds.

**Risks**
- Private-module linkage can break with internal refactors.
- Standalone path depends on Qt build internals availability and expected CMake variables.

**Study notes**
- If build issues occur, inspect `QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`, and availability of `Qt6BuildInternals` first.

---

## `sources/desktop/qtbase/tests/auto/network/access/hpack/tst_hpack.cpp`

**Purpose**
- End-to-end and component-level validation of Qt’s HPACK implementation (bitstream encoding/decoding, lookup tables, dynamic table behavior, request/response header compression state).

**Important symbols/configuration**
- `class tst_Hpack : public QObject` with QTest slots covering:
  - `BitOStream`/`BitIStream` construction, read/write, compression, and error handling.
  - `FieldLookupTable` static/dynamic behavior, indexing, eviction, clearing.
  - HPACK encoder/decoder request/response flows with and without Huffman.
  - Dynamic table size update signaling (`encodeSizeUpdate` + decoder capacity assertions).
- Data-driven toggles:
  - `hpackEncodeRequest_data`, `hpackDecodeRequest_data`, response equivalents via `QTest::addColumn<bool>("compression")`.
- Uses RFC/HPACK appendix example byte sequences for strict request encode checks.

**Dependencies**
- Qt test/runtime: `QTest`, `QRandomGenerator`, `QByteArray`.
- Private network internals: `QtNetwork/private/bitstreams_p.h`, `QtNetwork/private/hpack_p.h`.
- STL: `vector`, `string`.

**Integration role**
- Regression and conformance guardrail for HPACK internals likely used by Qt HTTP/2 paths.
- Verifies stateful behavior across sequential header blocks (same encoder/decoder instance, dynamic table evolution).

**Risks**
- Randomized stress test (`nValues = 100000`) may increase runtime and can be harder to diagnose on failure.
- Coverage gaps are explicitly acknowledged (`TODO`), especially for more malformed/edge HPACK cases.
- Response encode path checks table sizes but not full byte-for-byte expected dumps yet.
- Private-header dependence makes tests sensitive to internal API shifts.

**Study notes**
- Key HPACK mechanics reinforced here:
  - Integer/string representation (HPACK §5.1/§5.2).
  - Dynamic table entry sizing rule (`name + value + 32`).
  - 1-based HPACK indexing and static+dynamic lookup interplay.
  - Decoder max capacity vs current dynamic capacity distinction in size update test.
- Good starting points for deeper study:
  - `lookupTableDynamic()` for eviction semantics.
  - `hpackEncodeRequest()` for RFC appendix C.3-compatible vectors.
  - `hpackDecodeResponse()` for stateful decode across multiple frames.

