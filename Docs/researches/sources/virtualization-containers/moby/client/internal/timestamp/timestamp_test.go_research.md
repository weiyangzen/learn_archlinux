# Research: sources/virtualization-containers/moby/client/internal/timestamp/timestamp_test.go

Source group: `group-032360-0c160f7a3f48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/client/internal/timestamp/timestamp.go`

- **Purpose**
  - Normalizes CLI time inputs (duration, RFC3339-like strings, Unix timestamps) for Docker client filters like `--since` / `--until`.
  - Provides parsing back into `(seconds, nanoseconds)` for downstream `time.Unix(...)` usage.

- **Important symbols / configuration**
  - Layout constants: `rFC3339Local`, `rFC3339NanoLocal`, `dateWithZone`, `dateLocal`.
  - `GetTimestamp(value, reference)`:
    - Tries `time.ParseDuration` first (except literal `"0"`), returning `reference - duration` as Unix **seconds string**.
    - Chooses parse strategy:
      - `time.ParseInLocation` when no explicit zone markers (`Z`, `+`, or 3 dashes pattern).
      - `time.Parse` when zone is explicit.
    - Handles partial timestamp forms (`YYYY-MM-DDTHH`, `...:MM`, full seconds, optional nanos).
    - On successful time parse returns `"sec.nsec"` with 9-digit nanos.
    - On parse failure:
      - If input looks RFC3339-like (`-` present), returns parse error.
      - Else accepts numeric Unix timestamp via `parseTimestamp` and returns input unchanged.
  - `ParseTimestamps(value, defaultSeconds)`:
    - Empty input -> `(defaultSeconds, 0, nil)`.
    - Else delegates to `parseTimestamp`.
  - `parseTimestamp`:
    - Splits on first `.` and parses both parts as base-10.
    - Scales/truncates fractional part toward nanoseconds with `10^(9-len(frac))`.

- **Dependencies**
  - Standard library only: `fmt`, `math`, `strconv`, `strings`, `time`.

- **Integration role**
  - Client-side coercion layer between human CLI inputs and daemon API timestamp parameters.
  - Also a utility for reconstructing time values from string timestamps.

- **Risks / edge cases**
  - Mixed output shape in `GetTimestamp`: durations return seconds-only; parsed date/time returns `sec.nsec`.
  - `parseTimestamp` uses float math (`math.Pow` + `float64`), which can introduce precision risk for very long fractional strings.
  - Truncation of >9-digit fractional parts is implicit via scaling/truncation, not string-slice based.
  - `parseInLocation` heuristic (`ContainsAny("zZ+")` and dash count) is clever but brittle if novel input forms appear.

- **Study notes**
  - Key behavior is precedence: **duration > RFC3339-like > Unix numeric**.
  - Local-time interpretation depends on `reference` zone via `time.FixedZone(reference.Zone())`.
  - Error policy intentionally distinguishes malformed RFC3339-like strings from plain invalid text.

---

### `sources/virtualization-containers/moby/client/internal/timestamp/timestamp_test.go`

- **Purpose**
  - Regression coverage for accepted timestamp formats, timezone handling, duration handling, passthrough Unix timestamps, and parse failures.

- **Important symbols / cases**
  - `TestGetTimestamp`:
    - Verifies many partial/full RFC3339 variants (with/without zone, with nanos, partial hour/minute forms).
    - Validates date-only with zone offsets (`+00:00`, `-00:01`, `Z`).
    - Confirms Unix inputs are returned unchanged.
    - Confirms duration behavior against `now.Add(-duration).Unix()`.
    - Includes invalid forms (`...:0`, empty string, random text) expecting errors.
  - `TestParseTimestamps`:
    - Checks second-only and fractional parsing.
    - Confirms >9-digit fractional truncation behavior (e.g., `.0000000010` -> `1ns`, `.0000000009` -> `0ns`).
    - Validates error paths (`foo.bar`, `1136073600.bar`).
    - Confirms default-seconds behavior on empty input.

- **Dependencies**
  - Standard library: `testing`, `time`, `fmt`.

- **Integration role**
  - Locks down CLI parsing contract expected by other Docker client code paths using `GetTimestamp` / `ParseTimestamps`.

- **Risks / test gaps**
  - No direct tests for extreme-length fractional parts where float precision concerns may surface.
  - No explicit tests around non-UTC `reference` zone behavior beyond whatever environment/time setup implies.
  - No explicit negative Unix timestamp coverage.

- **Study notes**
  - Tests document intended quirks, especially:
    - permissive partial timestamp parsing,
    - passthrough behavior for numeric Unix strings,
    - nanosecond truncation semantics for long fractions.

