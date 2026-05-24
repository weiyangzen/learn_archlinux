# Research: sources/virtualization-containers/moby/client/pkg/jsonmessage/jsonmessage_test.go

Source group: `group-032361-6b643fd87bad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/client/pkg/jsonmessage/jsonmessage.go`

**Purpose**
- Implements terminal/non-terminal rendering for Docker/Moby JSON progress/status streams (`jsonstream.Message`), including live progress bar updates, cursor control, and optional handling of `Aux` messages.

**Important symbols / configuration**
- `RFC3339NanoFixed`: fixed-width timestamp layout constant (defined here, not used in this file segment).
- `DisplayOpt` / `displayOpts` / `WithAuxCallback`: option system for `DisplayStream`/`DisplayMessages`; currently supports `auxCallback`.
- `RenderTUIProgress(p, width)`: builds progress text/bar with width-sensitive behavior.
  - No total: prints current size/units.
  - Total present: 50-char bar when `width > 110`; ETA shown when `width > 50`.
  - Handles `Current > Total` defensively (avoids negative spacing, drops total display).
- ANSI helpers/constants:
  - `ansiEraseLine`, `ansiCursorUpFmt`, `ansiCursorDownFmt`
  - `clearLine`, `cursorUp`, `cursorDown`
- `Display(jm, out, isTerminal, width)`:
  - Returns `jm.Error` immediately if present.
  - Terminal progress with empty stream uses carriage-return line rewrite.
  - Non-terminal suppresses progress-only updates.
- Stream/message APIs:
  - `DisplayStream`, `DisplayJSONMessagesStream` decode JSON input then delegate.
  - `DisplayMessages`, `DisplayJSONMessages` consume `iter.Seq2[jsonstream.Message,error]`.
  - Core logic in `displayJSONMessages`: tracks `ID -> line` map for in-place multi-line progress refresh.

**Dependencies**
- Stdlib: `encoding/json`, `errors`, `fmt`, `io`, `iter`, `strings`, `time`.
- External:
  - `github.com/docker/go-units` for human-readable byte sizes.
  - `github.com/moby/moby/api/types/jsonstream` message/progress/error types.
  - `github.com/moby/term` terminal detection and window size.

**Integration role**
- Client-side presentation layer between daemon JSON event streams and user-visible CLI output.
- Bridges raw stream decoding and UX behavior (TTY-aware redraw vs plain text).
- `auxCallback` provides extension point for command-specific out-of-band payloads.

**Risks / edge cases**
- Terminal cursor logic depends on accurate `ids` bookkeeping; comments note fragility if non-ID output interleaves unexpectedly.
- ANSI control sequences are written regardless of terminal capability when `isTerminal` is forced true.
- Width defaults to `200` if unknown; may mis-size output in unusual environments.
- ETA estimation depends on `timeNow` and coarse per-unit rate; can be unstable for small `Current`.
- Uses `iter.Seq2`, which ties compatibility to newer Go versions.

**Study notes**
- Read alongside `jsonstream.Message` schema to confirm when `Stream`, `Status`, `Progress`, `Aux`, and `Error` co-occur.
- Compare call sites to see how `WithAuxCallback` is used and whether more options are expected.
- If modifying redraw behavior, validate with mixed progress/non-progress streams and multiple IDs.

---

## `sources/virtualization-containers/moby/client/pkg/jsonmessage/jsonmessage_test.go`

**Purpose**
- Verifies formatting and stream-display behavior for progress/status messages across terminal and non-terminal modes, including error and invalid-JSON paths.

**Important symbols / coverage**
- `TestRenderTUIProgress`:
  - Covers empty progress, byte and unit modes, `HideCounts`, `Current > Total`, ETA rendering.
  - Overrides `timeNow` for deterministic ETA checks.
- `TestDisplay`:
  - Table-style map tests message rendering precedence:
    - `Stream` over `Status`
    - ID prefixing
    - terminal progress rewrite (`ESC[2K`, `\r`) vs non-terminal suppression.
- `TestDisplayWithJSONError`:
  - Confirms `Display` returns `jsonstream.Error` message text.
- `TestDisplayStreamInvalidJSON`:
  - Confirms decoder errors propagate.
- `TestDisplayJSONMessagesStream`:
  - Tests decoded JSON inputs in both terminal/non-terminal paths.
  - Forces fake `TERM` to avoid terminfo dependency surprises in test env.

**Dependencies**
- Stdlib: `bytes`, `fmt`, `strings`, `testing`, `time`.
- External:
  - `github.com/moby/moby/api/types/jsonstream`
  - `gotest.tools/v3/assert` and `assert/cmp`.

**Integration role**
- Regression safety net for CLI output UX contracts:
  - exact control-sequence output in TTY mode,
  - suppression rules in non-TTY mode,
  - deterministic progress formatting.

**Risks / gaps**
- Several assertions compare exact escape-sequence strings; brittle if formatting changes intentionally.
- Tests focus on `Display*Stream` and `Display`; limited direct coverage of `DisplayMessages` with custom `iter.Seq2` and `WithAuxCallback`.
- Width-threshold behavior (`>50`, `>110`) is indirectly covered but boundary values (exact 50/110) are not explicitly tested.
- No explicit test for terminal size lookup failure path in `displayJSONMessages` besides generic behavior.

**Study notes**
- Add targeted tests for `Aux` callback invocation and for `ids` map reset behavior when non-progress lines interleave with progress updates.
- Consider boundary tests for width and multiple concurrent IDs to protect cursor-movement invariants.

