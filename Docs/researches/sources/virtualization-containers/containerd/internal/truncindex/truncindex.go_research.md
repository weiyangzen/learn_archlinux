# Research: sources/virtualization-containers/containerd/internal/truncindex/truncindex.go

Source group: `group-028499-0cbe8ce0310b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/truncindex/truncindex.go`

**Purpose**
- Implements a thread-safe prefix index (`TruncIndex`) for resolving full IDs from short, unique prefixes.
- Intended for Docker/containerd-style 64-char identifiers (per comments and trie config).
- File is explicitly copied from `moby/moby/pkg/truncindex/truncindex.go`.

**Important Symbols / Configuration**
- Errors:
  - `ErrEmptyPrefix`: empty input/prefix.
  - `ErrIllegalChar`: ID contains space.
  - `ErrNotExist`: no match found.
  - `ErrAmbiguousPrefix`: multiple matches for a prefix.
- Type:
  - `TruncIndex`:
    - `sync.RWMutex` for concurrency.
    - `trie *patricia.Trie` for prefix search.
    - `ids map[string]struct{}` for exact membership and duplicate checks.
- Construction:
  - `NewTruncIndex(ids []string)` initializes Patricia trie with `patricia.MaxPrefixPerNode(64)`.
- Core methods:
  - `Add(id string)` / internal `addID`.
  - `Delete(id string)` removes exact ID.
  - `Get(prefix string)` resolves unique ID or returns ambiguity/not-found errors.
  - `Iterate(handler func(id string))` walks all IDs under lock.

**Dependencies**
- Standard library: `errors`, `fmt`, `strings`, `sync`.
- External: `github.com/tchap/go-patricia/v2/patricia` (trie operations: `Insert`, `Delete`, `VisitSubtree`, `Visit`).

**Integration Role**
- Internal utility package used where callers need ergonomic short-ID lookup with uniqueness enforcement.
- Combines fast prefix traversal (Patricia trie) with exact-ID tracking (`ids` map) for consistency and duplicate prevention.

**Risks / Edge Cases**
- `Iterate` holds write lock while invoking caller handler; handler calling back into `TruncIndex` can deadlock (explicitly documented), and long handlers block all readers/writers.
- `Delete` doc says “given prefix” and ambiguity handling, but implementation requires exact ID (`idx.ids[id]`); this doc/behavior mismatch can confuse callers.
- Validation is minimal: only rejects empty string and spaces; no format/length/charset enforcement.
- `Get` ambiguity detection relies on encountering >1 subtree item and aborting via error; behavior is correct but tied to traversal semantics.

**Study Notes**
- `Get` logic pattern is important: first match stored, second match clears `id` and returns `ErrAmbiguousPrefix` to short-circuit traversal.
- `ids` map + trie dual-structure avoids duplicate insertions and helps ensure delete correctness.
- Locking model: read lock for lookup, write lock for mutation and iteration; non-reentrant design is intentional and should be preserved.

