# Research: sources/virtualization-containers/podman/pkg/api/server/idle/tracker.go

Source group: `group-034673-a3a440ab4d45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/api/server/idle/tracker.go`

**Purpose**
Tracks API server “activity vs. idle” state and exposes a timer channel that fires when the server has no active connections for a configured idle window. Intended to drive server self-shutdown/idle exit behavior.

**Important symbols / configuration**
- `type Tracker`: state holder.
- `Duration time.Duration`: API idle window (comment recommends HTTP idle timeout be ~2x this).
- `managed map[net.Conn]struct{}`: currently tracked HTTP-managed active connections.
- `hijacked int`: active hijacked connections (managed manually by handlers).
- `timer *time.Timer`: underlying idle timer; `Done()` returns `timer.C`.
- `total int`: cumulative number of connections seen.
- `NewTracker(idle)`: initializes map and timer.
- `ConnState(conn, state)`: main state machine for `http.Server.ConnState`.
- `Close()`: helper for handlers to report hijacked connection closure (`ConnState(nil, StateClosed)`).
- `ActiveConnections()`, `TotalConnections()`: counters.

**Dependencies**
- Stdlib: `net`, `net/http`, `sync`, `time`, `fmt`.
- External: `github.com/sirupsen/logrus` for debug/warn telemetry.
- Build constraint: `//go:build !remote` (excluded in remote builds).

**Integration role**
- Designed to be wired into an HTTP server’s `ConnState` callback.
- Works with handlers that hijack connections; those handlers must call `Tracker.Close()` when finished.
- Timer behavior:
  - Stopped when any connection becomes active.
  - Reset to `Duration` only when transitioning from `oldActive > 0` to zero active connections.
  - `Done()` channel is the consumer-facing idle-expiry signal.

**Risks / edge cases**
- If hijacked handlers forget to call `Close()`, `hijacked` never decrements and idle timeout never fires (explicitly documented).
- `timer.Stop()`/`Reset()` semantics can be subtle in Go; code comments acknowledge known Reset caveats.
- `StateClosed` for unmanaged non-nil `conn` logs warning; indicates potential bookkeeping mismatch.
- `total` is read without locking in `TotalConnections()`; safe only if callers accept potential race unless externally synchronized (method itself does not lock).

**Study notes**
- Connection lifecycle assumptions are central: `StateHijacked` does not get subsequent `StateClosed` from net/http.
- Design separates managed (`net/http`) vs hijacked (handler-owned) connection accounting.
- Good file to compare with server startup/shutdown flow to confirm how `Done()` is consumed and whether lock/race expectations are enforced elsewhere.

