# Research: sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go

Source group: `group-037379-826dd898d944`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/README.md`

### Purpose
Documents `pwalkdir` as a parallel wrapper around `filepath.WalkDir` to speed directory traversal by running `WalkDirFunc` callbacks concurrently.

### Important symbols / configuration
- `Walk`: default concurrency is `2 * runtime.NumCPU()`.
- `WalkN`: caller-controlled concurrency (`num` workers).
- Behavioral caveats called out explicitly:
  - Non-deterministic callback order.
  - `fs.SkipDir` unsupported.
  - Limited error propagation (first observed error wins; others can be dropped).
  - `ErrNotExist` during traversal is ignored except at root.
- Performance guidance:
  - Can be slower for trivial callbacks.
  - Usually faster when callback does real work; depends on parallelism level.

### Dependencies
- Conceptual dependency on Go `filepath.WalkDir` (Go 1.16+ API).

### Integration role
- Serves as the contract/expectation doc for consumers in vendored `opencontainers/selinux` code.
- Helps callers decide when parallel traversal is safe (order-insensitive, simple error model).

### Risks
- Users expecting `filepath.WalkDir` semantics may break on ordering and `SkipDir` behavior.
- Error semantics are intentionally lossy; multi-error scenarios are not preserved.
- Performance is workload-sensitive; over-parallelization may regress simple walks.

### Study notes
- README clearly positions this as a throughput tradeoff utility, not a strict semantic drop-in.
- Mentions sibling `pwalk` and why `WalkDir`-based variant can be faster (avoids stat per entry).


## `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go`

### Purpose
Implements concurrent filesystem walking (`Walk`, `WalkN`) using one producer (`filepath.WalkDir`) plus worker goroutines that execute user callback `fs.WalkDirFunc`.

### Important symbols / configuration
- `Walk(root, walkFn)`: convenience wrapper using `runtime.NumCPU()*2`.
- `WalkN(root, walkFn, num)`:
  - Validates `num >= 1`.
  - `files` channel buffered at `2*num` for traversal queue.
  - `errCh` buffered at 1 to capture one callback error.
  - Producer goroutine:
    - Calls `filepath.WalkDir`.
    - Ignores non-root `fs.ErrNotExist`.
    - Enqueues non-root entries.
  - Worker goroutines (`num`):
    - Consume `files`, run `walkFn(path, entry, nil)`.
    - Try non-blocking send to `errCh` on callback error.
- `walkArgs`: internal `(path, entry)` container.

### Dependencies
- Standard library only: `errors`, `fmt`, `io/fs`, `path/filepath`, `runtime`, `sync`.

### Integration role
- Low-level utility for higher-level SELinux/container tooling that needs faster tree scans.
- Vendored in `skopeo`, so behavior is pinned to this snapshot and may diverge from upstream fixes.

### Risks
- Callback error propagation race: if workers report to `errCh` after producer is done reading it, those errors may never become return value.
- Root callback runs separately at end (`walkFn(rootEntry...)`), which differs from normal `WalkDir` visitation timing.
- Ordering is inherently nondeterministic; order-dependent callers will misbehave.
- `for range num` requires newer Go semantics (integer range); potential toolchain compatibility concern for older Go versions.

### Study notes
- Design favors throughput and early-stop signaling but keeps a deliberately simplified error model.
- ENOENT-ignore logic is an explicit mitigation for concurrent file deletion during walks.
- Worth checking upstream history for fixes around late worker errors and root-callback ordering semantics.

