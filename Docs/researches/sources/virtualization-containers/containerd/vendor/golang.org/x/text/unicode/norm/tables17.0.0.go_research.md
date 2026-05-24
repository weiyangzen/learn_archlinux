# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/tables17.0.0.go

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/tables17.0.0.go`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/tables17.0.0.go/chunk-1fe7e7464518-00001-of-00002_research.md` |
| 2 | 262144-402801 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/golang.org/x/text/unicode/norm/tables17.0.0.go/chunk-1fe7e7464518-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1fe7e7464518-00001-of-00002`

## CHUNK: `tables17.0.0.go` (bytes 0-262144)

### Purpose
This chunk is a generated data+lookup core for Unicode normalization in `golang.org/x/text/unicode/norm` (vendored under containerd). It encodes Unicode 17.0.0 normalization metadata and fast trie-based rune classification used by NFC/NFKC processing.

### Important symbols / configuration
- `//go:build go1.27`: file is gated to Go 1.27 builds.
- `Version = "17.0.0"`: normalization tables target Unicode 17.
- `MaxTransformChunkSize = 35 + maxNonStarters*4`: buffer-progress contract for `Transform`.
- Large generated tables:
  - `ccc` (combining class mapping aid)
  - `decomps` (decomposition byte payload; very large)
  - `nfcValues`, `nfcIndex`, `nfcSparseOffset`, `nfcSparseValues`
  - `nfkcValues`, `nfkcIndex` (NFKC tables begin in this chunk; truncated here)
- Trie APIs:
  - `nfcTrie.lookup`, `lookupUnsafe`, `lookupString`, `lookupStringUnsafe`
  - analogous `nfkcTrie` methods
  - `lookupValue` chooses dense block vs sparse lookup path.
- Generated checksum comments for trie/table blocks signal integrity expectations.

### Dependencies visible from this chunk
- Internal package globals/types referenced: `maxNonStarters`, `valueRange`, `nfcSparse`, `nfkcSparse` (not fully shown here), and `sparse.lookup(...)`.
- UTF-8 decoding is manual in trie methods; behavior depends on byte-level validation rules embedded here.
- `sync` is imported but not used in visible bytes, implying later lazy init or shared state in unseen portion.

### Integration role
- Serves as the low-level lookup substrate for normalization forms in `norm` package.
- Higher-level normalization logic depends on these tables to:
  - classify runes,
  - find decomposition/composition behavior,
  - preserve forward progress and error behavior on malformed UTF-8.

### Risks / review focus
- **Do not hand-edit**: generated table file; manual changes are brittle and likely incorrect.
- UTF-8 error semantics are subtle (`sz` returned as 0/1/2/3 depending on failure point); regressions here can desync callers.
- Table corruption risk is high-impact (silent normalization errors across scripts).
- Build-tag coupling (`go1.27`) can create version skew if other table files differ.

### Study notes
- Read this with package logic that consumes trie values; raw values alone are opaque.
- Use the `lookup*` functions as the executable spec for decoding/validation behavior.
- For auditing correctness, compare generated checksums and regenerate via upstream `go generate` rather than patching data manually.
- This is only chunk 1/2; full NFKC tables and any init/sync usage likely continue in chunk 2.

### Chunk 2: `chunk-1fe7e7464518-00002-of-00002`

### CHUNK `chunk-1fe7e7464518-00002-of-00002` — `tables17.0.0.go` (partial)

**Purpose**
- This chunk is the data-heavy tail of a generated Unicode normalization table file (`golang.org/x/text/unicode/norm`, vendored under containerd).
- It provides lookup tables for **NFKC/NFC-style normalization behavior** (indexing, sparse ranges, and recomposition mappings) for Unicode 17.0.0.

**Important symbols / configuration**
- `nfkcIndex [1472]uint16`
  - Block-index table (23 blocks) used to route code points into compacted NFKC table regions.
- `nfkcSparseOffset []uint16` (185 entries)
  - Offsets into sparse value blocks.
- `nfkcSparseValues [980]valueRange`
  - Sparse per-range mapping metadata (`value`, `lo`, `hi`) for compatibility normalization behavior.
- `recompMap map[uint32]rune`, `recompMapOnce sync.Once`
  - Lazy-initialized recomposition map for combining base+mark pairs into composed runes.
- `recompMapPacked` (commented as 7688 bytes entries; table total ~57KB)
  - Packed binary string encoding composition pairs (e.g., many Latin/Greek/Cyrillic/Indic/Kana compositions).

**Dependencies**
- Standard library: `sync.Once` for one-time recomposition map initialization.
- Internal `norm` package types/functions (not shown in this chunk), especially `valueRange` decoding and packed-map loader logic.
- Generated-data pipeline from upstream `x/text`; this file is not hand-maintained logic.

**Integration role**
- Runtime normalization calls in `norm` depend on these tables for fast property lookup and canonical/compatibility transformations.
- This vendored copy supports containerd’s transitive text-processing behavior wherever `x/text/unicode/norm` is used.

**Risks / maintenance concerns**
- High risk of subtle correctness regressions if edited manually; data is encoded/compacted and cross-table-consistent.
- Unicode-version drift risk: mixing tables from different versions can cause normalization mismatches.
- Initialization/perf risk is low but present: recomposition map build is deferred via `sync.Once`, so first-use latency exists.
- Encoded constants (`0xa000`, `0x81xx`, `0x99xx`, etc.) are opaque without decoder context; misinterpretation during debugging is common.

**Study notes**
- Treat this file as **generated artifact**; investigate behavior via:
  1. `valueRange`/lookup decode functions,
  2. recomposition map unpacker,
  3. upstream table generator scripts.
- For debugging a specific rune normalization issue, trace:
  1. block index (`nfkcIndex`),
  2. sparse range hit (`nfkcSparseOffset` + `nfkcSparseValues`),
  3. recomposition pair in `recompMapPacked` if composition is expected.
