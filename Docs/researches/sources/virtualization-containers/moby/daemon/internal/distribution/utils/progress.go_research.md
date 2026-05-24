# Research: sources/virtualization-containers/moby/daemon/internal/distribution/utils/progress.go

Source group: `group-032450-7a5fe8fe1257`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/distribution/utils/progress.go`

**Purpose**
- Provides `WriteDistributionProgress`, a small adapter that consumes daemon-side progress events (`<-chan progress.Progress`) and writes them to a client-facing JSON progress stream.
- Handles client disconnect behavior while ensuring channel drain to prevent producer deadlock.

**Important symbols / configuration**
- `WriteDistributionProgress(cancelFunc func(), outStream io.Writer, progressChan <-chan progress.Progress)`
  - `cancelFunc`: invoked once on first write failure to stop upstream distribution work.
  - `outStream`: destination for JSON progress output.
  - `progressChan`: input event stream; function blocks until channel close.
- `streamformatter.NewJSONProgressOutput(outStream, false)`
  - Constructs writer/formatter for progress JSON; second argument is a behavior flag (here fixed `false`).
- `operationCancelled bool`
  - Guard to ensure cancellation/logging is only triggered once even if further writes fail.
- Error path special-case:
  - `errors.Is(err, syscall.EPIPE)` treated as normal client abort (“Pull session cancelled” info-level).

**Dependencies**
- Internal:
  - `daemon/internal/progress` (progress event type).
  - `daemon/internal/streamformatter` (JSON progress writer).
- External/system:
  - `github.com/containerd/log` for logging.
  - `syscall.EPIPE` for broken-pipe detection.
  - `context.TODO()` used for logger context.

**Integration role**
- Sits in distribution/pull path as output plumbing between long-running image distribution operations and HTTP/API clients.
- Critical behavior: after write failure it **does not return**; it keeps draining `progressChan` until close, preventing goroutine/blocking deadlocks in producers still sending progress.

**Risks / edge cases**
- `cancelFunc` is called unconditionally on first write error; if nil, caller would panic (caller contract must guarantee non-nil).
- Uses `context.TODO()` in logs, so request-scoped metadata may be missing.
- If upstream never closes `progressChan`, this goroutine can hang indefinitely while draining.
- Only `EPIPE` gets downgraded to expected cancellation log; other network-disconnect-like errors may log as errors.

**Study notes**
- Pattern to remember: “cancel once + continue draining channel” is a concurrency safety idiom for producer/consumer shutdown.
- Good follow-up reading areas:
  - Where `progressChan` is produced/closed in distribution pull/push flows.
  - `streamformatter.JSONProgressOutput.WriteProgress` error semantics.
  - How cancellation propagates from `cancelFunc` to distribution workers.

