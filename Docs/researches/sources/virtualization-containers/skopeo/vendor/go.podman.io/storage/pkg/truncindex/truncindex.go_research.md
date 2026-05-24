# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/truncindex/truncindex.go

Source group: `group-037591-8359d6909567`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/truncindex/truncindex.go`

**Purpose**
- Implements `truncindex`: a thread-safe prefix index for full IDs (typically container/image digests/IDs), allowing lookup by shortest unique prefix.
- Mirrors Docker-style UX where users type abbreviated IDs.

**Important symbols / configuration**
- `type TruncIndex`:
  - `sync.RWMutex` for concurrency control.
  - `trie *patricia.Trie` for prefix search.
  - `ids map[string]struct{}` for exact-membership tracking and duplicate checks.
- Errors:
  - `ErrEmptyPrefix`, `ErrIllegalChar`, `ErrNotExist`.
  - `ErrAmbiguousPrefix{prefix string}` when prefix matches more than one ID.
- `NewTruncIndex(ids []string)`:
  - Builds trie with `patricia.MaxPrefixPerNode(64)` (optimized for fixed-length IDs, noted as 64 chars).
  - Silently ignores invalid initial IDs (`_ = idx.addID(id)`).
- Core methods:
  - `Add(id)`: validated insert under write lock.
  - `Delete(id)`: exact-ID delete only (despite comment mentioning prefix behavior).
  - `Get(prefix)`: subtree traversal; returns unique match, ambiguous error, or not found.
  - `Iterate(handler)`: iterates all stored IDs while holding write lock.

**Dependencies**
- Standard: `errors`, `fmt`, `strings`, `sync`.
- External: `github.com/tchap/go-patricia/v2/patricia` for radix/patricia trie prefix operations.

**Integration role**
- Vendor utility in Podman storage stack (under Skopeo vendor tree) used where object references must accept abbreviated IDs safely.
- Sits between user-facing shorthand input and canonical full-ID storage.

**Risks / edge cases**
- Initialization behavior may hide data quality issues: invalid IDs in `NewTruncIndex` are dropped silently.
- `Delete` API docs mention prefix ambiguity, but implementation requires exact ID; potential caller confusion.
- `Iterate` holds exclusive lock and executes external callback under lock; callback reentry into `TruncIndex` can deadlock (explicitly documented), and long callbacks block all operations.
- No validation of ID length/charset beyond non-empty and no spaces.

**Study notes**
- Ambiguity detection in `Get` is done by visiting subtree and erroring on second match; first match is discarded to ensure no accidental partial success.
- Dual structure (`ids` map + trie) is intentional: map for exact existence/dup detection, trie for prefix lookup.
- Good place to inspect call sites for assumptions about `Delete` semantics and whether silent-init drops are acceptable.

