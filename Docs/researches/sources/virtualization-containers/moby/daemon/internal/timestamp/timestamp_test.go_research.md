# Research: sources/virtualization-containers/moby/daemon/internal/timestamp/timestamp_test.go

Source group: `group-032499-69f383ca861d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/timestamp/timestamp.go`

**Purpose**
- Central parser for daemon time filters (notably `--since` / `--until` in `docker logs` and `docker events`).
- Accepts three input families in order: Go duration, RFC3339-like datetime variants, then Unix timestamp (`seconds[.fraction]`).
- Normalizes outputs to UTC for stable downstream comparisons.

**Important symbols / configuration**
- Layout constants:
  - `rFC3339Local`, `rFC3339NanoLocal`: local-time variants without explicit zone.
  - `dateWithZone`, `dateLocal`: date-only parsing with/without zone.
- `Parse(value, reference)`:
  - Rejects empty/whitespace-only input.
  - Duration path: parses with `time.ParseDuration`; computes `reference.Add(-d)`.
  - RFC3339 path: dynamically selects format based on `.`, `T`, colon count, and zone hints (`Z`, `+`, dash-count heuristic).
  - Uses `ParseInLocation` with `time.FixedZone(reference.Zone())` when no explicit zone is present.
  - Falls back to Unix timestamp parsing when RFC-like parse fails and input lacks `-`.
- `ParseUnixTimestamp(value)`:
  - Public strict unix parser wrapper; empty string returns zero time without error.
- `parseTimestamp(value)`:
  - Splits `seconds` and fractional part.
  - Validates seconds via `strconv.ParseInt`.
  - Fraction handling: digits-only, max 20 chars, truncate/pad to 9 digits (nanosecond precision), UTC output.

**Dependencies**
- Standard library only: `errors`, `fmt`, `strconv`, `strings`, `time`.

**Integration role**
- Sits in daemon internal path, likely reused by APIs/CLI handlers that need unified timestamp semantics and backward-compatible parsing behavior.
- Provides both mixed-format parsing (`Parse`) and strict Unix parser (`ParseUnixTimestamp`) for different call sites.

**Risks / edge behaviors**
- Heuristic `parseInLocation` (`Count("-") != 3`) is subtle; malformed strings may route into unexpected format branches.
- `Parse` intentionally does **not** trim non-empty input before numeric parsing; `" 113..."` fails (strictness may surprise callers).
- Duration special-case `value != "0"` means bare `"0"` is *not* treated as duration zero and falls to other parsers.
- Local-time parsing depends on `reference` zone, so same input can map to different absolute times by caller context.
- Fractional unix part >9 digits truncates (not rounds), potentially losing precision silently (by design).

**Study notes**
- Good example of compatibility-oriented parser layering: permissive input forms but explicit UTC normalization.
- Test mentally with ambiguous forms (`YYYY-MM-DDTHH`, zone/no-zone, long fractions) to understand branch selection.
- Distinguish API semantics:
  - `Parse`: multi-format + duration-relative.
  - `ParseUnixTimestamp`: unix-only + empty allowed.

---

### `sources/virtualization-containers/moby/daemon/internal/timestamp/timestamp_test.go`

**Purpose**
- Table-driven verification of parsing matrix for both public entry points:
  - `timestamp.Parse`
  - `timestamp.ParseUnixTimestamp`
- Locks behavior around accepted shorthand formats, normalization, and error surfaces.

**Important coverage**
- `TestParse`:
  - RFC3339 variants: full, partial (`T15`, `T15:04`), date-only, explicit `Z`/offset/no-zone, nanos.
  - Invalid RFC fragments (e.g., malformed second/minute fields).
  - Unix timestamps including max accepted fractional length (20) and overflow rejection.
  - Duration semantics relative to fixed `now` (including negative duration producing future time).
  - Strict invalid inputs: whitespace-padded numerics, mixed junk, empty string.
- `TestParseUnixTimestamp`:
  - Seconds only, empty fraction (`"1136073600."`), padding/truncation behavior, invalid numeric/fraction forms, empty input returns zero time.

**Dependencies**
- `testing`, `time`.
- Assertion stack: `gotest.tools/v3/assert` and `gotest.tools/v3/assert/cmp`.

**Integration role**
- Serves as executable contract for daemon timestamp parsing compatibility.
- Protects CLI/API user-facing parsing behavior against regressions during refactors.

**Risks / gaps**
- No explicit tests for non-UTC `reference` zone in `ParseInLocation` path (zone-dependent behavior could regress unnoticed).
- No tests for extremely large/negative unix seconds bounds (`time.Unix` edge cases).
- No explicit assertions on exact error text/classes; good for flexibility, but weaker for diagnostics stability.

**Study notes**
- This test file is the fastest way to infer accepted input grammar.
- The strict whitespace-failure cases indicate intentional non-trimming beyond empty-check.
- The truncation/padding assertions document precision policy better than comments alone.

