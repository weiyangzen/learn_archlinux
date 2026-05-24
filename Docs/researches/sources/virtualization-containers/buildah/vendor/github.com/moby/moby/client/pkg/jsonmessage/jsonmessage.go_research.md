# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/pkg/jsonmessage/jsonmessage.go

Source group: `group-027770-e79268cf5a4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/pkg/jsonmessage/jsonmessage.go`

### Purpose
Formats and displays Docker/Moby JSON progress/message streams to terminal or non-terminal outputs, including progress bars, cursor control, and optional handling of `Aux` messages.

### Important symbols and configuration
- `DisplayOpt`, `displayOpts`, `WithAuxCallback`: option system; currently supports `auxCallback` for `jm.Aux`.
- `RenderTUIProgress(p, width)`: renders progress text/progress bar with optional ETA.
- `Display(jm, out, isTerminal, width)`: single-message rendering and error propagation from `jm.Error`.
- `DisplayStream(...)` / `DisplayMessages(...)`: public stream APIs; auto-detect terminal via `term.GetFdInfo`.
- `DisplayJSONMessagesStream(...)` / `DisplayJSONMessages(...)`: same behavior but caller supplies terminal fd/terminal bool.
- `displayJSONMessages(...)`: core loop; tracks per-`ID` progress lines and rewrites them via ANSI cursor movement.
- Constants:
  - `RFC3339NanoFixed`: fixed-width RFC3339Nano layout.
  - ANSI controls: `ansiEraseLine`, `ansiCursorUpFmt`, `ansiCursorDownFmt`.
- `timeNow` var: test seam for deterministic ETA behavior.

### Dependencies
- Stdlib: `encoding/json`, `errors`, `fmt`, `io`, `strings`, `time`, `iter`.
- External:
  - `github.com/moby/moby/api/types/jsonstream` for message/progress structs.
  - `github.com/moby/term` for terminal detection and width.
  - `github.com/docker/go-units` for human-readable byte sizes.

### Integration role
Acts as client-side UI adapter for daemon/build/pull/push JSON streams: decodes wire messages, handles terminal-aware presentation, and keeps progress updates in-place by `ID` for multi-layer operations.

### Risks / edge cases
- Uses ANSI escape sequences directly; behavior depends on terminal compatibility.
- Progress line bookkeeping (`ids` map + `len(ids)`) is fragile by design; comments acknowledge reliance on reset behavior.
- Non-terminal mode suppresses progress-bar output when `jm.Progress` is set, which may hide useful information for logs.
- ETA calculation depends on `p.Start` and `p.Current`; bad upstream values can produce misleading estimates.
- Cursor/write operations ignore write errors (`_, _ = ...`), so output failures may be silent.
- Uses `iter.Seq2`; requires modern Go toolchain compatibility in vendored consumer.

### Study notes
- Read alongside `jsonstream.Message`/`Progress` definitions to understand field semantics (`Aux`, `HideCounts`, `Units`, `Start`).
- Trace call paths from build/pull client commands to see where `WithAuxCallback` is used.
- If modifying output behavior, validate both TTY and redirected-output scenarios, especially multi-ID concurrent progress updates.

