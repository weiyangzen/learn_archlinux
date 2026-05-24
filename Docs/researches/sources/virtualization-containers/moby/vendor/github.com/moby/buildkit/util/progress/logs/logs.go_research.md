# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/logs/logs.go

Source group: `group-033681-c62a1b9141af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/progress/logs/logs.go`

### Purpose
Implements BuildKit step log stream writers that send stdout/stderr bytes into BuildKit progress logs, optionally mirror to local process stdout/stderr, and enforce log clipping limits (size and rate) with a clipping notice.

### Important symbols / configuration
- `NewLogStreams(ctx, printOutput)`:
  - Returns `(stdoutWriter, stderrWriter, flushFn)`.
  - `flushFn` emits buffered tail content captured during clipping.
- `streamWriter`:
  - Core stateful writer with:
    - `pw progress.Writer` (progress event sink),
    - `stream` (`1` stdout, `2` stderr),
    - limit tracking (`size`, `created`, `clipping`, `clipReasonSpeed`),
    - `buf *circbuf.Buffer` (ring buffer for recent output).
- `checkLimit(n int) int`:
  - Applies effective max bytes allowed for this point in time.
  - Reads env config once via `sync.Once`:
    - `BUILDKIT_STEP_LOG_MAX_SIZE` (default `2 MiB`)
    - `BUILDKIT_STEP_LOG_MAX_SPEED` (default `200 KiB/s`)
  - Uses lower of time-based allowance and hard max size (unless `-1` disables a limit path).
- `Write(dt []byte)`:
  - Clips current write to allowed bytes.
  - On first clipping, appends `[output clipped, log limit ... reached]`.
  - Stores full incoming data into ring buffer once clipping begins.
- `flushBuffer()`:
  - Writes ring buffer contents once (typically at end of step) to provide recent tail context.
- `LoggerFromContext(ctx)`:
  - Utility logger function that emits data as `stderr` `VertexLog` with new progress writer per call.

### Dependencies
- BuildKit internals:
  - `progress.NewFromContext`, `progress.Writer`
  - `client.VertexLog`
  - `identity.NewID`
- External libs:
  - `github.com/armon/circbuf` for bounded tail buffering
  - `github.com/tonistiigi/units` for human-readable limit message
  - `github.com/pkg/errors` for invalid stream error
- Go stdlib: `context`, `io`, `math`, `os`, `slices`, `strconv`, `sync`, `time`, `fmt`.

### Integration role
- Sits between command/process output producers and BuildKit progress UI/log transport.
- Ensures per-step logs do not grow unbounded while preserving:
  - progress event emission,
  - optional live passthrough to terminal,
  - end-of-step tail replay through `flushBuffer`.

### Risks / edge cases
- **Global mutable defaults**: env-based limits mutate package-level vars once for entire process; per-build variance not supported.
- **Thread safety**: `streamWriter` fields (`size`, `clipping`, `buf`) are not synchronized; concurrent writes to same writer can race.
- **Buffer write errors ignored**: `sw.buf.Write(dt)` return value/error is ignored.
- **Potential duplicate-ish visibility**: clipped marker appears in stream, and buffered tail is later flushed; consumers must tolerate non-linear presentation.
- **`LoggerFromContext` overhead**: creates/closes progress writer on each call; frequent use may be inefficient.

### Study notes
- Clipping logic is hybrid: rate cap ramps with elapsed time, then capped by hard max size.
- `Write` returns original input length even when clipped, signaling upstream “accepted” bytes while internally suppressing excess.
- `slices.Clone(dt[:limit])` prevents retaining caller’s backing array and isolates appended clipping marker mutations.

