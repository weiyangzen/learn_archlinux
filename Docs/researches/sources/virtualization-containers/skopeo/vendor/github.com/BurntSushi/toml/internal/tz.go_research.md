# Research: sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/internal/tz.go

Source group: `group-037235-5a9880958ee9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/BurntSushi/toml/internal/tz.go`

**Purpose**
- Defines default timezone behavior for TOML types that lack explicit timezone data (`local datetime`, `local date`, `local time`).
- Encodes library policy: use the host machine’s current local UTC offset at package init time.

**Important symbols / configuration**
- `localOffset` (package var, computed once): `time.Now().Zone()` offset in seconds.
- `LocalDatetime`, `LocalDate`, `LocalTime` (exported vars in `internal` package):
  - Built via `time.FixedZone(...)` with distinct zone names:
    - `"datetime-local"`
    - `"date-local"`
    - `"time-local"`
- Comments indicate these vars are intentionally mutable before decoding to override defaults.

**Dependencies**
- Standard library only: `time`.
- Implicit dependency on process startup environment/timezone when package initializes.

**Integration role**
- Shared timezone constants for TOML parsing/encoding internals.
- Distinct zone names support round-tripping decisions (format discrimination for date/time-like TOML values).
- Exported within `internal` namespace because sibling internal packages (e.g., `internal/tag`) reference them.

**Risks / caveats**
- Offset is snapshotted once at init; DST or timezone changes after startup won’t update these values.
- Uses fixed offset, not full IANA location rules; historical/future DST transitions are not represented.
- Global mutable vars can create hidden coupling and test-order sensitivity if modified at runtime.
- API ergonomics are acknowledged as incomplete (no decoder/encoder-level timezone config yet).

**Study notes**
- This file is policy-heavy despite minimal code; comments explain design constraints better than implementation.
- If tracing datetime behavior bugs, check when package init runs and whether callers mutate these vars before decode.
- Round-trip correctness depends on preserving the three distinct local zone labels, not just offset equality.

