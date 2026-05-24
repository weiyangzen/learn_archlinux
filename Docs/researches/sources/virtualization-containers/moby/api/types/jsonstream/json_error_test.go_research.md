# Research: sources/virtualization-containers/moby/api/types/jsonstream/json_error_test.go

Source group: `group-032332-0b372e3f97a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/api/types/jsonstream/json_error.go`

**Purpose**
- Defines `jsonstream.Error`, a structured error payload for JSON stream messages, carrying machine-readable `Code` plus human-readable `Message`.

**Important symbols / configuration**
- `type Error struct { Code int; Message string }` with JSON tags:
  - `code,omitempty`
  - `message,omitempty`
- `func (e *Error) Error() string` implements Go’s `error` interface.
  - Returns `"<nil>"` for a nil receiver (non-default, deliberate behavior).
  - Returns `Message` otherwise.

**Dependencies**
- No imports; pure type + method.

**Integration role**
- Used as `errorDetail` in stream `Message` objects (see `message.go`), enabling structured API error reporting while still behaving like an `error` in Go code.

**Risks**
- Nil receiver string `"<nil>"` is custom behavior; callers comparing exact error text may depend on it.
- `omitempty` can suppress zero `Code`/empty `Message`, potentially producing sparse error objects.

**Study notes**
- This type is intentionally dual-purpose: transport JSON schema + native `error` compatibility.

---

## `sources/virtualization-containers/moby/api/types/jsonstream/json_error_test.go`

**Purpose**
- Verifies `jsonstream.Error` satisfies expected `error` string behavior, including nil pointer handling.

**Important symbols / configuration**
- `TestError`: checks non-nil `Error` returns `"Not found"`.
- `TestNilError`: checks nil `*Error` returns `"<nil>"`.
- Uses `gotest.tools/v3/assert` and `assert/cmp` (`is.Error` comparator).

**Dependencies**
- `testing`
- `github.com/moby/moby/api/types/jsonstream`
- `gotest.tools/v3/assert`, `gotest.tools/v3/assert/cmp`

**Integration role**
- Locks in string semantics for upstream code/tests that treat `*jsonstream.Error` as `error`.

**Risks**
- Strongly couples behavior to exact string values; even harmless message-format changes would break tests.

**Study notes**
- Confirms nil-receiver handling is intentional API contract, not incidental.

---

## `sources/virtualization-containers/moby/api/types/jsonstream/message.go`

**Purpose**
- Declares stream message envelope used in JSON event/status streaming.

**Important symbols / configuration**
- `type Message struct` fields (all `omitempty`):
  - `Stream` -> `stream`
  - `Status` -> `status`
  - `Progress *Progress` -> `progressDetail`
  - `ID` -> `id`
  - `Error *Error` -> `errorDetail`
  - `Aux *json.RawMessage` -> `aux`
- `Aux` comment: out-of-band metadata (e.g., push/build related data).

**Dependencies**
- `encoding/json` for `json.RawMessage`.
- Internal dependency on sibling types `Progress` and `Error`.

**Integration role**
- Central wire-format type tying together text status, progress counters, structured errors, and auxiliary payloads in one streamed record.

**Risks**
- Pointer fields + `omitempty` mean absent vs. zero-value semantics can be subtle.
- `Aux` as raw JSON defers validation and schema guarantees to consumers.

**Study notes**
- Field names (`progressDetail`, `errorDetail`) reflect established API JSON contract; renaming would be breaking.

---

## `sources/virtualization-containers/moby/api/types/jsonstream/message_test.go`

**Purpose**
- Sanity-checks exact JSON marshaling shape of `Message`, especially structured `errorDetail` encoding.

**Important symbols / configuration**
- `TestMessageMarshal` builds a fully populated `Message`:
  - Includes nested `Progress`, `Error`, and `Aux`.
- Compares marshaled output to one exact JSON string.
- Validates `Error` marshals as object (`{"code":...,"message":...}`), not error-string fallback.

**Dependencies**
- `encoding/json`, `net/http`, `testing`
- `jsonstream` package
- `gotest.tools/v3/assert` and `cmp`

**Integration role**
- Protects wire compatibility by asserting complete serialized key set and nested structures.

**Risks**
- Exact string equality for JSON can be brittle if marshal ordering/format assumptions change.
- Test covers one “full” case, not sparse/omitempty permutations.

**Study notes**
- Useful reference specimen for expected payload format in client/server interop debugging.

---

## `sources/virtualization-containers/moby/api/types/jsonstream/progress.go`

**Purpose**
- Defines `Progress` payload for reporting operation progress in stream messages.

**Important symbols / configuration**
- `type Progress struct`:
  - `Current int64` -> `current`
  - `Total int64` -> `total`
  - `Start int64` -> `start`
  - `HideCounts bool` -> `hidecounts`
  - `Units string` -> `units`
- All fields are `omitempty`.
- Comments document semantics (`Units` defaults conceptually to `"bytes"` when empty, at display/use layer).

**Dependencies**
- No imports.

**Integration role**
- Embedded via `Message.Progress` to provide machine-readable progress metrics for long-running operations.

**Risks**
- `omitempty` on numeric fields can hide `0`, which may be meaningful (`start=0`, unknown totals).
- `Units` default is documented but not enforced here; consumers must implement fallback consistently.

**Study notes**
- `hidecounts` lowercase naming is part of API contract; differs from Go field casing intentionally.

