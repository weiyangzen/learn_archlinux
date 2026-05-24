# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go

Source group: `group-027806-4240568450b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/README.md`

**Purpose**
- Describes `pwalkdir` as a parallel wrapper around `filepath.WalkDir` for faster directory traversal when callback work is non-trivial.

**Important symbols/configuration**
- Default concurrency: `2 * runtime.NumCPU()`.
- Tunable concurrency via `WalkN(..., num)`.
- Positioning vs `pwalk`: uses `filepath.WalkDir` (Go 1.16+) to avoid per-entry `stat(2)` overhead.

**Dependencies**
- Conceptually depends on Go `filepath.WalkDir`, goroutines, and `fs.WalkDirFunc` behavior.

**Integration role**
- Serves as contract/behavior doc for downstream callers in vendored `opencontainers/selinux` code.
- Sets expectations for non-deterministic callback order and reduced error semantics.

**Risks / caveats called out**
- Callback order is non-deterministic.
- `fs.SkipDir` unsupported.
- `ErrNotExist` generally ignored except at root.
- First observed callback error wins; other callback errors may be dropped.
- Can be slower than stdlib for trivial callbacks.

**Study notes**
- Treat this as an optimization helper, not a drop-in semantic equivalent of `filepath.WalkDir`.
- Most important consumer decision: whether callback logic depends on ordering or `SkipDir` behavior.

---

## `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go`

**Purpose**
- Implements parallel traversal API:
  - `Walk(root, walkFn)` with default worker count.
  - `WalkN(root, walkFn, num)` with explicit concurrency.

**Important symbols/configuration**
- `Walk`: delegates to `WalkN` using `runtime.NumCPU()*2`.
- `WalkN`:
  - Validates `num >= 1`.
  - Work queue: `files chan *walkArgs` sized `2*num`.
  - Error channel: `errCh chan error` size `1` (first error capture).
  - Starts one goroutine running `filepath.WalkDir`.
  - Starts `num` worker goroutines calling `walkFn(path, entry, nil)`.
- `walkArgs`: `{path string, entry fs.DirEntry}`.

**Dependencies**
- Standard libs: `errors`, `fmt`, `io/fs`, `path/filepath`, `runtime`, `sync`.
- Relies on `filepath.WalkDir` traversal and `fs.ErrNotExist` classification.

**Integration role**
- Provides concurrent fan-out of file callbacks for any vendored consumer that needs faster tree processing.
- Preserves only a subset of stdlib walk semantics and intentionally prioritizes throughput over determinism.

**Risks / behavioral edges**
- Root callback is deferred until after worker processing, unlike stdlib’s root-first call order.
- No `fs.SkipDir` pathway because callback `err` is always passed as `nil` and worker errors short-circuit globally.
- Error propagation is lossy by design (only one callback error returned).
- Root detection uses `len(p) == len(root)` rather than direct path equality; unusual root formatting could be fragile.
- Cancellation is cooperative and best-effort; some items may still queue/run after first callback error before stop is observed.
- Uses `for range num` worker spawn syntax, which requires newer Go syntax support in toolchain.

**Study notes**
- If callers need pruning, deterministic order, or full `WalkDir` error semantics, this package is a mismatch.
- Best fit: independent per-entry work where parallelism outweighs strict traversal semantics.

