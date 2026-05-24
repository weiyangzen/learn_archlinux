# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/jsonstream/json_error.go

Source group: `group-037347-9bf47e636f84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/jsonstream/json_error.go`

**Purpose**
- Defines the JSON-stream error payload type used in Docker/Moby-style streaming API messages.
- Bridges structured API error fields (`code`, `message`) with Go’s `error` interface.

**Important symbols / configuration**
- `type Error struct { Code int; Message string }`
  - JSON tags use `omitempty`, so zero/empty fields are omitted in serialized output.
- `func (e *Error) Error() string`
  - Nil-safe: returns `"<nil>"` if receiver is `nil`.
  - Otherwise returns `Message`.

**Dependencies**
- No imports; only standard language features.

**Integration role**
- Intended to be embedded in higher-level stream message envelopes (see `Message.Error` in `message.go`).
- Enables direct use in error-handling flows where `error` interface is expected.

**Risks / caveats**
- `Error()` ignores `Code`; code-aware callers must inspect fields directly.
- Returning `"<nil>"` can mask misuse of nil errors in logs/tests if callers rely on string value alone.

**Study notes**
- Verify call sites treat this as structured data, not just `err.Error()`.
- Check whether `Code` has stable semantics across daemon versions.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/jsonstream/message.go`

**Purpose**
- Defines the core JSON-stream message envelope for status/progress/error output from container operations.

**Important symbols / configuration**
- `type Message struct`
  - `Stream string` (`stream`): raw textual stream output.
  - `Status string` (`status`): machine-readable status text.
  - `Progress *Progress` (`progressDetail`): progress counters/details.
  - `ID string` (`id`): object/layer/task identifier.
  - `Error *Error` (`errorDetail`): structured error info.
  - `Aux *json.RawMessage` (`aux`): opaque out-of-band payload (e.g., image digest or build image ID).
- All fields tagged `omitempty`, enabling sparse event records.

**Dependencies**
- Imports `encoding/json` for `json.RawMessage`.
- Depends on sibling types `Progress` and `Error` in same package.

**Integration role**
- Primary transport object for streamed API events; consumers typically unmarshal line-delimited JSON into this type and branch on populated fields.
- `Aux` supports forward-compatible extension payloads without changing base schema.

**Risks / caveats**
- Multiple fields can be set simultaneously; consumers need precedence rules (e.g., error vs status vs stream).
- `Aux` is untyped; requires secondary decode and version-aware handling.
- Pointer fields (`Progress`, `Error`, `Aux`) need nil checks to avoid panics.

**Study notes**
- Identify upstream code path deciding which fields are emitted per operation.
- Document expected event ordering/termination conditions for robust parsers.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/jsonstream/progress.go`

**Purpose**
- Models numeric progress details attached to stream messages for long-running operations.

**Important symbols / configuration**
- `type Progress struct`
  - `Current`, `Total`, `Start` (`int64`): progress counters.
  - `HideCounts bool` (`hidecounts`): UI hint to suppress `x/y` display.
  - `Units string` (`units`): label for counters; defaults to `"bytes"` if empty (per comment).
- `omitempty` on all fields keeps payload compact.

**Dependencies**
- No imports; standalone data struct.

**Integration role**
- Used as `Message.Progress` to provide machine-readable progress for pull/push/build-like operations.
- Supports both raw count display and alternate unit rendering.

**Risks / caveats**
- “Defaults to bytes” is comment-level contract; enforcement likely happens outside this struct.
- `int64` counters should be validated by consumers (negative or inconsistent values may appear from buggy emitters).
- `HideCounts` is presentation-focused; not all clients may honor it.

**Study notes**
- Confirm where unit defaulting and formatting are actually implemented.
- Check whether `Start` is optional/rarely populated and how clients compute percentage when absent.

