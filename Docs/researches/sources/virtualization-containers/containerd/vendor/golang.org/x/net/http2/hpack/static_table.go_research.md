# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/hpack/static_table.go

Source group: `group-029124-376b1f21b95e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/hpack/encode.go`
- **Purpose:** Implements HPACK header block encoding (`Encoder`) for HTTP/2, including literal/indexed forms, Huffman string encoding, and dynamic table size update emission.
- **Important symbols/config:**
  - `Encoder` fields: `dynTab`, `minSize`, `maxSizeLimit`, `tableSizeUpdate`, `w`, `buf`.
  - `NewEncoder` initializes dynamic table size to `4096` (`initialHeaderTableSize`).
  - `WriteField` is the main entrypoint; may emit one or two table-size updates before the field.
  - `SetMaxDynamicTableSize` and `SetMaxDynamicTableSizeLimit` coordinate runtime table bound changes.
  - `shouldIndex` indexes only when `!Sensitive` and `f.Size() <= dynTab.maxSize`.
- **Dependencies:** Uses `HeaderField`, `dynamicTable`, `staticTable`, `HuffmanEncodeLength`, `AppendHuffmanString`, and varint/string helpers in this package; writes to injected `io.Writer`.
- **Integration role:** Produces wire-format HPACK bytes for outbound headers in HTTP/2 stacks; keeps encoder-side dynamic table synchronized with emitted representation.
- **Risks/edge cases:**
  - Not concurrency-safe; internal `buf`/table state is mutable per call.
  - `WriteField` treats partial writer writes as `io.ErrShortWrite`.
  - Table size update sequencing is subtle (`minSize` then current max) and must match RFC behavior.
  - `appendVarInt`/string encoding correctness is critical; malformed output breaks peer decoding.
- **Study notes:** Focus on `searchTable` precedence (static exact match first, then dynamic), and how `Sensitive` forces “never indexed” semantics while still allowing indexed-name literal forms.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/hpack/hpack.go`
- **Purpose:** Core HPACK model/types plus full decoder state machine for incremental header block parsing.
- **Important symbols/config:**
  - Error types: `DecodingError`, `InvalidIndexError`, `ErrStringLength`, internal `errNeedMore`.
  - `HeaderField` with `Sensitive`, `IsPseudo`, and RFC entry `Size()`.
  - `Decoder` state: `dynTab`, emit callback controls, `maxStrLen`, `saveBuf` for fragmented input, `firstField`.
  - `Write` performs incremental parse and buffering; `Close` validates no trailing truncation.
  - `parseHeaderFieldRepr` dispatches by HPACK prefix bits (indexed/literal/update).
  - `SetAllowedMaxDynamicTableSize` enforces peer update upper bound.
- **Dependencies:** Uses `dynamicTable`, `headerFieldTable`, `staticTable`, Huffman decode (`huffmanDecode`, `bufPool`), varint/string parsing helpers in-file.
- **Integration role:** Consumes inbound HPACK bytes from HTTP/2 HEADERS/CONTINUATION frames and emits decoded fields while maintaining per-connection dynamic table state.
- **Risks/edge cases:**
  - Fragmented input handling relies on `errNeedMore` discipline; bugs here can desync decode state.
  - Dynamic table size update validity is enforced at header-block start rules.
  - `maxStrLen` protects memory/CPU but may reject oversized peer headers early.
  - Several panic paths exist for programmer misuse (e.g., bad varint prefix in `readVarInt`), though not expected from normal call paths.
- **Study notes:** Trace `Write -> parse* -> callEmit` with `emitEnabled=false` to understand MAX_HEADER_LIST_SIZE-style enforcement without full decode cost.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/hpack/huffman.go`
- **Purpose:** HPACK Huffman codec implementation (decode APIs, encode append helper, encoded length estimator).
- **Important symbols/config:**
  - Public decode APIs: `HuffmanDecode`, `HuffmanDecodeToString`.
  - `huffmanDecode` does bitwise trie walking with RFC padding validation and optional `maxLen` guard.
  - Lazy global trie init: `buildRootOnce`, `lazyRootHuffmanNode`, `buildRootHuffmanNode`.
  - Encode helper: `AppendHuffmanString` packs bits and pads using EOS prefix bits.
  - `bufPool` (`sync.Pool`) amortizes buffer allocations.
- **Dependencies:** Uses Huffman tables from `tables.go` (`huffmanCodes`, `huffmanCodeLen`) and `ErrStringLength` from package.
- **Integration role:** Shared by encoder (`appendHpackString`) and decoder (`decodeString`) for HPACK string literal compression/decompression.
- **Risks/edge cases:**
  - Bit-manipulation correctness is critical; invalid padding/incomplete symbols return `ErrInvalidHuffman`.
  - `maxLen` checks prevent decompression growth attacks.
  - Trie build assumptions depend on table size/contents consistency (`len==256` panic check).
- **Study notes:** Validate understanding of EOS padding rule and why trailing bits must be all-ones prefix in HPACK section 5.2.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/hpack/static_table.go`
- **Purpose:** Generated RFC static header table data for HPACK (names, name+value pairs, ordered entries).
- **Important symbols/config:**
  - Global `staticTable *headerFieldTable`.
  - `byName` and `byNameValue` maps provide fast lookup to static indices.
  - `ents` contains ordered canonical static entries (61 items).
  - Generated file marker (`go generate gen.go`, DO NOT EDIT).
- **Dependencies:** Relies on `headerFieldTable`, `pairNameValue`, `HeaderField` definitions in package.
- **Integration role:** Used by both encoder and decoder for static-index resolution and mixed static+dynamic indexing space.
- **Risks/edge cases:**
  - Being generated/vendor code means manual edits are unsafe and may diverge from RFC/source generator.
  - Any mismatch between map indices and `ents` ordering would cause protocol-level corruption.
- **Study notes:** Treat as immutable reference data; debugging index mismatches should compare `ents` order vs RFC static table numbering.

### FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/http2/hpack/tables.go`
- **Purpose:** Implements mutable header table mechanics (especially dynamic table) and ships HPACK Huffman code tables.
- **Important symbols/config:**
  - `headerFieldTable` with `ents`, `evictCount`, `byName`, `byNameValue`.
  - Unique-id model decouples map references from slice eviction churn.
  - `addEntry`, `evictOldest`, `search`, `idToIndex` maintain HPACK index semantics (dynamic table is reverse-indexed vs slice order).
  - `huffmanCodes` and `huffmanCodeLen` arrays define canonical HPACK Huffman codebook.
- **Dependencies:** Used by `dynamicTable` in `hpack.go`, encoder lookup in `encode.go`, Huffman builder/encoder in `huffman.go`.
- **Integration role:** Core shared infrastructure: lookup/eviction performance for compression context + static code tables for string coding.
- **Risks/edge cases:**
  - Panic guards on invalid eviction/index math (`evictOldest` bounds, `idToIndex` stale id).
  - Sensitive headers are excluded from name+value match in `search` (`!f.Sensitive` gate), affecting compression behavior by design.
  - Correctness depends on `evictCount` monotonicity and map cleanup during eviction.
- **Study notes:** The unique-id + reverse-index mapping is the key mental model for understanding dynamic-table search correctness and avoiding off-by-one errors.

