# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/errdefs/file.go

Source group: `group-033618-42fd1acfba4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/errdefs/exec.go`

**Purpose**
- Defines `ExecError`, an error wrapper for failures during LLB op execution that also tracks referenced `solver.Result` objects (`Inputs`, `Mounts`) for lifecycle management.

**Important symbols / configuration**
- `type ExecError struct { error; Inputs; Mounts; OwnerBorrowed }`
  - `OwnerBorrowed` acts as a one-way ownership flag to prevent double-release.
- `Unwrap()`: enables standard Go error unwrapping.
- `EachRef(fn)`: iterates unique non-nil results across `Inputs` and `Mounts`, deduplicated via `map[solver.Result]struct{}`.
- `Release()`: releases tracked refs unless ownership already transferred (`OwnerBorrowed == true`), then marks borrowed.
- `WithExecError(...)` / `WithExecErrorWithContext(...)`:
  - wraps non-nil errors;
  - installs a `runtime.SetFinalizer` leak guard that logs warning and releases refs if caller forgot to release.

**Dependencies**
- `github.com/moby/buildkit/solver` for `solver.Result` and `Release`.
- `github.com/moby/buildkit/util/bklog` for leak warning logs.
- Go stdlib: `context`, `runtime`.

**Integration role**
- Bridges error propagation with resource cleanup semantics in BuildKit’s solver path.
- Lets upstream code return one error value while still carrying references that must be released, and provides a fallback finalizer-based leak cleanup path.

**Risks / caveats**
- Finalizers are nondeterministic; leak cleanup timing is GC-dependent.
- Finalizer uses captured `ctx`; if context is canceled, logging behavior depends on logger implementation.
- `Release()` ignores `r.Release(...)` return values (always returns `nil` from callback), so per-ref release failures are not surfaced.
- `EachRef` dedupe relies on `solver.Result` comparability/identity semantics.

**Study notes**
- Check call sites to confirm explicit `Release()` is preferred and finalizer is only safety net.
- Verify whether `OwnerBorrowed` is set by consumers when transferring ownership to avoid premature or duplicate release.
- Compare with other BuildKit error wrappers for consistent ownership conventions.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/errdefs/file.go`

**Purpose**
- Defines `FileActionError`, an error wrapper for failures in file operations (`fileop`) with action index metadata.

**Important symbols / configuration**
- `type FileActionError struct { error; Index int }`
- `Unwrap()`: supports Go error chain behavior.
- `ToSubject() serrdefs.IsSolve_Subject`:
  - converts error metadata into solver errdefs subject (`Solve_File` with `FileAction.Index`).
- `WithFileActionError(err, idx)`: nil-safe wrapper constructor.

**Dependencies**
- `github.com/moby/buildkit/solver/errdefs` (aliased `serrdefs`) for structured solve-subject types.

**Integration role**
- Adds operation-index context to fileop errors so higher layers can map failures to a specific file action and emit structured diagnostics/protobuf-like subjects.

**Risks / caveats**
- Index correctness depends entirely on caller-provided `idx`.
- No bounds/validity checks on `Index`; invalid indices can propagate into diagnostics.
- Wrapper only enriches metadata; no additional cleanup or retry semantics.

**Study notes**
- Trace where `ToSubject()` is consumed (likely solver error reporting/status serialization) to confirm how file action index appears in UX/logs.
- Check whether callers uniformly wrap fileop errors; missing wrappers would reduce observability granularity.

