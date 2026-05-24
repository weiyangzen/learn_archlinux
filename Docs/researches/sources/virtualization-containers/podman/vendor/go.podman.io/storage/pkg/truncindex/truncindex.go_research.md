# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/truncindex/truncindex.go

Source group: `group-035783-868020a3243c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/truncindex/truncindex.go`

### Purpose
Implements a concurrency-safe prefix index (`TruncIndex`) for full IDs (typically 64-char container/image digests), allowing lookup by shortest unambiguous prefix. This supports UX patterns like referencing containers by partial IDs.

### Important symbols and configuration
- `type TruncIndex struct`
  - Embeds `sync.RWMutex` for thread-safe reads/writes.
  - `trie *patricia.Trie` for efficient prefix traversal.
  - `ids map[string]struct{}` as exact-ID membership guard (duplicate detection and delete checks).
- Errors:
  - `ErrEmptyPrefix`: empty input/prefix.
  - `ErrIllegalChar`: ID contains space.
  - `ErrNotExist`: no exact/prefix match.
  - `ErrAmbiguousPrefix`: multiple IDs match prefix; carries `prefix`.
- `NewTruncIndex(ids []string)`
  - Initializes trie with `patricia.MaxPrefixPerNode(64)` (tuned for expected fixed ID length).
  - Silently ignores invalid IDs via `_ = idx.addID(id)`.
- Core methods:
  - `Add(id string)` / internal `addID` validate, reject duplicates, insert into map+trie.
  - `Delete(id string)` requires exact existing ID (not prefix delete), removes from map+trie.
  - `Get(s string)` traverses subtree for prefix `s`; returns unique full ID, ambiguous error, or not found.
  - `Iterate(handler)` visits all IDs under exclusive lock.

### Dependencies
- Standard: `errors`, `fmt`, `strings`, `sync`.
- External: `github.com/tchap/go-patricia/v2/patricia` for radix/patricia trie operations (`Insert`, `Delete`, `VisitSubtree`, `Visit`).

### Integration role
Acts as a utility inside storage/runtime layers where entities are keyed by long IDs but user/API surfaces accept short prefixes. The combination of trie + ambiguity checks enforces deterministic resolution semantics expected by container tooling.

### Risks and edge cases
- `NewTruncIndex` silently drops invalid IDs; startup/load issues may be masked.
- `Delete` only accepts full ID despite comment mentioning prefix ambiguity; callers must already resolve full ID (usually via `Get` first).
- `Iterate` holds write lock and invokes caller handler under lock; any reentry into `TruncIndex` methods can deadlock (explicitly documented).
- `Get` ambiguity error reports traversed prefix from callback context, not necessarily original query string, which may affect diagnostics.
- `ErrAmbiguousPrefix` intentionally bypasses `errname` lint (`nolint`), so naming diverges from Go convention.

### Study notes
- Design pattern: dual-structure consistency (`map` for exact checks + trie for prefix queries); operations must keep both in sync.
- Concurrency model: read-heavy lookups use `RLock`; mutation methods serialize with `Lock`.
- Prefix uniqueness behavior comes from scanning subtree and failing on second hit, not from precomputed shortest prefixes.

