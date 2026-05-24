# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/internal/timestamp/timestamp.go

Source group: `group-035357-bea245fc6b43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/internal/timestamp/timestamp.go`

**Purpose**
- Normalizes user-facing time filters (`--since`, `--until`) into wire-friendly Unix timestamp strings for Docker/Moby client calls.
- Supports three input styles: Go duration (relative to reference time), RFC3339-like timestamps, and Unix timestamp strings.

**Important symbols / behavior**
- `GetTimestamp(value, reference)`:
  - Tries `time.ParseDuration` first (except literal `"0"`), returning `reference - duration` as Unix seconds.
  - Detects whether to parse in local fixed zone vs explicit zone (`parseInLocation` heuristic).
  - Builds format dynamically based on fractional seconds and `T`/colon count.
  - On success returns `"sec.nsec"` with 9-digit nanos.
  - On parse failure: if input contains `-`, returns parse error; otherwise accepts Unix timestamp if `parseTimestamp` succeeds.
- `ParseTimestamps(value, defaultSeconds)`:
  - Empty value => `(defaultSeconds, 0)`.
  - Otherwise delegates to `parseTimestamp`.
- `parseTimestamp(value)`:
  - Splits at `.`, parses sec/nsec.
  - Scales fractional part to nanoseconds via `10^(9-len(n))`.

**Dependencies**
- Standard library only: `time`, `strings`, `strconv`, `fmt`, `math`.
- No external package coupling inside this file.

**Integration role**
- Shared low-level utility in vendored Moby client path; likely used by log/event filtering code paths that need consistent timestamp canonicalization before API requests.

**Risks / edge cases**
- `parseInLocation` heuristic (`ContainsAny zZ+` and dash-count rule) is brittle for unusual but valid timestamp variants.
- Uses `time.FixedZone(reference.Zone())`: offset is frozen from `reference` instant; DST differences for other dates may parse unexpectedly.
- `parseTimestamp` uses float math for scaling nanos; precision/truncation behavior can be surprising for long fractions (comment says truncate >9 digits, implementation does implicit float truncation).
- Inputs containing `-` are treated as RFC3339-like on parse failure; negative Unix timestamps like `"-1"` can be rejected.

**Study notes**
- Verify callers expect mixed return formats (`"unix"` passthrough vs `"sec.nsec"` formatting).
- If auditing correctness, focus tests on: DST boundaries, negative timestamps, >9-digit fractional input, and zone-offset variants (`Z`, `+hh:mm`, `-hh:mm`).

