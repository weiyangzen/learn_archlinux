# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go

Source group: `group-033874-b9fc80bf9686`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/README.md`
- Purpose: Documents `pwalkdir`, a parallel wrapper around `filepath.WalkDir` intended to improve traversal throughput when callback work is non-trivial.
- Important symbols/configuration: `Walk` defaults to `2*runtime.NumCPU()` callback goroutines; `WalkN` allows explicit concurrency.
- Dependencies: Conceptually depends on Go `filepath.WalkDir` semantics and `fs.WalkDirFunc` callback contract, but intentionally narrows behavior.
- Integration role: Serves as the behavioral contract for vendored consumers in Moby/OpenContainers SELinux code that choose parallel traversal over strict `filepath.WalkDir` semantics.
- Risks/caveats (explicitly documented): non-deterministic callback order; `fs.SkipDir` unsupported; partial error model (first surfaced error wins, others dropped); `ErrNotExist` ignored for non-root paths; can be slower for no-op callbacks.
- Study notes: Benchmark claims are workload-dependent; safe adoption requires checking callers for ordering assumptions, `SkipDir` usage, and expectations around full error aggregation.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go`
- Purpose: Implements `Walk` and `WalkN` by decoupling directory enumeration (`filepath.WalkDir`) from callback execution via a worker pool.
- Important symbols/configuration:
  - `Walk(root, walkFn)` delegates to `WalkN(..., runtime.NumCPU()*2)`.
  - `WalkN(root, walkFn, num)` validates `num > 0`, creates `files` queue (`2*num` buffer), and `errCh` (size 1) to keep first callback error.
  - `rootEntry` is captured during traversal and callback-invoked after workers finish.
  - `walkArgs` struct carries `path` + `fs.DirEntry`.
- Dependencies: `errors`, `fmt`, `io/fs`, `path/filepath`, `runtime`, `sync` (standard library only).
- Integration role: Core runtime behavior behind README promises; vendored helper likely reused anywhere SELinux/Moby code needs high-volume filesystem walking with concurrent per-entry processing.
- Risks:
  - Behavioral deviation from `filepath.WalkDir`: callback never receives non-nil `err`; `SkipDir` cannot influence traversal.
  - Root callback timing differs (processed at end), which can break callers assuming root-first traversal behavior.
  - Error stop is best-effort: already queued items may still execute; only one callback error is retained.
  - Language/version coupling: `for range num` requires newer Go syntax support.
  - Concurrent callback execution requires caller-side thread safety.
- Study notes: Verify all call sites tolerate root-last and unordered execution; audit for hidden reliance on `SkipDir`/error-propagation semantics; test with realistic callback cost and with concurrent file deletions (`ErrNotExist` path).

