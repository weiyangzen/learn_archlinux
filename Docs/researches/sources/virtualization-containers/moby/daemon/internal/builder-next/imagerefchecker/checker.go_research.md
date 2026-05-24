# Research: sources/virtualization-containers/moby/daemon/internal/builder-next/imagerefchecker/checker.go

Source group: `group-032440-0c278a1257c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/internal/builder-next/imagerefchecker/checker.go`

### Purpose
Implements an image-reference existence checker used by BuildKit cache GC integration. It answers: “does this layer key correspond to a layer chain currently referenced by any image in Docker’s image store?”

### Important symbols / configuration
- `LayerGetter` interface  
  - Abstraction over layer/snapshot lookup: `GetLayer(string) (layer.Layer, error)`.
- `Opt`  
  - Injected dependencies: `LayerGetter`, `ImageStore`.
- `New(opt Opt) cache.ExternalRefCheckerFunc`  
  - Factory returning a `cache.ExternalRefChecker`.
- `checker`  
  - Core implementation with:
    - `once sync.Once` for lazy one-time index build,
    - `layers lchain` for reference chain index,
    - `cache map[string]bool` memoizing per-layer-key lookups.
- `lchain` (`map[layer.DiffID]lchain`)  
  - Trie-like structure storing all image `RootFS.DiffIDs` chains.
  - `add([]DiffID)` inserts a chain.
  - `has([]DiffID)` checks whether a chain prefix/path exists fully.
- `Exists(key string, chain []digest.Digest) bool`  
  - Main query method; notably ignores `chain` parameter.
- `diffIDs(layer.Layer)`  
  - Reconstructs full parent→child `DiffID` chain recursively from a layer object.

### Dependencies
- `github.com/moby/buildkit/cache`: checker interface/factory types.
- `github.com/moby/moby/v2/daemon/internal/image`: image store access (`Map()`).
- `github.com/moby/moby/v2/daemon/internal/layer`: layer graph primitives (`Layer`, `DiffID`, `Parent()`).
- `sync.Once`: lazy initialization guard.
- `github.com/opencontainers/go-digest`: required by interface signature (`chain` arg).

### Integration role
Bridges Docker daemon image metadata and BuildKit cache GC external-reference checks:
1. On first use, indexes all image rootfs diffID chains from `ImageStore`.
2. For each queried layer `key`, resolves concrete layer via `LayerGetter`.
3. Reconstructs its diffID chain and tests membership in indexed image chains.
4. Caches boolean result per key for faster repeat checks.

### Risks / caveats
- Potential concurrency issue: `cache map[string]bool` is read/written without locking; concurrent `Exists` calls could race.
- `chain []digest.Digest` is unused; could indicate interface mismatch, missed optimization, or stale parameter usage.
- `diffIDs` recursion may be deep for long layer chains (stack growth risk, though usually bounded).
- Index built once from `ImageStore.Map()` and never refreshed; may become stale if image set mutates after init.
- Cache key is `key` only; correctness assumes stable key→layer mapping across checker lifetime.

### Study notes
- `lchain` is effectively a prefix tree over diffID sequences; this avoids flattening to joined strings and supports exact chain checks.
- Existence semantics are chain-based (full ancestry) rather than single diffID presence.
- Investigate caller concurrency guarantees for `cache.ExternalRefChecker.Exists` to confirm whether explicit locking is required.

