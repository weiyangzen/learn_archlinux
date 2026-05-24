# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/timetype/timestamp.go

Source group: `group-027934-570cc836fe52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/timetype/timestamp.go`

**Purpose**
- Normalizes user-provided time filters (`--since`, `--until` style inputs) into Unix timestamp strings and parses Unix timestamp strings back into `(seconds, nanoseconds)`.
- Supports three input families: Go durations, RFC3339-like timestamps, and raw Unix timestamps.

**Important symbols / configuration**
- `GetTimestamp(value, reference)`:
  - Tries `time.ParseDuration` first (except literal `"0"`), returning `reference - duration` as Unix seconds.
  - Chooses timestamp layout dynamically (`RFC3339`, local/no-zone variants, date-only variants) based on presence of `.`, `T`, timezone markers, and colon counts.
  - Uses `time.ParseInLocation` with `time.FixedZone(reference.Zone())` when no timezone is present.
  - On successful parse, returns `"secs.nine-digit-nanos"` via `fmt.Sprintf("%d.%09d", ...)`.
  - On parse failure, falls back to Unix timestamp validation via `parseTimestamp` unless input looks RFC3339-like (`-` present), in which case it returns parse error.
- Layout constants:
  - `rFC3339Local`, `rFC3339NanoLocal`, `dateWithZone`, `dateLocal`.
- `ParseTimestamps(value, def)`:
  - Empty input returns default seconds (`def`) and `0` nanos.
  - Otherwise delegates to `parseTimestamp`.
- `parseTimestamp(value)`:
  - Splits on `.`, parses seconds and optional fractional part.
  - Scales fractional digits to nanoseconds with `10^(9-len(nsStr))`.

**Dependencies**
- Standard library only: `fmt`, `math`, `strconv`, `strings`, `time`.
- Vendored/adapted from Moby Docker timestamp handling.

**Integration role**
- Shared utility in Podman/Buildah common vendor tree for CLI/API timestamp interoperability.
- Bridges flexible human input and backend-friendly Unix timestamp transport format.

**Risks / edge cases**
- `parseTimestamp` uses float math for nanos scaling; precision/truncation risk for long fractional strings.
- Fractional part longer than 9 digits is downscaled via `10^(negative)` float path; behavior is lossy and implicit.
- Negative Unix timestamps like `"-1"` can be misclassified as RFC3339-like (contains `-`) and error instead of falling back.
- Duration path returns integer seconds string, while RFC3339 path returns `secs.nanos`; output format is not fully uniform.
- Local parse uses fixed zone from `reference`, which may differ from intended historical DST behavior for parsed local dates/times.

**Study notes**
- Verify callers tolerate both `"secs"` and `"secs.nanos"` outputs.
- Add/inspect tests for:
  - Negative Unix seconds input.
  - >9-digit fractional input.
  - Date-only/local parsing around DST boundaries.
  - `"0"` duration special-case behavior.

