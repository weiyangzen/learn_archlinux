# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go

Source group: `group-035435-fdfcd189bf9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/README.md`

- **Purpose**
  - Documents `pwalkdir` as a parallel wrapper around `filepath.WalkDir` for faster directory traversal when callback work is non-trivial.
  - Positions it as a Go 1.16+ successor to older `pwalk` behavior.

- **Important behavior/config**
  - Default concurrency: `2 * runtime.NumCPU()`.
  - Tunable via `WalkN(..., num)`.
  - Explicit caveats: nondeterministic callback order, no `fs.SkipDir`, simplified error propagation, only one callback error returned.

- **Dependencies/assumptions**
  - Depends on Go `filepath.WalkDir` semantics (including reduced `stat(2)` calls versus older walking APIs).
  - Assumes callers tolerate reordered processing and reduced control-flow features.

- **Integration role**
  - Serves as contract/spec for vendored callers in Podman/SELinux code: performance-first traversal with weaker determinism/error semantics than stdlib.

- **Risks called out**
  - Ordering-sensitive callers can break.
  - Multi-error scenarios lose information.
  - Feature parity with stdlib walker is intentionally incomplete.

- **Study notes**
  - Benchmark claims are workload-dependent: “empty callback” can be slower; real work often faster.
  - Treat this README as required reading before replacing `filepath.WalkDir` directly in sensitive paths.

---

### `sources/virtualization-containers/podman/vendor/github.com/opencontainers/selinux/pkg/pwalkdir/pwalkdir.go`

- **Purpose**
  - Implements concurrent directory walking API:
    - `Walk(root, walkFn)` with default parallelism.
    - `WalkN(root, walkFn, num)` with explicit worker count.

- **Important symbols/configuration**
  - `Walk`: `WalkN(..., runtime.NumCPU()*2)`.
  - `WalkN` validation: `num < 1` returns formatted error.
  - Channels:
    - `files chan *walkArgs` buffered to `2*num` for work queue.
    - `errCh chan error` buffered `1` for first callback error.
  - `walkArgs`: `{path string, entry fs.DirEntry}`.
  - Root handling is special: root entry is captured during traversal and callback is invoked separately after workers finish.

- **Dependencies**
  - Standard libs: `filepath`, `io/fs`, `runtime`, `sync`, `errors`, `fmt`.
  - Relies on `filepath.WalkDir` traversal and `fs.ErrNotExist` classification.

- **Integration role**
  - Utility package for higher-level SELinux/Podman components that need fast tree scans with concurrent per-entry work.
  - Intended drop-in shape for `fs.WalkDirFunc`, but behavior differs materially from stdlib.

- **Risks / edge cases**
  - **Possible lost callback errors**: worker errors are only consumed by traversal loop; if traversal ends before reading `errCh`, function can return `nil` (or only root callback error) despite worker failures.
  - **Root callback order differs**: root is processed last, not first; this can violate assumptions in pre-order/state-initializing logic.
  - **Root detection fragility**: uses `len(p) == rootLen` instead of path equality; trailing slash/cleaning differences can misclassify root.
  - **Reduced control semantics**: always passes `nil` error to `walkFn`; no `SkipDir`.
  - **Nondeterministic execution**: callback side effects must be thread-safe and order-independent.

- **Study notes**
  - Concurrency model: single producer (`WalkDir`) + fixed worker pool; early-stop is best-effort, not strict cancellation.
  - Worth validating with tests for:
    - trailing-slash root inputs,
    - late worker error propagation,
    - ordering-sensitive callbacks,
    - high `num` contention behavior.

