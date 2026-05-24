# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/timetype/timestamp.go

Source group: `group-035654-4753110d07e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/timetype/timestamp.go`

**Purpose**
- Normalizes user-facing time filters (duration, RFC3339-like strings, Unix timestamps) into a server-friendly timestamp format for Podman/Docker-style `--since` / `--until` flows.
- Provides reverse parsing helper to split `"seconds.nanoseconds"` into `(secs, nanos)`.

**Important symbols and behavior**
- Constants: `rFC3339Local`, `rFC3339NanoLocal`, `dateWithZone`, `dateLocal`.
- `GetTimestamp(value, reference)`:
  - Tries `time.ParseDuration` first (except literal `"0"`), returning `reference - duration` as Unix seconds string.
  - Then picks a timestamp layout heuristically (`T`, `.`, timezone chars, colon count).
  - Uses `time.ParseInLocation` with a `time.FixedZone(reference.Zone())` when input has no explicit zone.
  - If parsed successfully, returns `"%d.%09d"` (`unixSeconds.nanoseconds`).
  - If parse fails and input has `-`, returns parse error (treated as malformed RFC3339-like input).
  - Otherwise accepts numeric Unix timestamp input if `parseTimestamp` succeeds, returning input unchanged.
- `ParseTimestamps(value, def)`:
  - Empty string => `(def, 0, nil)`.
  - Else delegates to `parseTimestamp`.
- `parseTimestamp(value)`:
  - Splits on `.`, parses seconds and optional fractional part.
  - Scales fractional digits to nanoseconds.

**Dependencies**
- Standard library only: `fmt`, `math`, `strconv`, `strings`, `time`.
- No direct internal package imports.

**Integration role**
- Sits at CLI/API boundary for time filter arguments.
- Bridges flexible human input formats to consistent backend timestamp representation and back into `(secs, nanos)` for `time.Unix(...)`.

**Risks / edge cases**
- Fractional scaling uses `float64` + `math.Pow`; long fractions can lose precision, and `len(nsStr) > 9` causes truncation-like behavior.
- Negative Unix timestamps (e.g. `"-1"`) contain `-` and are treated as RFC3339-like failure path in `GetTimestamp`.
- Duration special-case excludes literal `"0"` but not `"0s"`; these follow different paths.
- `ParseInLocation` uses fixed offset from `reference`, not full location rules; DST boundary interpretations may differ from location-aware parsing.

**Study notes**
- File is vendored/adapted from Moby timestamp handling; behavior aims for compatibility rather than strict minimal parsing.
- Key mental model: parse order is `duration -> structured datetime -> numeric unix`, with timezone inference from `reference` when no zone is supplied.

