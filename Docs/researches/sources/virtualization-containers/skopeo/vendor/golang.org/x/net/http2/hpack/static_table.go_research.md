# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/hpack/static_table.go

Source group: `group-037614-8d65e1c59ed5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/hpack/encode.go`

**Purpose**
Implements HPACK header block encoding for HTTP/2, including dynamic table management, indexed/literal field selection, varint encoding, and optional Huffman string encoding.

**Important symbols/configuration**
- `Encoder`: stateful encoder with `dynTab`, table-size update state, output writer/buffer.
- `NewEncoder(w)`: initializes dynamic table to RFC default `4096`.
- `WriteField(f HeaderField)`: main encode path; may emit pending dynamic table size updates before field bytes.
- `SetMaxDynamicTableSize`, `SetMaxDynamicTableSizeLimit`: enforce peer/local constraints and schedule table-size update frames.
- `searchTable`: static table first, then dynamic table; returns exact name+value vs name-only match.
- `shouldIndex`: only indexes non-sensitive fields that fit current dynamic table max size.
- Encoding helpers: `appendIndexed`, `appendNewName`, `appendIndexedName`, `appendTableSize`, `appendVarInt`, `appendHpackString`, `encodeTypeByte`.

**Dependencies**
- Uses `HeaderField`, `dynamicTable`, and `staticTable` from sibling files.
- Uses Huffman APIs (`HuffmanEncodeLength`, `AppendHuffmanString`) from `huffman.go`.
- Writes encoded bytes via `io.Writer`.

**Integration role**
This is the outbound compression engine used by HTTP/2 clients/servers to generate HPACK-compressed header blocks compatible with the decoder in `hpack.go`.

**Risks**
- Stateful sequencing: incorrect use of `SetMaxDynamicTableSize*`/`WriteField` ordering can desync peers.
- `io.Writer` short-write handling is explicit, but caller must propagate errors.
- Indexing policy trades compression vs memory/privacy; sensitive fields rely on caller setting `HeaderField.Sensitive`.

**Study notes**
- Pay attention to HPACK representation bit prefixes (indexed/literal/table-size-update).
- `minSize` logic supports RFC-required two-step size update behavior when shrinking then growing.
- Huffman is chosen only if strictly shorter than raw bytes.

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/hpack/hpack.go`

**Purpose**
Core HPACK types and decoder implementation for incremental parsing of header blocks, including dynamic table updates, indexed/literal field decoding, varint/string parsing, and safety limits.

**Important symbols/configuration**
- Errors/types: `DecodingError`, `InvalidIndexError`, `ErrStringLength`, internal `errNeedMore`.
- `HeaderField`: name/value + `Sensitive`; helpers `IsPseudo`, `Size`.
- `Decoder`: holds dynamic table, emit callback, max string length, buffering for truncated input.
- `NewDecoder(maxDynamicTableSize, emitFunc)`: initializes decoder context and allowed table size.
- Flow methods: `Write`, `Close`, `DecodeFull`.
- Controls: `SetMaxStringLength`, `SetEmitFunc`, `SetEmitEnabled`, `SetMaxDynamicTableSize`, `SetAllowedMaxDynamicTableSize`.
- Parse internals: `parseHeaderFieldRepr`, `parseFieldIndexed`, `parseFieldLiteral`, `parseDynamicTableSizeUpdate`, `readVarInt`, `readString`, `decodeString`.
- `dynamicTable` methods: `setMaxSize`, `add`, `evict`.

**Dependencies**
- Relies on `headerFieldTable`/`staticTable` (`tables.go`/`static_table.go`) for index resolution.
- Uses Huffman decode path (`huffmanDecode`) and pooled buffers (`bufPool`) from `huffman.go`.
- Uses `bytes.Buffer` for incremental buffering and deferred string decode.

**Integration role**
Inbound decompression/state machine for HTTP/2 header blocks; maintains compression context across fragmented input and enforces protocol constraints.

**Risks**
- Decoder state is mutable and connection-scoped; misuse across streams/connections can corrupt context.
- Table size update rules are strict (must be at header block start under conditions); malformed peers trigger decoding errors.
- `emitEnabled=false` skips callback but still advances state; callers must understand this for header-limit enforcement logic.
- Overflow/DoS defenses exist (`ErrStringLength`, varint overflow guard), but limits must be configured by caller for stronger protection.

**Study notes**
- Dynamic table index mapping is reversed for dynamic entries (newest has lowest HPACK index).
- `readString` defers Huffman decoding until needed (`wantStr`) to reduce work when emission is disabled.
- `Close` is required to detect truncated block state.

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/hpack/huffman.go`

**Purpose**
Implements HPACK Huffman encode/decode primitives and decoding trie construction used by both encoder and decoder paths.

**Important symbols/configuration**
- `HuffmanDecode`, `HuffmanDecodeToString`: public decode entrypoints.
- `ErrInvalidHuffman`: malformed encoded data sentinel.
- `huffmanDecode(buf, maxLen, v)`: core bit-walking decoder with optional output length cap.
- Trie model: `node`, `newInternalNode`, lazy singleton root via `getRootHuffmanNode` + `sync.Once`.
- `buildRootHuffmanNode`: builds decode tree from `huffmanCodes`/`huffmanCodeLen`.
- `AppendHuffmanString`: encoder-side bit packing with EOS padding.
- `HuffmanEncodeLength`: pre-compute encoded byte length.
- `bufPool`: shared `sync.Pool` of `bytes.Buffer` for allocation reduction.

**Dependencies**
- Uses Huffman tables declared in `tables.go`.
- Called by `encode.go` (`AppendHuffmanString`, `HuffmanEncodeLength`) and `hpack.go` (`huffmanDecode`).

**Integration role**
Shared compression codec layer beneath HPACK field representation logic; critical for wire compatibility and compression ratio.

**Risks**
- Bit-level code is correctness-sensitive; subtle padding/EOS handling bugs would break interoperability.
- `maxLen` enforcement returns `ErrStringLength`; callers must treat as protocol/resource error appropriately.
- Global lazy trie build is thread-safe via `sync.Once`, but any table corruption would be systemic.

**Study notes**
- Decoder validates two RFC constraints: incomplete/overlong symbol padding and EOS-prefix trailing bits.
- Encoder assumes max Huffman code length <= 30 (documented in comment, tied to table constants).

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/hpack/static_table.go`

**Purpose**
Generated static HPACK header table (RFC-defined) containing canonical indices, name map, and name+value map for fast lookup.

**Important symbols/configuration**
- Global `staticTable *headerFieldTable` prepopulated with:
- `byName` map: header name -> index.
- `byNameValue` map: exact name/value -> index.
- `ents []HeaderField`: ordered static entries (1..61).

**Dependencies**
- Uses `headerFieldTable`, `pairNameValue`, `HeaderField` from package.
- Consumed by both encoder (`searchTable`) and decoder (`at`, max index calculations).

**Integration role**
Provides immutable shared dictionary that bootstraps compression efficiency and deterministic HPACK indexing.

**Risks**
- File is generated; manual edits would desync maps and entry order.
- Any mismatch against RFC static table would cause encode/decode interop failures.

**Study notes**
- Includes pseudo-headers and common HTTP headers; indices are wire-significant.
- Comment indicates `go generate gen.go` source of truth for regeneration.

---

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/http2/hpack/tables.go`

**Purpose**
Implements generic header table mechanics used by static and dynamic tables, plus package-wide Huffman code/length tables.

**Important symbols/configuration**
- `headerFieldTable`: entry storage, eviction counter, fast lookup maps.
- `init`, `len`, `addEntry`, `evictOldest`, `search`, `idToIndex`: core table lifecycle/index mapping.
- `evictCount`: enables stable unique IDs across evictions.
- `pairNameValue`: map key type for exact-match lookups.
- `huffmanCodes`, `huffmanCodeLen`: canonical HPACK Huffman data (256 symbols).

**Dependencies**
- Used by `dynamicTable` in `hpack.go`, encoder lookup in `encode.go`, static table construction in `static_table.go`, and Huffman builder in `huffman.go`.

**Integration role**
Central data-structure layer: makes HPACK index semantics and eviction behavior efficient while supporting RFC index ordering differences for dynamic tables.

**Risks**
- Eviction/index math is subtle; bugs produce wrong indices or stale map entries.
- `search` intentionally skips name+value match for sensitive fields; callers must set sensitivity correctly.
- Panics on impossible states (`evictOldest` misuse, `idToIndex` invariant break, `evictCount` overflow) indicate internal corruption rather than recoverable errors.

**Study notes**
- Dynamic-table HPACK index is reverse of slice order (`ents[0]` oldest, HPACK index 1 newest).
- Map entries track newest matching item via stable unique IDs, not direct slice offsets.

