# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/staticfs/static.go

Source group: `group-033697-3273c956bc16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/staticfs/merge.go`

**Purpose**
- Implements `MergeFS`, a two-layer `fsutil.FS` view (`Upper` over `Lower`).
- Provides merged directory walking and read fallback semantics.

**Important symbols / behavior**
- `type MergeFS { Lower, Upper fsutil.FS }`: composition of two filesystems.
- `Walk(...)`:
  - Runs `Lower.Walk` and `Upper.Walk` concurrently (`errgroup`).
  - Streams entries through channels and performs a merge-like ordered read.
  - Uses `record.key()` (`convertPathToKey`) for lexicographic compare.
  - On same key, emits `Upper` entry and skips duplicate from `Lower` (upper precedence).
- `Open(p)`:
  - Tries `Upper.Open(p)` first.
  - Falls back to `Lower.Open(p)` only on `os.IsNotExist`.

**Dependencies**
- `github.com/tonistiigi/fsutil` (`FS`, `DirEntry` conventions).
- `golang.org/x/sync/errgroup` for cancellation/error propagation.
- Shared key normalization helper from `static.go`.

**Integration role**
- Acts as a lightweight overlay/union layer for static filesystem content in BuildKit vendored code, preserving “upper overrides lower” behavior for both listing and reads.

**Risks / edge cases**
- Merge logic assumes both `Lower.Walk` and `Upper.Walk` produce entries in the same key sort order; unsorted producers can break dedupe/ordering.
- Duplicate resolution is path-key based only; no explicit type/content conflict handling beyond upper-wins.
- Callback errors in merged consumer stop entire walk (intended, but important for callers).

**Study notes**
- Key detail: equality path handling in merge loop (`key1 == key2`) is where lower entry is discarded.
- Cancellation path is driven by shared `ctx`; producers push records then return `context.Cause(ctx)` per callback step.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/staticfs/static.go`

**Purpose**
- Implements an in-memory static `fsutil.FS` (`FS`) backed by `map[string]File`.
- Supports adding fixed file entries, walking them, and opening file content.

**Important symbols / behavior**
- `type File { Stat *types.Stat; Data []byte }`: metadata + bytes.
- `type FS { files map[string]File }`: path-indexed store.
- `Add(p, stat, data)`:
  - Normalizes leading `/`.
  - Mutates `stat` (`Size`, default `Mode`, `Path`) and stores it.
- `Walk(...)`:
  - Filters keys by `strings.HasPrefix(k, target)`.
  - Sorts using `convertPathToKey` (`/` -> `\x00`) so path segments sort correctly.
  - Emits `fsutil.DirEntryInfo` from stored stat.
- `Open(p)`:
  - Exact key lookup; returns `os.ErrNotExist` if absent.
- `convertPathToKey` / `convertKeyToPath`:
  - Reversible key transform used for deterministic ordering and merge compatibility.

**Dependencies**
- `github.com/tonistiigi/fsutil` and `github.com/tonistiigi/fsutil/types`.
- Go `slices.Sort`, `io/fs`, `bytes`, `strings`.

**Integration role**
- Provides a simple static source FS used by higher-level logic (including `MergeFS`) to serve deterministic, in-memory file trees.

**Risks / edge cases**
- `Add` stores/mutates caller-provided `*types.Stat` directly (aliasing risk if reused externally).
- `Walk` prefix filter is raw string prefix; target `"a"` also matches `"ab"` (not strict path-boundary match).
- `Open` does not trim leading `/`, while `Add` does; caller path normalization must be consistent.
- No synthesized directory entries; only explicitly added paths are visible.

**Study notes**
- The `\x00` separator trick is central: it makes lexical sort behave like hierarchical path sort and matches `merge.go`’s merge comparator expectations.

