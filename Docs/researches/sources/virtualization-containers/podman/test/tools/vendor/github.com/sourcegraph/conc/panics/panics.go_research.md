# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/sourcegraph/conc/panics/panics.go

Source group: `group-034983-5d2f1b9f472d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/sourcegraph/conc/panics/panics.go`

**Purpose**
- Provides panic-capture primitives for concurrent execution, preserving panic value and stack context instead of immediately crashing.
- Supports both re-panicking (`Repanic`) and error-style handling (`AsError` / `ErrRecovered`).

**Important symbols / behavior**
- `type Catcher`: stateful panic collector with `atomic.Pointer[Recovered]`.
- `(*Catcher).Try(f)`: runs `f` with `defer` recovery wrapper.
- `(*Catcher).tryRecover()`: `recover()` path; stores only the first panic via `CompareAndSwap(nil, &rp)`.
- `(*Catcher).Recovered()`: returns first captured panic or `nil`.
- `(*Catcher).Repanic()`: rethrows captured panic as `panic(*Recovered)`.
- `NewRecovered(skip, value)`: captures panic value, caller PCs (`runtime.Callers`), and formatted stack (`debug.Stack`).
- `type Recovered`: structured panic payload (`Value`, `Callers`, `Stack`).
- `(*Recovered).AsError()`: adapts to `error` via `ErrRecovered`.
- `type ErrRecovered` + `Unwrap()`: supports error chaining when panic value itself is an `error`.

**Dependencies**
- Stdlib only: `fmt`, `runtime`, `runtime/debug`, `sync/atomic`.
- Uses Go generics-enabled atomic pointer (`atomic.Pointer[Recovered]`), implying modern Go toolchain.

**Integration role**
- Vendored utility in Podman test tooling dependency tree (`sourcegraph/conc`).
- Likely used by higher-level concurrency helpers to prevent worker goroutine panics from being silently lost and to aggregate failure reporting.

**Risks / caveats**
- Only first panic is retained; later panics are dropped.
- `debug.Stack()` allocation/capture is non-trivial overhead on panic path.
- `skip` argument in `NewRecovered` is sensitive; wrong skip misattributes call sites.
- `Recovered` contains goroutine-local stack at recovery point, not a global process snapshot.
- Re-panicking with `*Recovered` changes panic type from original raw value.

**Study notes**
- Design favors deterministic “first failure wins” semantics under concurrency.
- Dual representation (`Callers` + `Stack`) balances machine-readable stack frames and human-readable diagnostics.
- Error interop (`AsError`, `Unwrap`) is useful when integrating panic paths into normal error pipelines.

---

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/sourcegraph/conc/panics/try.go`

**Purpose**
- Convenience wrapper for one-off panic capture without explicitly managing a `Catcher`.

**Important symbols / behavior**
- `Try(f func()) *Recovered`:
  - Instantiates local `Catcher`.
  - Executes `c.Try(f)`.
  - Returns `c.Recovered()`.

**Dependencies**
- Internal dependency on same package types (`Catcher`, `Recovered`).
- No external imports.

**Integration role**
- Simplifies call sites that only need “run and get panic if any” semantics.
- Complements `Catcher` for non-shared/non-multi-goroutine usage.

**Risks / caveats**
- Same semantics as `Catcher`: captures at most one panic per invocation.
- No aggregation across multiple independent `Try` calls unless caller uses shared `Catcher`.

**Study notes**
- API split is intentional: `Try` for simple use, `Catcher` for coordinated concurrent use.

