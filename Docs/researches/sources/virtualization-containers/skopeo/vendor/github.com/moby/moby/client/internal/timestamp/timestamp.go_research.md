# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/internal/timestamp/timestamp.go

Source group: `group-037360-b434187c691c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/internal/timestamp/timestamp.go`

### Purpose
Utility for normalizing CLI time filters (`--since`, `--until`) into a wire-friendly timestamp string, and parsing that string back into `(seconds, nanoseconds)` for `time.Unix(...)`.

### Important symbols / configuration
- `GetTimestamp(value, reference)`  
  - Accepts:
    - Go duration (e.g. `10m`, interpreted as `reference - duration`)
    - RFC3339-like timestamps (with multiple accepted layouts)
    - Unix timestamp-like numeric strings
  - Returns normalized `"seconds.nanoseconds"` string (`%d.%09d`) or passthrough unix input.
- `ParseTimestamps(value, defaultSeconds)`  
  - Empty input -> `(defaultSeconds, 0)`
  - Otherwise delegates to `parseTimestamp`.
- `parseTimestamp(value)`  
  - Splits at `.` and parses seconds + fractional part.
  - Scales fractional digits to nanoseconds.
- Layout constants:
  - `rFC3339Local`, `rFC3339NanoLocal`, `dateWithZone`, `dateLocal`
  - Enable partial forms like date-only, hour/minute precision, local-time parsing.

### Dependencies
- Standard library only: `time`, `strings`, `strconv`, `fmt`, `math`.
- No external package coupling in this file.

### Integration role
- Sits in Docker client internal path (`client/internal/timestamp`) and is vendored into this repo via Moby.
- Bridges human CLI inputs and API/server timestamp expectations, especially for log/event filtering paths.

### Risks / edge cases
- Timezone heuristic (`parseInLocation`) is string-pattern based (`z/Z/+` and dash count), so unusual but valid formats may route to unexpected parser behavior.
- Fractional-second scaling uses float math (`math.Pow`), which can introduce precision quirks; also “truncate >9 digits” behavior is implicit via scaling/cast.
- RFC3339-like strings with `-` that fail parsing return hard error, while non-`-` failures may still be treated as unix-like, creating asymmetric error behavior.
- Duration special case excludes `"0"` from duration handling (`value != "0"`), so `"0"` follows later parsing path.

### Study notes
- Verify expected outputs for:
  - Local vs explicit-zone inputs
  - Partial timestamps (`YYYY-MM-DD`, `YYYY-MM-DDTHH`, `...:MM`)
  - Long fractional unix input (`sec.123456789123`)
  - `"0"` and negative/invalid values
- If modifying, consider integer-based nanosecond scaling to avoid float conversion artifacts.

