# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/jsonstream/json_error.go

Source group: `group-033737-8b5bf20192da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/jsonstream/json_error.go`

**Purpose**
- Defines a stream-friendly error payload type used in JSON message streams.
- Provides `error` interface compatibility via `Error()`.

**Important symbols / configuration**
- `type Error struct { Code int; Message string }` with JSON tags:
  - `code,omitempty`
  - `message,omitempty`
- `func (e *Error) Error() string`:
  - Returns `"<nil>"` if receiver is `nil` (defensive behavior for pointer errors).
  - Otherwise returns `Message`.

**Dependencies**
- No imports; pure data/error type.

**Integration role**
- Referenced by `Message.Error` (`errorDetail`) in the same package.
- Likely serialized/deserialized across daemon/client stream boundaries where structured error code + message is needed.

**Risks / caveats**
- `Error()` drops `Code` from string form; callers logging only `err.Error()` lose numeric code context.
- `omitempty` means zero code / empty message can disappear from JSON, which may blur distinction between “unset” and zero-value.

**Study notes**
- The nil-safe `Error()` is intentional and may prevent panics in stream handling code paths.
- Good place to trace if you need mapping between transport error payload and Go `error`.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/jsonstream/message.go`

**Purpose**
- Defines the top-level JSON stream message envelope used for progress/status/output events.

**Important symbols / configuration**
- `type Message` fields and wire keys:
  - `Stream` → `stream`
  - `Status` → `status`
  - `Progress *Progress` → `progressDetail`
  - `ID` → `id`
  - `Error *Error` → `errorDetail`
  - `Aux *json.RawMessage` → `aux` (out-of-band data)
- All fields use `omitempty`, so payload shape is sparse and event-dependent.

**Dependencies**
- `encoding/json` for `json.RawMessage`.
- Internal package types: `Progress`, `Error`.

**Integration role**
- Central transport struct tying textual stream output, status/progress metadata, and structured errors together.
- `Aux` enables extensibility without hard-coding schema (e.g., digest/image-id metadata from operations like push/build).

**Risks / caveats**
- Pointer fields require nil checks (`Progress`, `Error`, `Aux`).
- `json.RawMessage` defers schema validation; consumers must know expected `aux` format by operation context.
- Sparse `omitempty` encoding can make strict consumers brittle if they assume fixed fields.

**Study notes**
- This is the key “event envelope” to follow when tracing API streaming behavior.
- To understand concrete `aux` contents, inspect producers/consumers in higher-level API endpoints.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/jsonstream/progress.go`

**Purpose**
- Models numeric progress state for long-running streamed operations.

**Important symbols / configuration**
- `type Progress` fields:
  - `Current` (`current`): current progress value.
  - `Total` (`total`): completion target.
  - `Start` (`start`): initial baseline.
  - `HideCounts` (`hidecounts`): hide `x/y` style count display.
  - `Units` (`units`): display unit; comment indicates default semantic is `"bytes"` when empty.

**Dependencies**
- No imports; plain value struct.

**Integration role**
- Embedded in `Message.Progress` (`progressDetail`) for transport to clients/UIs.
- Supports generic progress rendering with optional display tuning (`HideCounts`, `Units`).

**Risks / caveats**
- Unit default (“bytes”) is documented but not enforced here; enforcement likely lives in formatter/consumer code.
- `int64` counters should be safe for large transfers, but negative/invalid values are not constrained at type level.
- `omitempty` may hide zero values, affecting consumers that distinguish 0 from unset.

**Study notes**
- Distinction between transport model and presentation logic is important: this file defines data only, not rendering behavior.
- For accurate progress UX behavior, inspect downstream formatter/parser implementations that interpret `HideCounts` and `Units`.

