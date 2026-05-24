# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/jsonstream/json_error.go

Source group: `group-027756-1801f99eb883`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `json_error.go`
**Purpose**
- Defines `jsonstream.Error`, a lightweight transport error type for JSON-streamed API messages.

**Important symbols / configuration**
- `type Error struct { Code int; Message string }`
  - JSON tags: `code`, `message`, both `omitempty`.
- `func (e *Error) Error() string`
  - Implements Go `error`.
  - Nil-safe: returns `"<nil>"` when receiver is `nil`.

**Dependencies**
- No imports; pure data model + `error` interface implementation.

**Integration role**
- Referenced by stream message envelope (`Message.Error`) to carry structured error details alongside normal status/progress updates.
- Enables callers to treat it as an `error` while preserving machine-readable `Code`.

**Risks / edge cases**
- `Error()` returns only `Message`; `Code` can be ignored unless explicitly checked.
- Nil receiver behavior may hide bugs if callers rely on `"<nil>"` string comparisons.

**Study notes**
- Check call sites for whether they inspect `Code` vs only `err.Error()`.
- Confirm expected semantics of `Code` values at higher API layers.

---

### `message.go`
**Purpose**
- Defines `jsonstream.Message`, the central envelope for streamed daemon/build/push/pull events.

**Important symbols / configuration**
- `Stream string` (`stream`): raw textual output channel.
- `Status string` (`status`): structured status line.
- `Progress *Progress` (`progressDetail`): numeric progress payload.
- `ID string` (`id`): object/layer/task identifier.
- `Error *Error` (`errorDetail`): structured failure detail.
- `Aux *json.RawMessage` (`aux`): out-of-band payload (digest/image ID/etc.).
- All fields use `omitempty`, so payload shape is sparse and event-dependent.

**Dependencies**
- Imports `encoding/json` only for `json.RawMessage`.
- Depends on local types `Progress` and `Error`.

**Integration role**
- Serves as the interoperable schema for event streaming between engine-side producers and clients.
- Supports mixed message kinds (plain stream text, status/progress telemetry, terminal aux metadata, errors) in one channel.

**Risks / edge cases**
- Multiple fields may be set simultaneously; consumers must handle combinations, not assume exclusivity.
- `Aux` is untyped until decoded; weak validation can cause runtime decode failures.
- Pointer fields (`Progress`, `Error`, `Aux`) require nil checks.

**Study notes**
- Track how consumers prioritize fields (`Error` vs `Stream`/`Status`).
- Identify concrete schemas used in `Aux` for each operation type.

---

### `progress.go`
**Purpose**
- Defines `jsonstream.Progress`, numeric progress metadata embedded in streamed messages.

**Important symbols / configuration**
- `Current`, `Total`, `Start` (`int64`): progress range and current position.
- `HideCounts bool` (`hidecounts`): suppresses `x/y` count display.
- `Units string` (`units`): display unit; comment says default is `"bytes"` when empty.

**Dependencies**
- No imports; standalone DTO.

**Integration role**
- Attached via `Message.Progress` to allow UI/CLI progress rendering independent of textual stream lines.
- Supports both absolute counters and presentation hints (`HideCounts`, `Units`).

**Risks / edge cases**
- No intrinsic validation (`Total==0`, `Current>Total`, negative values) in this type.
- Default `"bytes"` behavior is documented, not enforced here; must be applied by renderer/consumer.
- `HideCounts` presentation hint may be ignored by clients, causing inconsistent UX.

**Study notes**
- Verify where normalization/validation happens (producer vs consumer).
- Check renderer logic for default units and handling of incomplete progress tuples.

