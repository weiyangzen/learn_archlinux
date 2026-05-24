# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go

Source group: `group-037127-1b373fef003f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/README.md`

- Purpose: Documents `pwalkdir` as a parallel wrapper around `filepath.WalkDir`, designed to improve throughput by running `WalkDirFunc` callbacks concurrently.
- Important symbols/configuration: Default concurrency is `2*runtime.NumCPU()`; tunable via `WalkN`. States behavior differences vs stdlib: non-deterministic callback order and reduced/primitive error semantics.
- Dependencies: Conceptually depends on Go `filepath.WalkDir` (Go 1.16+) and goroutine-based concurrency.
- Integration role: Sets expectations for vendored consumers in `runc`/SELinux code paths, especially around performance tradeoffs and behavioral differences from stdlib traversal.
- Risks: Explicitly calls out incompatibilities (`fs.SkipDir` unsupported, only one error propagated, some `ErrNotExist` ignored). Benchmarks note it can be slower for trivial callbacks, so misuse can regress performance.
- Study notes: README has minor wording/link inconsistencies worth noticing during maintenance (e.g., `WalkDirN(...,1)` mention while API is `WalkN`, and the `pwalk` link text vs target).

## `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go`

- Purpose: Implements parallel directory walking (`Walk`, `WalkN`) by splitting traversal from callback execution, enabling concurrent processing of non-root entries.
- Important symbols/configuration:  
  - `Walk(root, walkFn)` delegates to `WalkN(..., runtime.NumCPU()*2)`.  
  - `WalkN(root, walkFn, num)` validates `num >= 1`, creates `files` queue (`2*num` buffer), and `errCh` (`1` slot, first-error wins).  
  - `walkArgs` carries `path` and `fs.DirEntry`.  
  - Root entry is deferred and processed once at the end (`walkFn(rootEntry...)`) if no traversal error occurred.
- Dependencies: Uses `errors`, `fmt`, `io/fs`, `path/filepath`, `runtime`, `sync`; core traversal is `filepath.WalkDir`.
- Integration role: Provides a higher-throughput filesystem walk primitive for vendored SELinux-related code where callback work is non-trivial and parallelizable.
- Risks:  
  - Behavior intentionally diverges from stdlib (`SkipDir` semantics absent, non-deterministic order, suppressed secondary errors).  
  - Traversal stops on first observed callback error; remaining work is dropped.  
  - Uses integer `range` (`for range num`), which ties compatibility to newer Go toolchains.  
  - Ignores non-root `fs.ErrNotExist` races by design; good for churny trees, but can hide disappearing-path events.
- Study notes: Concurrency model is “single walker + worker pool,” with backpressure via channel buffering. Error propagation prioritizes fast fail and minimal coordination overhead over full error accounting.

