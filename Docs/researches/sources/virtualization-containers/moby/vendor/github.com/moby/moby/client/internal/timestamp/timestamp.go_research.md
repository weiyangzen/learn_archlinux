# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/internal/timestamp/timestamp.go

Source group: `group-033750-316ad92952c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/internal/timestamp/timestamp.go`

**Purpose**
- Provides timestamp parsing/normalization helpers used by Docker client internals (notably `--since` / `--until` style inputs for logs/events).
- Accepts multiple user-facing time forms (duration, RFC3339-like, Unix seconds[.nanos]) and converts to a canonical string form (`seconds.nanoseconds`).

**Important symbols and configuration**
- Layout constants:
  - `rFC3339Local`, `rFC3339NanoLocal`: RFC3339-style layouts without explicit timezone, interpreted in reference/local zone.
  - `dateWithZone`, `dateLocal`: date-only parsing variants.
- `GetTimestamp(value, reference)`:
  - Tries duration first (`time.ParseDuration`), then formatted datetime parsing, then Unix timestamp validation fallback.
  - Duration path computes `reference - duration`.
  - Returns canonical `"%d.%09d"` for parsed times.
  - Returns input unchanged only for validated Unix timestamp pass-through.
- `ParseTimestamps(value, defaultSeconds)`:
  - Empty input => `(defaultSeconds, 0)`.
  - Otherwise delegates to `parseTimestamp`.
- `parseTimestamp(value)`:
  - Splits on `.`, parses seconds + optional fractional part.
  - Scales fractional digits to nanoseconds (pads via power-of-10 logic).
  - Accepts over/under-length fractional input with conversion behavior.

**Dependencies**
- Standard library only: `time`, `strings`, `strconv`, `fmt`, `math`.
- No external package calls in this file.

**Integration role**
- Acts as boundary normalization between CLI/user input flexibility and backend/API expectations for numeric timestamp formats.
- Prevents higher layers from duplicating time parsing logic and keeps accepted input forms centralized.

**Risks / edge cases**
- Fractional conversion uses `float64` + `math.Pow`; for very long fractional strings this can introduce precision/overflow risk and differs from strict truncation expectations.
- Comment says nanoseconds longer than 9 digits are truncated, but implementation scales based on `9-len(n)` (negative exponent for long inputs), effectively dividing, not explicit truncation logic.
- `parseInLocation` heuristic (`ContainsAny("zZ+")` + dash count) may misclassify unusual but valid inputs.
- Special-case duration excludes `"0"` from duration handling, so `"0"` is treated as timestamp path, not `reference` time.

**Study notes**
- Verify where `GetTimestamp` output is consumed to confirm required canonical format (`sec.nsec` vs raw Unix string pass-through).
- Compare behavior against Docker CLI docs/tests for accepted timestamp variants.
- Candidate hardening: replace float-based nanosecond scaling with string-based normalization (pad/truncate to 9 digits deterministically).

