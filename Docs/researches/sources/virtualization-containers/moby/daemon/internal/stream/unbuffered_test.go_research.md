# Research: sources/virtualization-containers/moby/daemon/internal/stream/unbuffered_test.go

Source group: `group-032494-d102376e943f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/internal/stream/attach.go`
- **Purpose:** Implements client attach/detach plumbing between external client stdio and container stream pipes (`stdin`, `stdout`, `stderr`), including cancellation-safe shutdown behavior.
- **Important symbols/configuration:** `AttachConfig` controls stream selection (`UseStdin/UseStdout/UseStderr`), TTY detach behavior (`TTY`, `DetachKeys`, default `ctrl-p,ctrl-q`), and stdin-close policy (`CloseStdin`).
- **Core flow:** `AttachStreams()` binds `AttachConfig` to `Config` pipes; `CopyStreams()` launches concurrent copy loops with `errgroup`; `copyEscapable()` wraps stdin with `term.NewEscapeProxy` when TTY detach keys are enabled.
- **Dependencies:** `golang.org/x/sync/errgroup` for goroutine coordination, `pools.Copy` for buffered copy, `containerd/log` for diagnostics, `term` for detach-key escape handling.
- **Integration role:** This is the runtime attach bridge used after container stream pipes are created in `streams.go`; it is the boundary where client session lifecycle meets daemon stream lifecycle.
- **Risks:** Multiple goroutines close shared pipes/readers; behavior is intentional but fragile if future changes alter close ordering. `io.ErrClosedPipe` is normalized to success, which can hide unexpected early closures. TTY detach semantics rely on key sequence correctness.
- **Study notes:** Pay attention to ctx-cancel branch: it force-closes container and client pipes to unblock `io.Copy`, preventing deadlock when client stdin remains open after container exit.

## `sources/virtualization-containers/moby/daemon/internal/stream/attach_test.go`
- **Purpose:** Regression tests for goroutine-exit behavior when attach streams are idle (no I/O) across stdin/stdout/stderr combinations.
- **Important symbols/configuration:** `testStreamCopy()` constructs `AttachConfig`, wires with `NewConfig().AttachStreams()`, runs `CopyStreams()` under cancellable context.
- **Dependencies:** `io.Pipe` to emulate blocking streams, `gotest.tools/v3/assert` for assertions, `time.After` timeout guard.
- **Integration role:** Validates the cancellation/unblock strategy in `attach.go` (especially closing stdin and stream pipes to ensure `group.Wait()` returns).
- **Risks:** Tests assert cancellation exit but do not deeply validate data correctness or race conditions under heavy concurrent writes; coverage is lifecycle-focused.
- **Study notes:** The two-phase check (immediate non-blocking read, then cancel and expect `context.Canceled`) is key to verifying no stuck goroutines.

## `sources/virtualization-containers/moby/daemon/internal/stream/streams.go`
- **Purpose:** Defines stream manager `Config` that owns stdin/stdout/stderr wiring, fan-out readers, copy-to-runtime IO, and shutdown/wait lifecycle.
- **Important symbols/configuration:** `Config` fields (`stdout/stderr` broadcasters, `stdin/stdinPipe`, `dio`, `closed` atomic flag); constructors `NewInputPipes()` vs `NewNopInputPipe()`; `CloseStreams()`, `CopyToPipe()`, `Wait(ctx)`.
- **Dependencies:** `containerd/cio.DirectIO` for runtime IO endpoints, internal `bytespipe` for per-reader pipes, `pools.Copy` for transport, `containerd/log` for error reporting.
- **Integration role:** Acts as central stream hub: container runtime writes into `Config.Stdout()/Stderr()`, attach clients subscribe via `StdoutPipe()/StderrPipe()`, and stdin feeds runtime via `Stdin()` to `iop.Stdin`.
- **Risks:** `StdoutPipe`/`StderrPipe` are explicitly unbuffered and can block producer streams if consumers stall. Uses `sync.WaitGroup.Go` pattern, tying compatibility to newer Go toolchains. Error handling suppresses logs when `closed` is set, which can obscure late shutdown failures.
- **Study notes:** `Wait(ctx)` is forceful on timeout (`dio.Cancel()`, `Wait()`, `Close()`), making context deadlines part of stream cleanup correctness, not just caller convenience.

## `sources/virtualization-containers/moby/daemon/internal/stream/unbuffered.go`
- **Purpose:** Minimal broadcaster that writes one payload to many `io.WriteCloser` subscribers and evicts failed/short writers.
- **Important symbols/configuration:** `unbuffered.writers` slice guarded by mutex; `Add()`, `Write()`, `Clean()`.
- **Dependencies:** Only stdlib (`io`, `sync`).
- **Integration role:** Backing fan-out primitive for `Config.stdout` and `Config.stderr`; each `StdoutPipe()/StderrPipe()` registers a writer sink.
- **Risks:** `Write()` always returns `len(p), nil` even when all downstream writers fail, so loss is silent to upstream caller. Broadcaster is synchronous; one slow writer delays all writers.
- **Study notes:** Eviction logic handles multiple failures in one pass by index-adjusted removal (`i-n`), which is subtle but intentional.

## `sources/virtualization-containers/moby/daemon/internal/stream/unbuffered_test.go`
- **Purpose:** Verifies fan-out, late-subscriber behavior, failure eviction semantics, race-safety signal, and benchmark characteristics for `unbuffered`.
- **Important symbols/configuration:** `dummyWriter` with fail toggle; `TestUnbuffered` checks sequential scenarios; `TestRaceUnbuffered` is meaningful with `-race`; `BenchmarkUnbuffered` stresses repeated fan-out writes and cleanup.
- **Dependencies:** stdlib testing stack (`testing`, `bytes`, `strings`, `errors`).
- **Integration role:** Protects the broadcaster used by stream manager, especially correctness when outputs fail mid-stream.
- **Risks:** Race test is lightweight and not deterministic without race detector; benchmark setup repeatedly appends writers and may mostly measure lock/contention + cleanup behavior rather than real container IO patterns.
- **Study notes:** Tests encode a key design choice: failed writers are permanently dropped, prioritizing forward progress for remaining consumers over strict delivery guarantees.

