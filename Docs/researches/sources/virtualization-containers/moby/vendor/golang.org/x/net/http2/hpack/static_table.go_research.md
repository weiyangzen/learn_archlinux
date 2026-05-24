# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/hpack/static_table.go

Source group: `group-034269-401d3815ab83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/hpack/encode.go`
- **Purpose:** Implements HPACK header block encoding for HTTP/2, including dynamic table management, header representation selection, varint/string encoding, and optional Huffman compression.
- **Important symbols/config:**
  - `Encoder` holds `dynTab`, `minSize`, `maxSizeLimit`, `tableSizeUpdate`, output `io.Writer`, and scratch `buf`.
  - Defaults: `initialHeaderTableSize = 4096`, `maxSizeLimit` initially 4096.
  - `WriteField` is the main API; emits pending table-size updates before the field.
  - `SetMaxDynamicTableSize` and `SetMaxDynamicTableSizeLimit` enforce peer/table bounds and schedule update frames.
  - `shouldIndex` avoids indexing `Sensitive` headers and oversized entries.
  - Encoding helpers: `appendIndexed`, `appendNewName`, `appendIndexedName`, `appendTableSize`, `appendVarInt`, `appendHpackString`, `encodeTypeByte`.
- **Dependencies:** Uses package-local `dynamicTable`, `staticTable`, `HeaderField`, `HuffmanEncodeLength`, `AppendHuffmanString`; external dependency is `io.Writer`.
- **Integration role:** Produces on-wire HPACK bytes consumed by HTTP/2 framing logic; keeps encoder-side dynamic table synchronized with peer decoder expectations.
- **Risks/edge cases:**
  - `WriteField` treats short writes as `io.ErrShortWrite`.
  - Table-size update sequencing is stateful (`minSize` + `tableSizeUpdate`); misuse could desync peer state.
  - `appendVarInt` assumes valid `n` usage from callers.
- **Study notes:** `searchTable` prioritizes static exact matches, then dynamic; name-only matches still optimize literal-with-indexed-name encoding. Huffman is used only if strictly shorter.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/hpack/hpack.go`
- **Purpose:** Defines core HPACK types and most decode-side state machine (incremental parsing, table handling, string/varint parsing, and header emission controls).
- **Important symbols/config:**
  - Errors/types: `DecodingError`, `InvalidIndexError`, `ErrStringLength`, `errNeedMore`, `errVarintOverflow`.
  - `HeaderField` (`Name`, `Value`, `Sensitive`) plus helpers `IsPseudo`, `Size`.
  - `Decoder` fields: dynamic table, emit callback, emit gating, max string length, buffered incremental input, `firstField` enforcement.
  - `NewDecoder(maxDynamicTableSize, emitFunc)` sets `allowedMaxSize` and current max.
  - Controls: `SetMaxStringLength`, `SetEmitFunc`, `SetEmitEnabled`, `SetMaxDynamicTableSize`, `SetAllowedMaxDynamicTableSize`.
  - Parsing pipeline: `Write` -> `parseHeaderFieldRepr` -> (`parseFieldIndexed` / `parseFieldLiteral` / `parseDynamicTableSizeUpdate`).
  - `dynamicTable` eviction logic enforces byte-size limits.
- **Dependencies:** Relies on `headerFieldTable` + `staticTable` from other package files and Huffman decode path (`huffmanDecode`, `bufPool`).
- **Integration role:** Central decode engine for HPACK blocks in HTTP/2 streams; maintains decoder sync while optionally suppressing field emission for header-list-limit enforcement.
- **Risks/edge cases:**
  - Strict protocol checks: invalid indices, oversized dynamic table updates, forbidden update timing, truncated header blocks.
  - `readVarInt` overflow guard is heuristic (`m >= 63`, with TODO comment).
  - If `emitEnabled=false`, decoding may skip string materialization unless needed for indexing, which is intentional for resource control.
- **Study notes:** `firstField` + dynamic-table-size-update rule is RFC-critical; `DecodeFull` is convenience on top of incremental `Write`/`Close`.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/hpack/huffman.go`
- **Purpose:** Implements HPACK Huffman encode/decode primitives and builds a fast decode trie from RFC code tables.
- **Important symbols/config:**
  - `bufPool` (`sync.Pool`) reduces allocations in decode paths.
  - Public APIs: `HuffmanDecode`, `HuffmanDecodeToString`, `AppendHuffmanString`, `HuffmanEncodeLength`.
  - Internal decode: `huffmanDecode(buf, maxLen, v)` validates padding/EOS constraints per RFC 7541 §5.2.
  - Trie node model: `node{children, codeLen, sym}` with lazy singleton root via `sync.Once`.
  - `ErrInvalidHuffman` for invalid encoded bitstreams.
- **Dependencies:** Uses `huffmanCodes` and `huffmanCodeLen` tables from `tables.go`; shared `ErrStringLength` from package.
- **Integration role:** Used by encoder to compress strings and by decoder to expand Huffman literals while enforcing size limits.
- **Risks/edge cases:**
  - Invalid traversal/padding returns hard decode errors.
  - `maxLen` enforcement prevents oversized decoded output.
  - Correctness depends on code-table integrity and trie construction assumptions.
- **Study notes:** `AppendHuffmanString` uses bit-packing optimized around max code length 30 and pads with EOS prefix bits.

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/hpack/static_table.go`
- **Purpose:** Generated RFC static header table for HPACK, including lookup maps and ordered entries.
- **Important symbols/config:**
  - Global `staticTable *headerFieldTable` initialized with:
    - `byName` map (header name -> HPACK index id)
    - `byNameValue` map (name/value pair -> index id)
    - `ents []HeaderField` in RFC-defined index order (61 entries).
  - Includes pseudo-header and common HTTP header defaults (e.g., `:method GET/POST`, `:status` variants).
- **Dependencies:** Uses `headerFieldTable`, `pairNameValue`, `HeaderField` from package.
- **Integration role:** Shared immutable baseline for both encoder lookup (`searchTable`) and decoder index resolution (`at`).
- **Risks/edge cases:**
  - Generated file; manual edits risk RFC/index mismatch.
  - Any inconsistency across maps and `ents` would cause incorrect indexing/decoding behavior.
- **Study notes:** This is intentionally duplicated lookup structure for performance (name-only and exact name/value matches).

### `sources/virtualization-containers/moby/vendor/golang.org/x/net/http2/hpack/tables.go`
- **Purpose:** Implements mutable table mechanics used by both static/dynamic table abstractions and contains Huffman code tables.
- **Important symbols/config:**
  - `headerFieldTable` tracks `ents`, `evictCount`, `byName`, `byNameValue`.
  - Core methods: `init`, `len`, `addEntry`, `evictOldest`, `search`, `idToIndex`.
  - Unique-id scheme (`evictCount` + position) preserves newest-entry lookups across evictions.
  - `huffmanCodes` + `huffmanCodeLen`: canonical 256-symbol HPACK Huffman tables.
- **Dependencies:** Used by `dynamicTable` in `hpack.go`, and by static table generation/lookup; Huffman tables consumed by `huffman.go`.
- **Integration role:** Provides indexing semantics and eviction-safe reverse mapping needed for HPACK dynamic table correctness and performance.
- **Risks/edge cases:**
  - Panics on logic invariant breaks (`evictOldest` bounds, `idToIndex` stale id, `evictCount` overflow).
  - Subtle dynamic indexing reversal (`newest` has lowest HPACK index) is easy to misuse outside these helpers.
- **Study notes:** `search` avoids exact name/value matches for `Sensitive` headers, forcing safer literal behavior in higher-level encoding logic.

