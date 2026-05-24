# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/jsonstream/json_error.go

Source group: `group-035344-36842dd43726`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/jsonstream/json_error.go`

- **Purpose:** Defines the JSON-stream error payload model and makes it satisfy Go’s `error` interface.
- **Important symbols/configuration:**
  - `type Error { Code int; Message string }` with JSON tags `code,omitempty`, `message,omitempty`.
  - `func (e *Error) Error() string` returns `"<nil>"` for a nil receiver, otherwise `Message`.
- **Dependencies:** No imports; relies only on Go built-ins and interface conformance (`error`).
- **Integration role:** Used as structured error detail inside stream messages (see `Message.Error` in `message.go`) so callers can both inspect code/message fields and treat it as an `error`.
- **Risks/edge cases:**
  - Nil receiver returns literal `"<nil>"`, which can leak into logs and be mistaken for a real message.
  - `omitempty` drops zero `Code`; consumers cannot distinguish “missing code” from explicit `0`.
- **Study notes:** This is a minimal transport-layer error wrapper, not a rich error taxonomy; behavior is intentionally serialization-friendly.

## `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/jsonstream/message.go`

- **Purpose:** Defines the core JSON stream event envelope for status/output/progress/error/auxiliary metadata.
- **Important symbols/configuration:**
  - `type Message` fields:
    - `Stream` (`stream`) for raw textual output.
    - `Status` (`status`) for state updates.
    - `Progress *Progress` (`progressDetail`) for structured progress counters.
    - `ID` (`id`) to correlate status lines by object/layer.
    - `Error *Error` (`errorDetail`) for structured failures.
    - `Aux *json.RawMessage` (`aux`) for out-of-band typed blobs.
  - All fields use `omitempty`, so absent/zero values are omitted from wire JSON.
- **Dependencies:** Imports `encoding/json` for `json.RawMessage`; depends on same-package `Progress` and `Error`.
- **Integration role:** Central interchange type for streaming APIs (build/pull/push/etc.), enabling heterogeneous message kinds in one channel without strict per-event schemas.
- **Risks/edge cases:**
  - Multiple optional fields can be populated simultaneously; consumers must define precedence rules.
  - `Aux` is untyped at this layer; downstream decoding errors are deferred to consumers.
  - `omitempty` can blur distinction between empty string and missing field.
- **Study notes:** This struct is the contract surface; robust consumers should parse defensively by checking field presence rather than assuming exclusive message modes.

## `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/jsonstream/progress.go`

- **Purpose:** Models progress detail attached to stream messages.
- **Important symbols/configuration:**
  - `Current`, `Total`, `Start` (`int64`) for progress range and current position.
  - `HideCounts` (`hidecounts`) indicates UI should suppress `x/y` style counters.
  - `Units` (`units`) optional display unit; comment indicates default intent is `"bytes"` when empty.
- **Dependencies:** No imports; plain data struct used by `Message.Progress`.
- **Integration role:** Supplies machine-readable progress state so clients can render bars, percentages, and textual progress consistently.
- **Risks/edge cases:**
  - No validation here: `Total==0`, `Current>Total`, or negative values are possible and must be handled by consumers.
  - “defaults to bytes” is documented, not enforced in this type.
- **Study notes:** Treat as transport DTO only; correctness and normalization logic likely lives in producers/consumers, not this file.

