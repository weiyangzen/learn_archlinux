# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/pkg/jsonmessage/jsonmessage.go

Source group: `group-035358-4b4cf6007d55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/pkg/jsonmessage/jsonmessage.go`

### Purpose
Implements rendering and streaming logic for Docker/Moby-style JSON progress/status messages (`jsonstream.Message`) to terminal or non-terminal outputs, including progress bars, cursor control, and optional handling of auxiliary (`Aux`) messages.

### Important symbols / configuration
- `DisplayOpt`, `displayOpts`, `WithAuxCallback(...)`:
  Option pattern for display behavior; currently supports `auxCallback`.
- `RFC3339NanoFixed`:
  Fixed-width timestamp layout constant (declared here; not used in this file’s rendering path).
- `RenderTUIProgress(p, width)`:
  Builds progress text with optional bar, counts, and ETA.
  - Progress bar shown only when `width > 110`.
  - ETA shown only when `width > 50` and progress is partial.
  - Handles anomalous `Current > Total` by dropping total display.
- ANSI helpers/constants:
  - `ansiEraseLine`, `ansiCursorUpFmt`, `ansiCursorDownFmt`
  - `clearLine`, `cursorUp`, `cursorDown`
- `Display(jm, out, isTerminal, width)`:
  Per-message renderer; returns `jm.Error` if present.
  - Non-terminal progress-only messages are suppressed.
- Stream entry points:
  - `DisplayStream(...)` (decoder from `io.Reader`)
  - `DisplayMessages(...)` (iterable message stream)
  - `DisplayJSONMessagesStream(...)`, `DisplayJSONMessages(...)` variants allow explicit terminal fd and terminal flag.
- Internal core:
  - `displayJSONMessages(...)` manages terminal width, per-ID line tracking, and cursor movement.
  - `ids map[string]uint` tracks stable row assignment for concurrent progress IDs.

### Dependencies
- Stdlib: `encoding/json`, `errors`, `fmt`, `io`, `strings`, `time`.
- Go `iter` package (`iter.Seq2`) for streaming sequence abstraction.
- External:
  - `github.com/docker/go-units` for human-readable byte sizes.
  - `github.com/moby/moby/api/types/jsonstream` for message/progress structs.
  - `github.com/moby/term` for terminal detection and window size.

### Integration role
Acts as the client-side presentation layer between raw daemon JSON event streams and user-facing CLI output. It is central to pull/push/build progress UX, especially multi-layer progress updates keyed by `jm.ID`, and allows higher layers to capture `Aux` payloads without rendering them.

### Risks / edge cases
- Width-sensitive behavior:
  - Progress bar hidden on narrow terminals (`<=110`), ETA hidden at `<=50`; UX differs by environment.
- ETA estimation:
  - Uses `timeNow()` and linear extrapolation; may be noisy for bursty progress.
- Progress suppression in non-terminal mode:
  - Messages with progress data may be intentionally dropped to avoid noisy logs; can surprise consumers expecting raw progress lines.
- ID line tracking logic:
  - Relies on clearing `ids` when encountering non-progress/non-ID output; mixed streams could still be tricky.
- Error handling:
  - `jm.Error` aborts display immediately; one bad message stops stream rendering.
- Testability/time:
  - `timeNow` is overrideable for tests, but only ETA path uses it.

### Study notes
- Good file to understand terminal-safe in-place progress updates (cursor up/down strategy).
- Option pattern is minimal now; future behavior toggles likely added via `DisplayOpt`.
- `iter.Seq2` usage is notable: unifies decoded streams and in-memory streams under one renderer.
- `RFC3339NanoFixed` appears shared utility-style and may be used by sibling files in package even if unused here.

