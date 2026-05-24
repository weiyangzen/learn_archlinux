# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/tarlog/tarlogger.go

Source group: `group-028053-5ad1eefeb978`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/tarlog/tarlogger.go`

**Purpose**
- Implements a streaming tar “tap”: returns an `io.WriteCloser` that accepts tar bytes and invokes a callback for each tar header encountered (`logger(*tar.Header)`), without changing stream content handling upstream.

**Important symbols / behavior**
- `type tarLogger`: wraps an `*io.PipeWriter`, a `*sync.Mutex` used as a completion gate, and a `closed` flag.
- `NewLogger(logger func(*tar.Header))`:
  - Creates `io.Pipe` reader/writer.
  - Starts goroutine with `tar.NewReader(reader)` and repeatedly calls `tr.Next()`.
  - Calls provided `logger` for every header.
  - On loop exit (EOF or read error), closes reader and unlocks mutex to unblock `Close()`.
- `Write(b []byte)`:
  - Writes to pipe until closed.
  - If pipe already closed / becomes closed (`io.ErrClosedPipe`), marks `t.closed` and returns `len(b), nil` (intentionally “swallow” writes after close).
- `Close()`:
  - Closes writer and then waits on mutex until reader goroutine finishes.

**Dependencies**
- Stdlib: `io`, `sync`.
- External:
  - `github.com/vbatts/tar-split/archive/tar` for tar parsing.
  - `github.com/sirupsen/logrus` for close-error logging.

**Integration role**
- Utility for Buildah/Podman storage paths that stream tar archives and need per-entry observability (logging/inspection) while preserving archive byte-flow semantics expected by digest-sensitive pipelines.

**Risks / edge cases**
- `closed` is unsynchronized; concurrent `Write` calls can race.
- `Close()` never unlocks `closeMutex`; second `Close()` call can block indefinitely.
- If callback `logger` panics, goroutine may exit before unlocking mutex, causing `Close()` deadlock.
- Tar parse errors other than EOF are not surfaced to caller; only reader close failure is logged.

**Study notes**
- The design prioritizes non-disruptive writes (`len(b), nil` after pipe closure) to avoid altering upstream behavior/digests.
- Completion signaling is mutex-based (used like a one-shot latch), not `WaitGroup`/channel.

