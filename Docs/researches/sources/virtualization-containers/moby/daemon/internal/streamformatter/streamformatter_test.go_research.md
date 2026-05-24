# Research: sources/virtualization-containers/moby/daemon/internal/streamformatter/streamformatter_test.go

Source group: `group-032496-43d94d8dd2fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/streamformatter/streamformatter.go`
- **Purpose**: Core JSON stream formatting utilities for daemon progress/status/error output, plus a progress `Output` implementation and aux-message emitter.
- **Important symbols/configuration**:
  - `streamNewline = "\r\n"`: all framed messages end with CRLF.
  - `FormatStatus(id, format, ...any)`: builds `jsonstream.Message{ID, Status}` via `fmt.Sprintf`.
  - `FormatError(err)`: normalizes to `*jsonstream.Error`, emits both `errorDetail` and legacy top-level `error` string using `compat.Wrap(...WithExtraFields(...))`.
  - `jsonProgressFormatter.formatProgress(...)`: emits `Status`, `Progress`, `ID`, optional `Aux` (`json.RawMessage`).
  - `NewJSONProgressOutput(out, newLines)`: returns `progressOutput`.
  - `progressOutput.WriteProgress(...)`: chooses status vs progress payload; mutex-serializes writes; optional trailing blank status frame when `newLines && LastUpdate`.
  - `AuxFormatter.Emit(id, aux)`: emits aux-only frames and checks short writes.
- **Dependencies**:
  - `github.com/moby/moby/api/types/jsonstream` message/error/progress schema.
  - `github.com/moby/moby/v2/daemon/internal/progress` for `Output` + progress event struct.
  - `github.com/moby/moby/v2/daemon/internal/compat` for backward-compatible extra fields.
  - stdlib `encoding/json`, `io`, `sync`, `fmt`.
- **Integration role**: This is the daemon-side formatter feeding Docker-style JSON progress streams consumed by CLI/API clients.
- **Risks/edge cases**:
  - `formatProgress` returns `nil` if aux marshal or message marshal fails; caller writes `nil` bytes silently (could hide serialization failures).
  - `FormatError` fallback on marshal failure is a fixed minimal JSON string (`{"error":"format error"}`), losing detail.
  - `WriteProgress` ignores partial-write length (only checks error) unlike `AuxFormatter.Emit`/`streamWriter`.
- **Study notes**:
  - Compatibility detail (`error` + `errorDetail`) is intentional for old clients.
  - CRLF framing is part of stream contract; avoid changing newline semantics.

### `sources/virtualization-containers/moby/daemon/internal/streamformatter/streamformatter_test.go`
- **Purpose**: Validates JSON shapes and framing for status/error/progress/aux paths.
- **Important symbols/configuration**:
  - `TestFormatStatus`, `TestFormatError`, `TestFormatJSONError`: verify exact serialized strings including CRLF.
  - `TestJsonProgressFormatterFormatProgress`: unmarshals to `jsonstream.Message` and deep-compares; includes aux payload expectation.
  - `cmpJSONMessageOpt()`: ignores deprecated derived `ProgressMessage` field in comparisons.
  - `TestAuxFormatterEmit`: verifies aux-only output shape.
- **Dependencies**:
  - `gotest.tools/v3/assert`, `assert/cmp`, `google/go-cmp/cmp`.
  - `encoding/json`, `errors`, `bytes`.
- **Integration role**: Locks wire-format behavior for clients relying on exact field names and legacy error structure.
- **Risks/gaps**:
  - No test for marshal-failure branches (`FormatError` fallback, `formatProgress` returning `nil`).
  - `TestNewJSONProgressOutput` only checks constructor non-impact, not `WriteProgress` behavior.
  - No concurrency test for `progressOutput.mu`.
- **Study notes**:
  - String-equality assertions mean field ordering must remain stable as currently produced by struct marshaling.

### `sources/virtualization-containers/moby/daemon/internal/streamformatter/streamwriter.go`
- **Purpose**: `io.Writer` adapters that wrap raw stdout/stderr bytes into JSON stream frames.
- **Important symbols/configuration**:
  - `streamWriter` with `lineFormat func([]byte) string`.
  - `Write(buf)`: formats to JSON frame, writes once, returns original input length on success.
  - `format(buf)`: emits `jsonstream.Message{Stream: ...}` + CRLF; marshal error maps to `FormatError`.
  - `NewStdoutWriter`: passthrough line format.
  - `NewStderrWriter`: ANSI red wrapper (`\033[91m...\033[0m`) before JSON escaping.
- **Dependencies**:
  - `jsonstream.Message`, `encoding/json`, `io`.
- **Integration role**: Used where daemon command output must be streamed as structured JSON instead of raw bytes.
- **Risks/edge cases**:
  - Short-write handling compares written length to formatted buffer; returns `io.ErrShortWrite` but keeps reported `n` from underlying writer.
  - ANSI wrapping for stderr assumes terminal-style coloring expectations in consumers; non-terminal consumers still receive escape codes.
- **Study notes**:
  - Returning `len(buf)` preserves `io.Writer` semantics for caller input, not framed output size.

### `sources/virtualization-containers/moby/daemon/internal/streamformatter/streamwriter_test.go`
- **Purpose**: Confirms stdout/stderr writer adapters produce expected framed JSON and return input byte counts.
- **Important symbols/configuration**:
  - `TestStreamWriterStdout`: expects `{"stream":"content"}\r\n`.
  - `TestStreamWriterStderr`: expects escaped ANSI red sequence in JSON.
- **Dependencies**:
  - `bytes`, `testing`, `gotest.tools` assertions.
- **Integration role**: Guards framing and stderr-color encoding contract.
- **Risks/gaps**:
  - No explicit short-write/error-path tests.
  - No tests for non-ASCII/binary bytes in stream payload.
- **Study notes**:
  - Current tests validate exact wire payload, including JSON escaping of control codes.

