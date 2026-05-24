# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/hpack/static_table.go

Source group: `group-035829-42d7bfcc284b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/hpack/encode.go`

**Purpose**
- Implements HPACK header block encoding (`Encoder`) for HTTP/2, including dynamic table management and wire-format emission.

**Important symbols / configuration**
- `Encoder`: owns `dynTab`, size-update state (`minSize`, `maxSizeLimit`, `tableSizeUpdate`), output `io.Writer`, and reusable `buf`.
- `NewEncoder`: initializes dynamic table to RFC default `4096`.
- `WriteField`: main encode path; emits pending table-size updates before the next field, then chooses indexed vs literal forms.
- `SetMaxDynamicTableSize` / `SetMaxDynamicTableSizeLimit`: enforce table-size bounds and schedule RFC-required size-update frames.
- `shouldIndex`: avoids indexing `Sensitive` fields and fields larger than table capacity.
- `appendVarInt`, `appendHpackString`, `AppendHuffmanString` path selection: core wire encoding primitives.

**Dependencies**
- Uses `dynamicTable` and `staticTable` search APIs from package internals.
- Uses Huffman helpers (`HuffmanEncodeLength`, `AppendHuffmanString`) for optional string compression.
- Writes to generic `io.Writer`.

**Integration role**
- Producer-side counterpart to decoder logic in `hpack.go`; determines compression efficiency and dynamic-table synchronization for peer decoders.

**Risks / edge cases**
- Stateful encoder; not safe for concurrent `WriteField` without external sync.
- If `io.Writer` partially writes, returns `io.ErrShortWrite`; caller must handle.
- Table-size update ordering is strict; misuse of size setters can cause protocol sync issues if caller interleaves incorrectly.

**Study notes**
- Follow `WriteField` branches with three cases: full indexed, literal indexed-name, literal new-name.
- Verify how `searchTable` prioritizes static exact match, then dynamic table.

---

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/hpack/hpack.go`

**Purpose**
- Defines core HPACK data model (`HeaderField`), decode engine (`Decoder`), dynamic table behavior, and parsing state machine.

**Important symbols / configuration**
- `HeaderField`: name/value plus `Sensitive`; `Size()` follows RFC 7541 section 4.1 (`len(name)+len(value)+32`).
- `Decoder`: incremental parser with emit callback, max string limit, internal buffering (`buf` + `saveBuf`), and `firstField` tracking.
- `Write`: streaming decode loop; preserves partial data via `errNeedMore`.
- `parseHeaderFieldRepr`: dispatches by leading bits to indexed, literal, never-indexed, or table-size-update forms.
- `readVarInt`, `readString`, `decodeString`: low-level parse/decode pipeline with length guards.
- `dynamicTable`: size-bound table with eviction semantics.

**Dependencies**
- Relies on `headerFieldTable`/`staticTable` lookup and indexing semantics from `tables.go`/`static_table.go`.
- Calls Huffman decoder (`huffmanDecode`) from `huffman.go`.
- Uses `bytes`, `errors`, `fmt`.

**Integration role**
- Consumer-side protocol correctness anchor: keeps decode state synchronized with encoder updates and enforces HPACK validity constraints.

**Risks / edge cases**
- Invalid indices and malformed varints are fatal decode errors (`DecodingError`, `InvalidIndexError`).
- `SetEmitEnabled(false)` skips string decode unless needed for indexing; good for limits but easy to misunderstand in instrumentation.
- Dynamic table size update placement is strictly checked; malformed peer streams fail hard.
- `maxStrLen` protects memory/CPU but can reject otherwise decodable streams.

**Study notes**
- Read alongside RFC sections 5 and 6; bit-pattern dispatch matches spec sections directly.
- Trace `parseFieldLiteral` carefully: deferred decode (`undecodedString`) is key performance behavior.

---

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/hpack/huffman.go`

**Purpose**
- Implements HPACK Huffman encode/decode and builds a fast decode trie from static Huffman tables.

**Important symbols / configuration**
- `HuffmanDecode`, `HuffmanDecodeToString`: public decode helpers.
- `huffmanDecode`: core bit-walking decoder with RFC padding/EOS validation and optional `maxLen` enforcement.
- `buildRootHuffmanNode` + `sync.Once`: lazily constructs trie from `huffmanCodes`/`huffmanCodeLen`.
- `AppendHuffmanString`: encoder-side bit packing with EOS-prefix padding.
- `HuffmanEncodeLength`: predicts compressed byte length for encode decision logic.

**Dependencies**
- Uses table data from `tables.go`.
- Uses `sync.Pool` (`bufPool`) for reusable buffers, plus `bytes`, `io`, `errors`.

**Integration role**
- Shared compression primitive used by encoder (`appendHpackString`) and decoder (`decodeString`), directly affecting performance and wire compatibility.

**Risks / edge cases**
- Strict RFC compliance checks can reject streams with bad padding or incomplete symbols (`ErrInvalidHuffman`).
- `maxLen` guard returns `ErrStringLength` during decode to bound resource usage.
- Bit-buffer logic is subtle; regression risk is high if modified.

**Study notes**
- Validate understanding by round-tripping small strings and boundary cases (padding, maxLen, invalid tails).
- Trie construction uses 8-bit fanout chunks for speed; this is a performance-oriented design.

---

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/hpack/static_table.go`

**Purpose**
- Generated RFC static header table (indices, entries, and fast lookup maps) used by HPACK encode/decode.

**Important symbols / configuration**
- Global `staticTable *headerFieldTable`.
- `byName` and `byNameValue` provide O(1)-style lookup for common headers and exact pairs.
- `ents` preserves canonical index ordering (1..61).

**Dependencies**
- Uses `headerFieldTable`, `pairNameValue`, and `HeaderField` types from package internals.

**Integration role**
- First lookup target in encoder/decoder index resolution; critical for compact encodings and interoperable index mapping.

**Risks / edge cases**
- Generated artifact; manual edits would desynchronize indices/maps and break correctness.
- Tied to specific HPACK static table version; updates require regeneration, not hand changes.

**Study notes**
- Keep index semantics in mind: HPACK indices are 1-based.
- Useful baseline for understanding why many pseudo/common headers are encoded as tiny indexed references.

---

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/http2/hpack/tables.go`

**Purpose**
- Provides mutable table mechanics (`headerFieldTable`) for static/dynamic lookup behavior and embeds canonical Huffman code/length arrays.

**Important symbols / configuration**
- `headerFieldTable` fields: `ents`, `evictCount`, `byName`, `byNameValue`.
- `addEntry`, `evictOldest`: maintain newest-ID maps and garbage-collect evicted string references.
- `search`: exact name/value match preferred (unless `Sensitive`), fallback to name-only.
- `idToIndex`: converts stable unique IDs to HPACK indices; dynamic tables are reverse-indexed (newest has smallest index).
- `huffmanCodes`, `huffmanCodeLen`: RFC coding tables used by `huffman.go`.

**Dependencies**
- Uses `fmt` for panic diagnostics.
- Referenced by encoder/decoder and Huffman builder.

**Integration role**
- Core data-structure layer that makes dynamic-table compression practical and correct across evictions and index remapping.

**Risks / edge cases**
- Panics on impossible states (`evictOldest` overrun, `idToIndex` stale ID, `evictCount` overflow guard).
- `t != staticTable` pointer identity drives index mode; correctness assumes single global static table instance.
- Search behavior intentionally ignores value-match for sensitive fields to avoid indexing-sensitive replay effects.

**Study notes**
- Understand unique ID vs HPACK index distinction; most subtle logic lives here.
- Eviction updates both maps conditionally to avoid deleting newer duplicate-name entries.

