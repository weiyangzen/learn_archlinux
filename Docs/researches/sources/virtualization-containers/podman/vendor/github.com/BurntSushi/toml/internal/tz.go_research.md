# Research: sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/internal/tz.go

Source group: `group-035113-861ac1a341dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/BurntSushi/toml/internal/tz.go`

### Purpose
Defines default `time.Location` values for TOML local datetime/date/time handling in the vendored BurntSushi TOML library.  
Because TOML leaves timezone interpretation for “local” temporal types implementation-defined, this file sets library defaults.

### Important symbols / configuration
- `localOffset`:
  - Computed once at package init via `time.Now().Zone()`.
  - Captures current machine local UTC offset at initialization time.
- `LocalDatetime = time.FixedZone("datetime-local", localOffset)`
- `LocalDate = time.FixedZone("date-local", localOffset)`
- `LocalTime = time.FixedZone("time-local", localOffset)`

Key design detail: three distinct fixed-zone names are used to preserve round-tripping semantics (type/format identity), not just offset equivalence.

### Dependencies
- Only Go stdlib `time`.
- No external imports or runtime config system in this file.

### Integration role
- Central internal defaults for decoding/encoding TOML local temporal values.
- Exported (within `internal` package scope conventions) so sibling internals (comment mentions `internal/tag`) can reference them.
- Intended to be overridden by callers *before decoding* if custom behavior is needed.

### Risks / caveats
- Global mutable variables: runtime mutation can create surprising behavior or race risk if changed while concurrent decode/encode is active.
- Offset is snapshotted once at init; later timezone/DST changes are not reflected automatically.
- Uses fixed offset zones, not full IANA location rules, so historical/future DST transitions are not modeled.

### Study notes
- Verify where `LocalDatetime` / `LocalDate` / `LocalTime` are consumed (likely parser/tag handling and decoder path).
- Check whether docs in this vendored version explicitly bless mutating these globals and whether thread-safety is documented.
- If researching behavior regressions, compare with upstream TOML library timezone API discussions (commented TODO indicates planned but unresolved API design).

