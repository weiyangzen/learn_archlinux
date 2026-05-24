# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go

Source group: `group-028945-0f210b2c2f2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/README.md`
- **Purpose**: Documents `pwalkdir` as a parallel wrapper around `filepath.WalkDir` for faster directory traversal when callback work is non-trivial.
- **Key behavior/config**:
  - Default concurrency is `2 * runtime.NumCPU()`.
  - `WalkN` allows explicit concurrency control.
  - Order is explicitly non-deterministic.
- **Error model (important constraint)**:
  - `fs.SkipDir` not supported.
  - Non-root `ErrNotExist` from traversal is ignored (race-with-delete tolerance).
  - First observed error wins; later errors are dropped.
  - Processing is described as stopping on first callback error.
- **Performance notes**:
  - Can be slower than stdlib when callback is near-noop.
  - Typically faster when callback does meaningful work; benchmark guidance included.
- **Integration role**: Serves as contract/usage guidance for vendored consumers (here, containerd’s vendored SELinux utilities) deciding between standard walk vs parallel walk semantics.
- **Risks/doc issues**:
  - Non-deterministic ordering can break consumers assuming stable walk order.
  - “Primitive” error handling limits compatibility with code expecting full `WalkDir` semantics.
  - The `pwalk` comparison link appears inconsistent (points to `pwalkdir` path), worth verifying.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go`
- **Purpose**: Implements `Walk`/`WalkN` to traverse with `filepath.WalkDir` while dispatching callbacks concurrently via goroutines.
- **Important symbols/configuration**:
  - `Walk(root, walkFn)` uses `runtime.NumCPU()*2`.
  - `WalkN(root, walkFn, num)` validates `num > 0`.
  - `files chan *walkArgs` buffered at `2*num` to queue discovered entries.
  - `errCh chan error` (size 1) captures one callback error (drop-rest behavior).
  - `walkArgs{path, entry}` carries callback arguments.
  - Build tag `go1.16` ties implementation to `WalkDir` availability.
- **Dependency surface**:
  - `path/filepath` for traversal.
  - `io/fs` for `WalkDirFunc`, `DirEntry`, `ErrNotExist`.
  - `runtime` for CPU-based default parallelism.
  - `sync.WaitGroup` for walker/worker lifecycle coordination.
- **Integration role**:
  - Utility layer for higher-level SELinux code that must scan large trees and parallelize per-entry work.
  - Encapsulates a specific policy: tolerate transient file disappearance (`ErrNotExist`) for non-root paths.
- **Behavioral caveats/risks in implementation**:
  - Root callback is deferred and executed last (only when no prior error), unlike stdlib’s root-first callback pattern.
  - No `err` passed into `walkFn`; callback cannot react to traversal-side errors.
  - On first callback error, traversal closes queue and returns one error, but buffered items may still be processed by workers before exit (not a strict immediate-stop boundary).
  - Error fan-in is lossy by design (only one propagated), which can hide multi-failure scenarios.
- **Study notes**:
  - Verify call sites do not rely on deterministic order, `SkipDir`, or root-first invocation.
  - Check whether consumers need complete error aggregation vs first-error semantics.
  - Benchmark with realistic callback cost and tuned `WalkN(..., num)` before adopting defaults.

