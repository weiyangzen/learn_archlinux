# Research: sources/desktop/qtbase/src/network/access/http2/http2protocol.cpp

Source group: `group-014451-a74297d5cc0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/network/access/http2/bitstreams.cpp`
- **Purpose:** Implements HPACK bit-level read/write primitives (`BitOStream`, `BitIStream`) for integers and string literals (raw or Huffman-compressed).
- **Important symbols/config:** `writeBits`, `write(quint32)` (HPACK integer format), `write(QByteArrayView,bool)` (Huffman flag + length), `read(quint32*)`, `read(QByteArray*)`, `BitIStream::Error`.
- **Dependencies:** `bitstreams_p.h`, `huffman_p.h`, `QByteArray/QByteArrayView`, Qt assertions/logging.
- **Integration role:** Core codec substrate used by HPACK encoder/decoder (`hpack.cpp`) and Huffman routines.
- **Risks:** 
  - `begin()/end()` return `&buffer[0]`; invalid if buffer is empty.
  - Many invariants rely on `Q_ASSERT` (debug-only).
  - Integer decode treats oversized varints as `InvalidInteger`; malformed inputs may drive error-heavy paths.
- **Study notes:** Track offset semantics carefully: reads are transactional (offset advances only on success for key APIs), and integer decoding assumes end-on-octet behavior from HPACK §5.1.

## `sources/desktop/qtbase/src/network/access/http2/bitstreams_p.h`
- **Purpose:** Private declarations for HPACK bitstream I/O classes and `peekBits` template.
- **Important symbols/config:** `BitOStream` external-buffer model, `BitIStream::Error`, `peekBits<T>` (unsigned-only static_assert), `streamOffset`, skip/rewind APIs.
- **Dependencies:** Qt private core headers, `<vector>`, `<algorithm>`, `<type_traits>`.
- **Integration role:** Shared interface between HPACK logic and Huffman coder/decoder.
- **Risks:** `peekBits` bit packing is subtle (MSB-aligned output); misuse can cause pattern-matching bugs.
- **Study notes:** Re-derive `peekBits` shifts on paper for non-byte-aligned offsets to avoid misreading call sites.

## `sources/desktop/qtbase/src/network/access/http2/hpack.cpp`
- **Purpose:** Implements HPACK header block encoding/decoding, dynamic table updates, and pseudo-header validation for requests/responses.
- **Important symbols/config:** `Encoder`, `Decoder`, `BitPattern` constants (`Indexed`, `Literal*`, `SizeUpdate`), `encodeRequestPseudoHeaders`, `decodeHeaderFields`, `makePromiseKeyUrl`.
- **Dependencies:** `bitstreams_p.h`, `hpack_p.h`, `FieldLookupTable`, Qt URL and debug utilities.
- **Integration role:** Main HPACK engine used by HTTP/2 framing/protocol layers to serialize and parse header blocks.
- **Risks:**
  - Strict pseudo-header rules; malformed ordering/presence fails encoding/decoding paths.
  - Dynamic table synchronization errors can surface as compression failures.
  - Error handling is partially delegated (“HTTP2 layer will end with COMPRESSION_ERROR”).
- **Study notes:** Compare each branch to RFC7541 sections 5/6 and HTTP/2 pseudo-header rules (RFC9113); this file encodes most compliance behavior.

## `sources/desktop/qtbase/src/network/access/http2/hpack_p.h`
- **Purpose:** Private API for HPACK encoder/decoder and header container types.
- **Important symbols/config:** `HttpHeader` (`std::vector<HeaderField>`), `header_size`, `Encoder`/`Decoder` public surfaces, `makePromiseKeyUrl`.
- **Dependencies:** `hpacktable_p.h`, `QUrl`, `<optional>`.
- **Integration role:** Contract consumed by HTTP/2 protocol/framing code and tests.
- **Risks:** Private header can change across Qt versions; external reuse is fragile.
- **Study notes:** Treat this as the boundary map before diving into `hpack.cpp` internals.

## `sources/desktop/qtbase/src/network/access/http2/hpacktable.cpp`
- **Purpose:** Implements HPACK static/dynamic header table storage, lookup, eviction, and sizing rules.
- **Important symbols/config:** `entry_size` (+32 overhead), `FieldLookupTable`, chunked dynamic storage (`ChunkSize=16`), `searchIndex` (`std::set<SearchEntry>`), `updateDynamicTableSize`, static table contents.
- **Dependencies:** `hpacktable_p.h`, Qt overflow helpers/logging, STL containers/algorithms.
- **Integration role:** Shared state model for both encoder and decoder compression contexts.
- **Risks:**
  - Correctness depends on complex index math (`begin/end`, chunk index, key ordering).
  - Dynamic lookup requires `useIndex`; wrong mode logs critical and returns miss.
  - Static table binary-search has special-case `"accept"` handling; easy regression point.
- **Study notes:** Validate FIFO eviction and `keyToIndex` mapping with focused tests; these are central to HPACK context consistency.

## `sources/desktop/qtbase/src/network/access/http2/hpacktable_p.h`
- **Purpose:** Private definitions for header field/table data structures and lookup-table API.
- **Important symbols/config:** `HeaderField`, `HeaderSize`, `FieldLookupTable` members (`maxTableSize`, `tableCapacity`, `searchIndex`, chunk deque), `CompareMode`.
- **Dependencies:** `QByteArray`, STL memory/containers/set.
- **Integration role:** Structural backbone of HPACK compression state.
- **Risks:** Multiple responsibilities in one class (random access + FIFO + indexed lookup) increase maintenance complexity.
- **Study notes:** The long design comment is essential; it explains invariants not obvious from methods alone.

## `sources/desktop/qtbase/src/network/access/http2/http2frames.cpp`
- **Purpose:** Implements HTTP/2 frame parsing/validation (`Frame`, `FrameReader`) and serialization/splitting (`FrameWriter`).
- **Important symbols/config:** `validateHeader`, `validatePayload`, `hpackBlockSize/Begin`, `read`, `discardPayload`, `writeHEADERS` (CONTINUATION split), `writeDATA`.
- **Dependencies:** `http2frames_p.h`, `QIODevice/QAbstractSocket`, endian helpers, constants from `http2protocol_p.h`.
- **Integration role:** Wire-format layer between raw socket I/O and higher protocol/HPACK handling.
- **Risks:**
  - Heavy dependence on prior validation; many methods assume `validate*()==goodFrame`.
  - Partial-read/write handling is strict; mismatch returns failure quickly.
  - Frame-size and padding/priority interactions are subtle and security-sensitive.
- **Study notes:** Map each switch case to RFC 9113/7540 clauses already referenced in comments.

## `sources/desktop/qtbase/src/network/access/http2/http2frames_p.h`
- **Purpose:** Private frame model and reader/writer class declarations.
- **Important symbols/config:** `Frame` accessors, `FrameReader::read`, `FrameWriter` append/build/write APIs, size typedefs.
- **Dependencies:** `http2protocol_p.h`, `hpack_p.h`, endian helpers, STL vector.
- **Integration role:** Declares framing interface used by protocol handler.
- **Risks:** Template `append(ValueType)` assumes integral values encoded big-endian; misuse with unexpected types could be problematic.
- **Study notes:** Use this header as index to locate concrete framing behavior in `http2frames.cpp`.

## `sources/desktop/qtbase/src/network/access/http2/http2protocol.cpp`
- **Purpose:** Protocol-level utilities: client preface bytes, SETTINGS frame conversion, HTTP/1.1 upgrade headers, error mapping, HPACK block assembly.
- **Important symbols/config:** `Http2clientPreface`, `configurationToSettingsFrame`, `settingsFrameToBase64`, `appendProtocolUpgradeHeaders`, `qt_error*`, `assemble_hpack_block`.
- **Dependencies:** `http2protocol_p.h`, `http2frames_p.h`, Qt network request/reply internals, `QHttp2Configuration`.
- **Integration role:** Glue code between configuration/API layer and low-level frame/HPACK mechanics.
- **Risks:**
  - Upgrade-header construction must remain RFC-compliant (`Connection`, `Upgrade`, `HTTP2-Settings`).
  - Error-code translation affects user-visible `QNetworkReply` behavior.
  - `assemble_hpack_block` must preserve frame order and overflow safety.
- **Study notes:** Good entry point for understanding how Qt surfaces protocol errors to application code.

## `sources/desktop/qtbase/src/network/access/http2/http2protocol_p.h`
- **Purpose:** Private constants/enums/types for HTTP/2 protocol semantics.
- **Important symbols/config:** `Settings`, `FrameType`, `FrameFlag`, payload/window constants, `Http2Error`, `lastValidStreamID`, exported utility declarations.
- **Dependencies:** Qt network/core headers, logging/metatype support, STL vector.
- **Integration role:** Central shared vocabulary used by frames, streams, and protocol logic.
- **Risks:** Constant correctness is critical (frame size/window bounds/stream ID masks); subtle mismatch breaks interoperability.
- **Study notes:** Keep this header nearby when reading any HTTP/2 module; it defines most magic numbers.

## `sources/desktop/qtbase/src/network/access/http2/http2streams.cpp`
- **Purpose:** Implements lightweight `Stream` object behavior for per-stream request/reply state and flow-control windows.
- **Important symbols/config:** constructors for client streams and server push reserved streams, `weight()` mapping from request priority, `data()` upload device access.
- **Dependencies:** `http2streams_p.h`, Qt private HTTP protocol/reply classes.
- **Integration role:** Per-stream state container used by the protocol handler scheduler/flow control.
- **Risks:** Priority-to-weight mapping is coarse (`0/127/255`), not full dependency tree semantics.
- **Study notes:** File is intentionally small; most behavior likely lives in `QHttp2ProtocolHandler`.

## `sources/desktop/qtbase/src/network/access/http2/http2streams_p.h`
- **Purpose:** Private declarations for stream state (`Stream`) and server push aggregation (`PushPromise`).
- **Important symbols/config:** `StreamState` enum, send/recv window fields (`qint32`), `key` for PUSH_PROMISE correlation, `PushPromise` header/data collections.
- **Dependencies:** frame/HPACK headers, Qt private HTTP connection/request headers, `QString`, STL vector.
- **Integration role:** Data model for stream lifecycle and push-promise tracking.
- **Risks:** Signed window counters can go negative by design; callers must enforce flow-control invariants.
- **Study notes:** This is a state schema; inspect protocol handler code for transition rules.

## `sources/desktop/qtbase/src/network/access/http2/huffman.cpp`
- **Purpose:** Implements HPACK static Huffman encoding/decoding using precomputed code table and multi-level prefix tables.
- **Important symbols/config:** `staticHuffmanCodeTable` (includes EOS=256), `huffman_encoded_bit_length`, `huffman_encode_string`, `HuffmanDecoder` constructor/table builder, `decodeStream`, `padding_is_valid`.
- **Dependencies:** `bitstreams_p.h`, `huffman_p.h`, Qt byte array, STL algorithms/limits.
- **Integration role:** Compression backend used by HPACK string literal encoding/decoding.
- **Risks:**
  - Decoder correctness relies on complex table-construction and hole-filling logic.
  - EOS/padding validation is security-critical (reject malformed compressed headers).
  - Static singleton decoder (`static HuffmanDecoder`) must remain thread-safe under C++ static init guarantees.
- **Study notes:** The implementation comment explains why trie/tree decoding is avoided; study table indexing math before modifying.

## `sources/desktop/qtbase/src/network/access/http2/huffman_p.h`
- **Purpose:** Private Huffman codec type declarations.
- **Important symbols/config:** `CodeEntry`, `PrefixTable`, `PrefixTableEntry`, `HuffmanDecoder` API/constants (`rootPrefix=9`, `childPrefix=6`), encode/decode function declarations.
- **Dependencies:** forward decls plus STL vectors (used in class members).
- **Integration role:** Interface boundary for HPACK Huffman support consumed by bitstream/HPACK modules.
- **Risks:** Prefix-table structure is compact but nontrivial; small changes can break decode determinism.
- **Study notes:** Read together with `huffman.cpp` comments; header names the abstractions used by the decoder’s table machine.

