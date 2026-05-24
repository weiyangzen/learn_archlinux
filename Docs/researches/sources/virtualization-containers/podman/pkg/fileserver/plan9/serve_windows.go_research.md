# Research: sources/virtualization-containers/podman/pkg/fileserver/plan9/serve_windows.go

Source group: `group-034717-895399951387`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/fileserver/plan9/serve_windows.go`

### Purpose
Implements a Windows-side 9p fileserver wrapper that exposes one host directory over a provided `net.Listener`, with minimal lifecycle controls (`Stop`, `WaitForError`).

### Important symbols and configuration
- `type Server`
  - `server *p9.Server`: underlying 9p server instance.
  - `listener net.Listener`: retained explicitly as a workaround because `p9.Server` lacks a usable `Close()`.
  - `errChan chan error`: reports `Serve(...)` exit/error.
- `New9pServer(listener, exposeDir)`
  - Validates `exposeDir`:
    - must be absolute (`filepath.IsAbs`)
    - must exist (`os.Stat`)
    - must be a directory (`IsDir`)
  - Builds server via `p9.NewServer(localfs.Attacher(exposeDir), ...)`.
  - Starts `server.Serve(listener)` in a goroutine; sends terminal error into `errChan`.
  - Non-blocking startup check (`select { case err := <-errChan ... default ... }`) only catches immediate failure.
- `Stop()`
  - Closes listener to force `Serve` to unwind.
  - Sets `s.server=nil` as stopped marker.
- `WaitForError()`
  - Blocks on `errChan` only if `s.server != nil`; otherwise returns `nil`.

### Dependencies
- Stdlib: `fmt`, `net`, `os`, `path/filepath`.
- External:
  - `github.com/hugelgupf/p9/p9` (9p server)
  - `github.com/hugelgupf/p9/fsimpl/localfs` (directory-backed attacher)
  - `github.com/sirupsen/logrus` (startup log)

### Integration role
Acts as a thin adapter between Podman’s higher-level VM/filesharing flow and the `p9` library: callers supply a listener and directory, then manage lifecycle with `Stop()` and optionally observe runtime failure through `WaitForError()`.

### Risks / edge cases
- Startup race: non-blocking startup check can miss near-immediate failures after return.
- `errChan` is unbuffered: goroutine blocks until a receiver if `Serve` returns before `WaitForError`/startup check reads.
- `Stop()` does not synchronize with goroutine completion; caller may need `WaitForError()` for clean shutdown observation.
- Comment documents severe client impact when stopping while clients are active (hung I/O, zombie processes).

### Study notes
- Key design constraint is missing close semantics in upstream `p9.Server`; listener-close is the forced shutdown path.
- `s.server` doubles as state flag (running/stopped), which simplifies checks but is not concurrency-safe by itself.
- Logging only indicates “not immediately failed,” not guaranteed healthy startup.

