# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/hpack/static_table.go

Source group: `group-028094-05debc7eafb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/hpack/encode.go`

- **Purpose**: Implements HPACK header block encoding for HTTP/2 (`Encoder`), including literal/indexed field representations, dynamic table management, and deferred table-size update emission.
- **Important symbols/config**:
  - `Encoder` fields: `dynTab`, `minSize`, `maxSizeLimit`, `tableSizeUpdate`, `w`, `buf`.
  - Defaults: `initialHeaderTableSize = 4096`, `maxSizeLimit` initialized to 4096.
  - `WriteField` is the main entry point; emits pending table-size updates before header encoding.
  - `SetMaxDynamicTableSize` vs `SetMaxDynamicTableSizeLimit`: requested size is clamped by limit; update emitted on next `WriteField`.
  - `shouldIndex`: skips indexing for `Sensitive` headers or entries larger than current dynamic table size.
- **Dependencies**:
  - Internal package pieces: `dynamicTable`, `HeaderField`, `staticTable`, Huffman helpers (`HuffmanEncodeLength`, `AppendHuffmanString`).
  - Standard library: `io.Writer`.
- **Integration role**:
  - Producer-side counterpart to `Decoder` in `hpack.go`; writes canonical HPACK wire format used by HTTP/2 framing layer.
  - Relies on shared table/search semantics in `tables.go` and `static_table.go`.
- **Risks / edge cases**:
  - Correctness depends on `WriteField` call ordering for table-size update semantics.
  - `io.ErrShortWrite` handling is explicit; callers must propagate errors.
  - Name/value matching preference (static before dynamic) affects compression efficiency and determinism.
- **Study notes**:
  - Representation dispatch is encoded via prefix bits (`appendIndexed`, `appendIndexedName`, `appendNewName`, `appendTableSize`).
  - String encoding uses Huffman only when strictly shorter, reducing unnecessary decode cost.

---

## `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/hpack/hpack.go`

- **Purpose**: Core HPACK model and decoder state machine: header field type definitions, dynamic table lifecycle, incremental parse/write flow, and protocol error handling.
- **Important symbols/config**:
  - Types: `HeaderField`, `Decoder`, `dynamicTable`, `DecodingError`, `InvalidIndexError`.
  - `HeaderField.Size()` follows RFC 7541 section 4.1 (`len(name)+len(value)+32`).
  - `Decoder` controls: `SetMaxStringLength`, `SetEmitEnabled`, `SetAllowedMaxDynamicTableSize`, `SetMaxDynamicTableSize`.
  - Parsing pipeline: `Write` -> `parseHeaderFieldRepr` -> specific parse method (`parseFieldIndexed`, `parseFieldLiteral`, `parseDynamicTableSizeUpdate`).
  - Sentinel/internal errors: `errNeedMore`, `errVarintOverflow`, exported `ErrStringLength`.
- **Dependencies**:
  - Internal: `staticTable`, `headerFieldTable`, Huffman decode (`decodeString` -> `huffmanDecode`, `bufPool` from `huffman.go`).
  - Standard: `bytes`, `errors`, `fmt`.
- **Integration role**:
  - Consumer-side HPACK decode engine used by HTTP/2 stack when processing compressed header blocks.
  - Maintains dynamic table sync required across frames/blocks; optional emit suppression supports header-size enforcement without losing decode state.
- **Risks / edge cases**:
  - Dynamic table size update legality is strict (`firstField` + table state check); malformed peer input returns decoding errors.
  - Partial input handling via `saveBuf` prevents reparsing from scratch but must guard memory growth (`ErrStringLength` fallback check).
  - `readVarInt` overflow logic is conservative (`m >= 63`), intentionally defensive.
  - When emit is disabled, decode avoids some string decoding unless needed for indexing; behavior is subtle but performance-oriented.
- **Study notes**:
  - `at(i)` reveals dynamic-table index reversal rule (HPACK index 1 = newest, internal slice 0 = oldest).
  - `DecodeFull` is convenience/debug path; real usage is incremental `Write` + `Close`.

---

## `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/hpack/huffman.go`

- **Purpose**: Implements HPACK Huffman encode/decode primitives and lazy-built decode trie for RFC 7541 string compression.
- **Important symbols/config**:
  - Public APIs: `HuffmanDecode`, `HuffmanDecodeToString`, `AppendHuffmanString`, `HuffmanEncodeLength`.
  - Errors: `ErrInvalidHuffman` for invalid code/padding; `ErrStringLength` propagated when `maxLen` exceeded.
  - Decoder core: `huffmanDecode(buf, maxLen, v)` with bit-buffer traversal over trie nodes.
  - Trie setup: `getRootHuffmanNode` + `sync.Once` (`buildRootHuffmanNode`).
  - Performance helpers: shared `bufPool` (`sync.Pool`).
- **Dependencies**:
  - Standard: `bytes`, `errors`, `io`, `sync`.
  - Internal tables: `huffmanCodes`, `huffmanCodeLen` from `tables.go`.
- **Integration role**:
  - Used by encoder string path (`appendHpackString`) and decoder string path (`decodeString`), making compression interop symmetric.
- **Risks / edge cases**:
  - Padding validation is strict (must be EOS-prefix bits); malformed trailing bits fail decode.
  - Decode trie must match `huffmanCodes`/`huffmanCodeLen` exactly; mismatch would corrupt all Huffman handling.
  - Length-limited decoding is critical for resource control under adversarial headers.
- **Study notes**:
  - `AppendHuffmanString` uses a 64-bit bit-buffer and 32-bit flush strategy to keep append operations efficient.
  - `incomparable` marker prevents accidental struct comparability/copy semantics on trie nodes.

---

## `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/hpack/static_table.go`

- **Purpose**: Generated RFC static table data (index 1..61) for HPACK name and name/value lookups.
- **Important symbols/config**:
  - Global `staticTable` (`*headerFieldTable`) prefilled with:
    - `byName` map (name -> index id),
    - `byNameValue` map ((name,value) -> index id),
    - `ents []HeaderField` ordered by HPACK static index.
  - Includes pseudo-headers and common HTTP headers; values populated where RFC defines canonical values (e.g., `:method GET`).
- **Dependencies**:
  - Depends on `headerFieldTable` and `HeaderField` definitions from `tables.go`/`hpack.go`.
  - No runtime logic beyond static initialization.
- **Integration role**:
  - Shared read-only lookup source for both encoding (`searchTable`) and decoding (`at(i)`), ensuring consistent static index semantics.
- **Risks / edge cases**:
  - Generated artifact; manual edits risk index drift and protocol incompatibility.
  - Correctness hinges on exact ordering and mapping consistency across all three structures (`byName`, `byNameValue`, `ents`).
- **Study notes**:
  - File is explicitly code-generated (`go generate gen.go`), so update flow should go through generator, not manual patching.

---

## `sources/virtualization-containers/buildah/vendor/golang.org/x/net/http2/hpack/tables.go`

- **Purpose**: Provides table data structures and algorithms for static/dynamic header indexing plus embedded Huffman code tables.
- **Important symbols/config**:
  - `headerFieldTable`: maintains entries, monotonic `evictCount`, and reverse indexes (`byName`, `byNameValue`).
  - `addEntry` clones strings (`strings.Clone`) to reduce escape/lifetime coupling.
  - `evictOldest`: removes oldest `n`, updates maps only if mapping points to evicted unique id.
  - `search`: exact name+value match (if not sensitive) preferred; else name-only match.
  - `idToIndex`: converts stable unique id -> HPACK index; dynamic tables reverse index order.
  - Large constants: `huffmanCodes` + `huffmanCodeLen` for all 256 byte symbols.
- **Dependencies**:
  - Standard: `fmt`, `strings`.
  - Coupled to global `staticTable` and Huffman logic in `huffman.go`.
- **Integration role**:
  - Core indexing substrate used by both encoder and decoder dynamic table logic.
  - Supplies canonical Huffman tables consumed by encode/decode string functions.
- **Risks / edge cases**:
  - Internal panics on invariant violations (`evictOldest` bounds, `evictCount` overflow, stale id in `idToIndex`).
  - Sensitive headers intentionally excluded from name+value lookup path to avoid indexing leaks.
  - Dynamic index reversal is easy to misuse when extending code.
- **Study notes**:
  - Unique-id design decouples map identity from slice position across evictions, enabling O(1)-style recent-entry lookup semantics.
  - This file carries both table algorithms and Huffman constants, so it is a hotspot for protocol correctness and performance.

