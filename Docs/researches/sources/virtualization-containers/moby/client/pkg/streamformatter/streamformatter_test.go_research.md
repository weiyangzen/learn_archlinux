# Research: sources/virtualization-containers/moby/client/pkg/streamformatter/streamformatter_test.go

Source group: `group-032364-88a7a380988f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/client/pkg/streamformatter/streamformatter.go`

**Purpose**
- Implements client-side formatting for progress streams, supporting both human-readable (`raw`) and machine-readable (`JSON`) output.
- Provides `progress.Output` adapters used by progress readers/writers.

**Important symbols / configuration**
- `const streamNewline = "\r\n"`: canonical line ending for stream messages.
- `appendNewline([]byte)`: appends CRLF to serialized payloads.
- `jsonProgressFormatter`:
  - `format(progress.Progress)`: routes to status (`Message`) or progress (`Action`, counts, aux).
  - `formatStatus(id, status)`: emits `jsonstream.Message` with `id/status`.
  - `formatProgress(id, action, *jsonstream.Progress, aux)`: emits full JSON message; marshals `aux` into `RawMessage`.
  - `emptyMessage()`: emits `{}` + CRLF for trailing newline workaround.
- `rawProgressFormatter`:
  - `format(progress.Progress)`: prints `Message` directly or action + progress bar.
  - `rawProgressString(*jsonstream.Progress)`: renders bar, counts, optional ETA.
  - `formatProgress(action, progress)`: uses `\r` for in-place updates; falls back to `\r\n` when no progress metrics.
  - `emptyMessage()`: emits CRLF.
- `NewProgressOutput(out io.Writer)`: raw formatter output.
- `NewJSONProgressOutput(out io.Writer, newLines bool)`: JSON formatter output with optional trailing empty message behavior.
- `progressOutput`:
  - Holds formatter, writer, `newLines` toggle, and `sync.Mutex`.
  - `WriteProgress`: serializes write, and if `newLines && LastUpdate`, appends formatter-specific empty message.

**Dependencies**
- Stdlib: `encoding/json`, `fmt`, `io`, `strings`, `sync`, `time`.
- External:
  - `github.com/docker/go-units` for human byte formatting.
  - `github.com/moby/moby/api/types/jsonstream` message/progress schema.
  - `github.com/moby/moby/client/pkg/progress` input/output interfaces.

**Integration role**
- Bridge between `progress.Progress` events and terminal/API stream payloads.
- Ensures compatibility with historical Docker/Moby stream semantics (including extra final newline message behavior tied to prior PR workaround).

**Risks / quirks**
- Raw formatter intentionally drops `ID` and `Aux` (`TODO` notes this may be incomplete).
- ETA in `rawProgressString` depends on `p.Start`, but comment says upstream `progress.Progress` never sets it (`FIXME`), so ETA is effectively dead code.
- `format*` methods return `nil` on marshal errors; `WriteProgress` then writes `nil` bytes (no-op), silently losing a message.
- Output protocol is CR/CRLF sensitive; terminals/parsers may behave differently if assumptions change.
- `newLines` behavior is legacy workaround and could cause duplicate trailing records if upstream behavior changes.

**Study notes**
- Compare this with daemon-side streamformatter mentioned in comments to track parity/tech debt.
- If modifying output schema, check consumers parsing `jsonstream.Message`.
- Validate behavior around `Current > Total` and unit rendering; code includes special handling for “wonky” counters.

---

## FILE: `sources/virtualization-containers/moby/client/pkg/streamformatter/streamformatter_test.go`

**Purpose**
- Verifies raw and JSON formatter byte-exact output, including newline/control-character behavior and `LastUpdate` trailing-message logic.

**Important symbols / coverage**
- `TestRawProgressFormatterFormatStatus`:
  - Confirms `Message` path overrides progress fields.
  - Confirms raw formatter does not print `ID`/`Aux`.
- `TestRawProgressFormatterFormatProgress`:
  - Asserts progress-bar rendering (`\r` terminated) and byte units format (`15B/30B`).
- `TestJSONProgressFormatterFormatProgress`:
  - Asserts JSON includes `status`, `progressDetail`, `id`, and `aux`.
- `TestJSONProgressFormatterFormatStatus`:
  - Confirms `Message` path emits status record and ignores progress fields.
- `TestJSONProgressOutputWriteProgress`:
  - Table tests `newlines` + `LastUpdate` combinations.
  - Confirms extra `{}` record only when `newlines=true && LastUpdate=true`.

**Dependencies**
- `testing`, `bytes`.
- `github.com/moby/moby/client/pkg/progress`, `.../streamformatter`.
- `gotest.tools/v3/assert` and `cmp`.

**Integration role**
- Locks in wire/terminal output contracts expected by downstream clients and historical behavior from the newline workaround.

**Risks / gaps**
- Tests are string-exact and therefore brittle to benign formatting/schema-order changes.
- No explicit concurrency test for `progressOutput.mu`.
- No negative-path tests for marshal failures or writer errors beyond `assert.NilError` happy paths.
- Raw formatter test coverage does not exercise `HideCounts`, custom `Units`, `Current>Total`, or ETA branch.

**Study notes**
- If refactoring output types or JSON fields, update tests first to make contract decisions explicit.
- Add targeted tests for edge cases in `rawProgressString` before changing progress math/formatting logic.

