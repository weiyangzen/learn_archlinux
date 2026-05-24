# Research: sources/virtualization-containers/moby/vendor/go.uber.org/zap/internal/exit/exit.go

Source group: `group-034225-f6929b072f4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.uber.org/zap/internal/exit/exit.go`

### Purpose
Provides an internal indirection layer around `os.Exit` so production code can terminate normally, while tests can safely observe and assert exit behavior without killing the test process.

### Important symbols / configuration
- `var _exit = os.Exit`
  - Package-level function pointer used as the switch point between real exit and test fake.
- `func With(code int)`
  - Unified call site for process termination (`_exit(code)`).
- `type StubbedExit`
  - Test spy/fake state:
    - `Exited bool`: whether exit was invoked.
    - `Code int`: captured exit code.
    - `prev func(code int)`: previous `_exit` for restoration.
- `func Stub() *StubbedExit`
  - Replaces `_exit` with `(*StubbedExit).exit`, returns handle for assertions and restore.
- `func WithStub(f func()) *StubbedExit`
  - Scoped helper: stub, run callback, auto-unstub via `defer`.
- `func (se *StubbedExit) Unstub()`
  - Restores prior exit function.
- `func (se *StubbedExit) exit(code int)`
  - Fake implementation that records state only.

### Dependencies
- Direct: Go standard library `os`.
- No external runtime dependencies; vendored under zap internal package.

### Integration role
Used by zap internals (or related vendored code) wherever fatal paths need `os.Exit`. Test code can wrap execution with `WithStub` or `Stub`/`Unstub` to verify crash intent and exit code deterministically.

### Risks / caveats
- Global mutable state (`_exit`) is process-wide and not concurrency-safe.
- Parallel tests can interfere if multiple tests stub simultaneously.
- Missing `Unstub` in manual flows can leak stub state across tests.
- Nested stubs rely on `prev` chain; incorrect restore ordering can cause subtle contamination.

### Study notes
- This is a classic “function variable seam” pattern for hard-to-test process control calls.
- `WithStub` is the safest API for most tests due to scoped restore with `defer`.
- If used in concurrent contexts, tests should avoid parallelization or add synchronization.

