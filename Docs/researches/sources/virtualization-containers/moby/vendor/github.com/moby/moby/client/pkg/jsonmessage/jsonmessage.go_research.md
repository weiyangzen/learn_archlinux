# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/pkg/jsonmessage/jsonmessage.go

Source group: `group-033751-3505010ae6a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/pkg/jsonmessage/jsonmessage.go`

**Purpose**
- Implements client-side rendering of Docker/Moby JSON stream messages (`jsonstream.Message`) to terminal or non-terminal outputs.
- Handles progress visualization, stream/status text output, decode loop from `io.Reader`, and optional handling of `Aux` payloads.

**Important Symbols / Configuration**
- `DisplayOpt`, `displayOpts`, `WithAuxCallback`: option system; currently supports `auxCallback` for `jm.Aux` messages.
- `RenderTUIProgress(p, width)`: builds progress text/bar with size/unit formatting and ETA estimation.
- `Display(jm, out, isTerminal, width)`: single-message renderer; returns `jm.Error` directly.
- `DisplayStream(...)` / `DisplayMessages(...)`: public entry points using terminal autodetection.
- `DisplayJSONMessagesStream(...)` / `DisplayJSONMessages(...)`: variants with explicit terminal FD + terminal flag.
- `displayJSONMessages(...)`: core loop with per-layer line tracking (`ids map[string]uint`) for in-place multi-line progress updates.
- Terminal control constants: `ansiEraseLine`, `ansiCursorUpFmt`, `ansiCursorDownFmt`.
- `timeNow` var (overridable in tests), `RFC3339NanoFixed` constant (defined here but not used in this file).

**Dependencies**
- Stdlib: `encoding/json`, `errors`, `fmt`, `io`, `strings`, `time`, `iter`.
- External:
  - `github.com/moby/moby/api/types/jsonstream` (message/progress types),
  - `github.com/moby/term` (terminal FD/winsize detection),
  - `github.com/docker/go-units` (human-readable sizes).

**Integration Role**
- Sits in Moby client output path: consumes daemon/API JSON message streams and renders UX-friendly CLI output.
- Bridges raw stream semantics to terminal-aware behavior (cursor movement, line clearing, width-sensitive progress bar suppression/formatting).
- Supports side-channel processing (`Aux`) without printing those messages.

**Risks / Edge Cases**
- Swallows write errors (`fmt.Fprint/Fprintf` and `out.Write` errors ignored), so output failures are mostly invisible.
- Progress-line bookkeeping relies on `len(ids)` history assumptions; comments acknowledge fragility if history handling changes.
- ETA uses `timeNow - p.Start` and `p.Current`; clock skew or inaccurate `Start` can produce misleading estimates.
- Non-terminal behavior intentionally drops progress updates (`Display` returns `nil` for progress-only messages), which may surprise consumers expecting textual progress logs.
- `width` default fallback (`200`) can over-assume display space if terminal detection fails.

**Study Notes**
- Read together with `jsonstream.Message`/`Progress` definitions to understand when `Stream`, `Status`, `Error`, and `Aux` are populated.
- Good test targets:
  - terminal vs non-terminal rendering branches,
  - multi-ID progress interleaving and cursor movement,
  - `Aux` callback flow,
  - `jm.Error` propagation,
  - malformed JSON decode error path in `displayJSONMessagesStream`.


