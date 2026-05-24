# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/tarlog/tarlogger.go

Source group: `group-035782-bbff19cbcb4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/tarlog/tarlogger.go`

### Purpose
Implements a write-side tar stream logger: callers write tar bytes to an `io.WriteCloser`, and a background goroutine parses headers and invokes a callback for each tar entry (`func(*tar.Header)`).

### Important symbols / behavior
- `type tarLogger`
  - `writer *io.PipeWriter`: sink for incoming tar bytes.
  - `closeMutex *sync.Mutex`: used as a completion gate so `Close()` waits for reader goroutine exit.
  - `closed bool`: soft-state to stop writing after pipe closure.
- `NewLogger(logger func(*tar.Header)) (io.WriteCloser, error)`
  - Creates `io.Pipe()`, starts tar reader goroutine (`tar.NewReader(reader)`).
  - Goroutine loops `tr.Next()`; calls callback on each header.
  - On read termination, closes `reader` and unlocks mutex to release `Close()`.
- `Write(b []byte) (int, error)`
  - If `closed`, returns `(len(b), nil)` (drop-write behavior).
  - On `io.ErrClosedPipe`, marks `closed=true` and also returns success length.
  - Otherwise passes through to `PipeWriter.Write`.
- `Close() error`
  - Closes writer, then blocks on `closeMutex.Lock()` until goroutine unlocks.

### Dependencies
- Standard: `io`, `sync`.
- External:
  - `github.com/vbatts/tar-split/archive/tar` (tar reader implementation).
  - `github.com/sirupsen/logrus` (error logging during reader close).

### Integration role
Likely used where tar streams are already being emitted (image/layer operations) and logging tar headers must be non-intrusive: it avoids changing stream content while observing metadata.

### Risks / edge cases
- `closed` is unsynchronized; concurrent `Write` calls can race.
- `Write` may report success (`len(b), nil`) even when data is discarded after closure, which can hide downstream failures.
- Callback runs in background goroutine; slow/blocking callback can stall tar consumption and backpressure writers.
- Goroutine exits on first non-nil `tr.Next()` error without distinguishing EOF vs malformed tar.

### Study notes
- The mutex is intentionally pre-locked before goroutine start; `Close()` uses it as a join/wait primitive.
- Design choice prioritizes preserving caller flow/digest stability over strict write error propagation after pipe close.
- Worth checking call sites for assumptions about `Write` reliability and whether writes are serialized.

