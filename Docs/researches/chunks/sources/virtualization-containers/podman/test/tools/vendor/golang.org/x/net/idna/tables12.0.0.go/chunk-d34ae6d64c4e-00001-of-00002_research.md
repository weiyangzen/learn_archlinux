### CHUNK: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/net/idna/tables12.0.0.go` (partial view)

**Purpose**
- Generated Unicode 12.0.0 IDNA data/lookup backend for `golang.org/x/net/idna`.
- Provides fast UTF-8 rune classification and mapping-table access used during domain label processing (validity checks, normalization/mapping decisions).

**Important symbols / configuration**
- Build tag: `//go:build go1.14 && !go1.16`
  - This file is selected only for that Go version window; other versions likely use sibling generated files.
- `const UnicodeVersion = "12.0.0"`: hard pins Unicode data version.
- `mappings` and `xorData` strings:
  - Compact encoded mapping payloads (large byte-packed tables), consumed elsewhere in package.
- `type idnaTrie struct{}` + constructor `newIdnaTrie(i int)`.
- UTF-8 lookup API:
  - `lookup([]byte) (uint16, int)`
  - `lookupUnsafe([]byte) uint16`
  - `lookupString(string) (uint16, int)`
  - `lookupStringUnsafe(string) uint16`
- Table-dispatch:
  - `lookupValue(n uint32, b byte) uint16`
  - Dense path via `idnaValues`
  - Sparse path via `idnaSparse.lookup(...)`
- Core data blobs in this chunk:
  - `idnaValues` (dense blocks)
  - `idnaIndex` (UTF-8 trie transitions)
  - `idnaSparseOffset`, `idnaSparseValues` (sparse compression)
  - Size/checksum comments document generated integrity.

**Dependencies**
- Depends on package-local types/vars not fully shown here (`idnaSparse`, `valueRange`, likely decoders using `mappings`/`xorData`).
- Generated from `golang.org/x/text` tooling (`go generate`), not handwritten logic.
- Consumed by higher-level IDNA processing code in the same package.

**Integration role**
- This is the data plane for rune-level IDNA decisions.
- Higher-level APIs call trie lookup repeatedly while scanning UTF-8 input; returned `uint16` categories/indices drive rule enforcement and mapping expansion.

**Risks / maintenance concerns**
- Manual edits are unsafe (`DO NOT EDIT`); regeneration is required for any Unicode/rule update.
- Unicode pinned to 12.0.0: behavior may diverge from newer Unicode/IDNA expectations if vendor snapshot is old.
- `lookupUnsafe*` variants can panic/out-of-bounds if callers violate “full valid rune” precondition.
- Illegal UTF-8 handling returns `(0, consumed-bytes)`; caller must advance correctly to avoid loop/logic bugs.
- Large static tables increase binary/data footprint.

**Study notes**
- Read `lookupValue` first to understand dense vs sparse lookup split.
- Then trace where `uint16` values are decoded into semantic actions (PVALID/disallowed/mapped/etc.) in adjacent package files.
- If auditing behavior drift, compare `UnicodeVersion` and generated checksum comments against upstream `x/net`/`x/text` release data.
- This chunk is partial; final sparse-table tail and any related decoder helpers are outside this view.
