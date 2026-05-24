# Research: sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/testutils/fdtrace/fd_trace.go

Source group: `group-037085-e0a7f245226e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/testutils/fdtrace/fd_trace.go`

**Purpose**
- Implements a lightweight FD tracing registry for tests.
- Records stack traces at FD creation and reports leaked FDs with allocation stack.

**Important symbols / configuration**
- `foundLeak atomic.Bool`: global leak flag; atomic because GC finalizers may run concurrently.
- `fds *sync.Map`: global registry `map[int]*runtime.Frames` (FD number -> captured stack).
- `TraceFD(raw, skip)`: registers FD + caller stack; panics if FD already registered.
- `ForgetFD(raw)`: removes FD from registry when properly closed.
- `LeakFD(raw)`: marks FD as leaked; `LoadAndDelete` ensures one-time reporting.
- `flushFrames()`: drains `fds` and returns collected `*runtime.Frames` for end-of-test checks.
- `callersFrames(skip)`: captures call stack via `runtime.Callers`.
- `formatFrames(fs)`: one-shot unwind/format of `runtime.Frames`.

**Dependencies**
- Standard library only: `runtime`, `sync`, `sync/atomic`, `fmt`, `os`, `bytes`.
- Relies on Go runtime stack APIs and `sync.Map` concurrency semantics.

**Integration role**
- Core runtime for the package’s test leak-detection flow.
- Intended to be called by FD wrapper/finalizer instrumentation in tests; paired with package-level `TestMain` in `main.go`.

**Risks / caveats**
- Global mutable state (`fds`, `foundLeak`) is process-wide; unsuitable for multiple independent tracing sessions.
- `runtime.Frames` is consumable once; code handles this, but reusing frames elsewhere would break reporting.
- `TraceFD` panics on duplicate FD registration; can fail tests hard if instrumentation/order is wrong.
- `callersFrames` uses fixed depth buffer (`32` PCs); deep stacks are truncated.

**Study notes**
- Key behavior: leak reporting is side-effectful (`stderr`) and exit-code-based (set elsewhere).
- `skip` parameter is important to get meaningful stack top (hide helper frames).
- `LoadAndDelete` pattern is central to “report at most once” correctness.

---

### FILE: `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/testutils/fdtrace/main.go`

**Purpose**
- Provides a `TestMain` helper that runs tests with FD leak tracing enabled and enforces failure on leaks.

**Important symbols / configuration**
- `type testingM interface { Run() int }`: minimal abstraction matching `testing.M`.
- `TestMain(m testingM)`:
  - Initializes global `fds`.
  - Executes test suite (`m.Run()`).
  - Drains any remaining tracked FDs (`flushFrames`) and reports each leak.
  - If any leak observed (`foundLeak`), overrides return code to `99`.
  - Calls `os.Exit(ret)` unconditionally.

**Dependencies**
- Standard library: `os`, `sync`.
- Internal coupling to `fd_trace.go` globals/functions (`fds`, `flushFrames`, `onLeakFD`, `foundLeak`).

**Integration role**
- Entry point to activate the tracer in package tests.
- Converts leak detection into deterministic CI/test failure semantics via non-zero special exit code.

**Risks / caveats**
- Hard `os.Exit` means deferred cleanup in caller `TestMain` wrapper won’t run after this call.
- Exit code `99` is custom; external tooling must tolerate/interpret it.
- Requires correct use pattern (tests must route through this `TestMain` for full leak detection).

**Study notes**
- This file is policy/control; `fd_trace.go` is mechanism.
- Leak detection covers both explicit `LeakFD` paths and any leftover tracked FDs at suite end.

