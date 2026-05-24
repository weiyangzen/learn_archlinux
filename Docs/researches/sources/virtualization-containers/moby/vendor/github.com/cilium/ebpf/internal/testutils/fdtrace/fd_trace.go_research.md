# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/testutils/fdtrace/fd_trace.go

Source group: `group-033065-f53000db9709`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/testutils/fdtrace/fd_trace.go`

**Purpose**
- Implements FD leak tracing primitives for tests: record FD allocation stack traces, clear them on close, and report leaks with origin stacks.

**Important symbols / configuration**
- `foundLeak atomic.Bool`: global leak flag, atomic because GC/finalizers may run concurrently.
- `fds *sync.Map`: global registry `fd -> *runtime.Frames`; only active when initialized (set by `TestMain`).
- `TraceFD(raw, skip)`: records stack for an FD; panics if same FD already tracked (detects logical misuse/reuse bug).
- `ForgetFD(raw)`: removes FD from registry when correctly closed/freed.
- `LeakFD(raw)`: marks FD as leaked and reports once via `LoadAndDelete`.
- `flushFrames()`: drains map and returns frame objects for final reporting.
- Stack helpers:
  - `callersFrames(skip)` captures call stack via `runtime.Callers`.
  - `formatFrames(*runtime.Frames)` consumes and formats frames (important: `runtime.Frames` is single-pass).

**Dependencies**
- Stdlib only: `runtime`, `sync`, `sync/atomic`, `fmt`, `os`, `bytes`.
- Depends on package-global `fds` lifecycle being controlled externally (`main.go`).

**Integration role**
- Intended for instrumentation around FD lifecycle in tests (likely around `sys.FD` wrappers): call `TraceFD` on create, `ForgetFD` on close, `LeakFD` from leak detector/finalizer path.

**Risks / caveats**
- Global mutable state (`fds`, `foundLeak`) is process-wide; not suitable for parallel independent test harnesses without isolation.
- `TraceFD` panic on duplicate key can fail tests hard if FD numbers are reused before `ForgetFD`.
- `callersFrames` passes full backing slice to `runtime.CallersFrames`; includes zero tail entries (usually tolerated, but non-idiomatic).
- `formatFrames` consumes `runtime.Frames`; callers must avoid reusing same frame object after formatting.
- Leak output goes to `stderr`; noisy in large suites.

**Study notes**
- Key design choice: `LoadAndDelete` in `LeakFD` guarantees one-time leak reporting per tracked allocation.
- `skip` parameter allows wrappers to preserve meaningful caller attribution.


### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/testutils/fdtrace/main.go`

**Purpose**
- Provides test entrypoint helper `TestMain` to enable/disable FD tracing around an entire test run and enforce nonzero failure on leaks.

**Important symbols / configuration**
- `testingM` interface (`Run() int`) mirrors `testing.M` shape.
- `TestMain(m testingM)`:
  - initializes global `fds = new(sync.Map)`,
  - runs tests via `m.Run()`,
  - drains remaining tracked FDs with `flushFrames()` and reports each via `onLeakFD`,
  - forces exit code `99` if any leak was observed (`foundLeak`),
  - terminates with `os.Exit(ret)` (non-returning).

**Dependencies**
- Stdlib: `os`, `sync`.
- Uses functions/state from sibling file: `flushFrames`, `onLeakFD`, `foundLeak`, `fds`.

**Integration role**
- Meant to be called from package-level `TestMain` in test binaries to turn FD tracking into an automated CI gate.

**Risks / caveats**
- Hard-coded leak exit code (`99`) may conflict with external tooling assumptions.
- Global state is not reset after use (acceptable due to `os.Exit`, but relevant if reused in unusual harnesses).
- Leak detection is only active if tests are run through this `TestMain`.

**Study notes**
- This is a minimal harness pattern: activation by global map allocation + post-run drain + fail-fast exit semantics.
- Leakage observed either eagerly (`LeakFD`) or at shutdown (`flushFrames`) both map to the same `foundLeak` signal.

