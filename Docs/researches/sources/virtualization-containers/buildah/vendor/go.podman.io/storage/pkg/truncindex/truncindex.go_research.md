# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/truncindex/truncindex.go

Source group: `group-028054-83dbe28f2070`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/truncindex/truncindex.go`

**Purpose**
- Implements a thread-safe truncated-ID index for container/image-like IDs.
- Supports lookup by unique prefix (short IDs), mirroring Docker/Podman UX where users type only an unambiguous prefix.

**Important symbols and configuration**
- `TruncIndex`:
  - Embeds `sync.RWMutex` for concurrency control.
  - `trie *patricia.Trie` for prefix search.
  - `ids map[string]struct{}` for exact-existence tracking and duplicate prevention.
- Errors:
  - `ErrEmptyPrefix`: empty input/prefix.
  - `ErrIllegalChar`: ID contains space.
  - `ErrNotExist`: no matching ID.
  - `ErrAmbiguousPrefix`: multiple matches for prefix.
- Constructor:
  - `NewTruncIndex(ids []string)` initializes trie with `patricia.MaxPrefixPerNode(64)` (optimized for 64-char IDs).
  - Silently ignores invalid seed IDs (`_ = idx.addID(id)`).
- Core methods:
  - `Add(id)` / internal `addID(id)` validation + insert.
  - `Delete(id)` removes exact ID (despite comment wording about prefix).
  - `Get(prefix)` traverses subtree; returns exact ID if uniquely matched, ambiguity error otherwise.
  - `Iterate(handler)` visits all IDs while holding write lock.

**Dependencies**
- Standard library: `errors`, `fmt`, `strings`, `sync`.
- External: `github.com/tchap/go-patricia/v2/patricia` for Patricia trie prefix operations.

**Integration role**
- Vendor utility in `go.podman.io/storage`; likely used by higher-level storage/container code to resolve short IDs to canonical full IDs efficiently.
- `ids` map + trie dual structure ensures fast exact checks and prefix lookups.

**Risks and edge cases**
- `Iterate` holds write lock and calls user handler inside lock; handler re-entry into `TruncIndex` public methods can deadlock (explicitly documented).
- `NewTruncIndex` silently drops invalid initial IDs, which can mask data-quality issues.
- `Delete` comment says “given prefix” but implementation requires exact ID (`idx.ids[id]` check); potential doc/expectation mismatch.
- `Get` ambiguity error reports the trie node prefix from callback, not necessarily the original query string.

**Study notes**
- Good example of combining exact-index (`map`) and prefix-index (`patricia trie`) for correctness + performance.
- Concurrency model is simple: read lock for lookup, write lock for mutation/iteration.
- Error taxonomy is clear and caller-friendly for CLI/API short-ID resolution flows.

