# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/tarlog/tarlogger.go

Source group: `group-037590-673305c2ac3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/tarlog/tarlogger.go`

### Purpose
Implements a tar-stream logging `io.WriteCloser` that passively inspects a tar archive as bytes are written, invoking a callback for each tar header (`func(*tar.Header)`) without changing the written payload.

### Important Symbols / Behavior
- `type tarLogger`
  - `writer *io.PipeWriter`: sink for incoming tar bytes.
  - `closeMutex *sync.Mutex`: used as a completion barrier for reader goroutine.
  - `closed bool`: local flag to stop future writes after pipe closure.
- `NewLogger(logger func(*tar.Header)) (io.WriteCloser, error)`
  - Creates `io.Pipe()`, starts goroutine with `tar.NewReader(reader)`.
  - Goroutine loops `tr.Next()` and calls `logger(hdr)` for each entry.
  - On read termination, closes pipe reader and unlocks mutex to unblock `Close()`.
- `Write(b []byte) (int, error)`
  - Normal path writes to pipe.
  - If already closed, or if `io.ErrClosedPipe` occurs, returns `len(b), nil` (intentionally swallows the closure to avoid breaking caller write flow).
- `Close() error`
  - Closes writer, then blocks on `closeMutex.Lock()` until reader goroutine signals completion.

### Dependencies
- Standard: `io`, `sync`
- External:
  - `github.com/vbatts/tar-split/archive/tar` for tar header parsing
  - `github.com/sirupsen/logrus` for reader close error logging

### Integration Role
Acts as a side-channel observer for tar streams in container/storage flows: it enables per-entry header logging/callback processing while preserving stream semantics. Inline comment notes `os.Pipe()` was avoided because it altered tar digest; this component is designed to be checksum-safe.

### Risks / Caveats
- `closed` is accessed from `Write` without synchronization (`bool` data race risk under concurrent writes).
- `logger(hdr)` executes in the reader goroutine; slow/blocking callbacks can stall parsing and backpressure writes.
- Write errors after closure are intentionally masked (`len(b), nil`), which may hide upstream lifecycle bugs.
- `Close()` relies on goroutine unlock discipline; if the goroutine path changed incorrectly, close could block indefinitely.

### Study Notes
- This is a synchronization pattern using a pre-locked mutex as a one-shot completion gate.
- Functional contract prioritizes non-disruptive passthrough behavior over strict write error propagation.
- Useful to compare with other tar-inspection hooks in `storage` to understand where header callbacks are consumed.

