# Research: sources/virtualization-containers/moby/vendor/go.opencensus.io/internal/traceinternals.go

Source group: `group-034116-1494b74259f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/internal/internal.go`

- **Purpose**: Shared internal helpers for OpenCensus Go internals, focused here on exporter identity (`UserAgent`) and stable end-time calculation (`MonotonicEndTime`).
- **Important symbols/config**
  - `UserAgent`: global var built as `opencensus-go/<version>` via `opencensus.Version()`.
  - `MonotonicEndTime(start time.Time) time.Time`: computes `start + time.Since(start)` to preserve monotonic clock behavior for duration math.
- **Dependencies**
  - Stdlib: `fmt`, `time`
  - External: `go.opencensus.io` (version source)
- **Integration role**
  - Likely consumed by exporter code (UA header formatting) and tracing/stats timing paths that need monotonic-safe end times.
- **Risks / caveats**
  - `UserAgent` is package-global mutable state (`var`), so callers could overwrite it.
  - `MonotonicEndTime` assumes `start` has meaningful monotonic component; semantics degrade if `start` was deserialized/constructed without it.
- **Study notes**
  - This is a compatibility utility layer inside vendored OpenCensus internals, minimizing timing bugs from wall-clock adjustments.

---

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/internal/sanitize.go`

- **Purpose**: Normalize label/key strings to a constrained format (length-limited, alnum-only with `_` substitutions, safe prefixing rules).
- **Important symbols/config**
  - `const labelKeySizeLimit = 100`
  - `Sanitize(s string) string`:
    - returns as-is if empty
    - truncates to 100 bytes (`s[:100]`)
    - maps non-letter/digit runes to `_`
    - prefixes with `key_` if first rune is digit
    - prefixes with `key` if first char is `_`
  - `sanitizeRune(r rune) rune`: alnum passthrough, else `_`
- **Dependencies**
  - Stdlib: `strings`, `unicode`
- **Integration role**
  - Defensive preprocessing for metric/trace label keys before export/storage, enforcing backend-friendly key shape.
- **Risks / caveats**
  - Truncation is byte-based, not rune-based; can cut multibyte UTF-8 mid-sequence before mapping.
  - Comment typo (“trunacated”) indicates minor maintenance polish issues.
  - Only leading-char rules are enforced post-map; collisions can occur (`a-b` and `a_b` both normalize to `a_b`).
- **Study notes**
  - Behavior is deterministic and intentionally lossy; downstream systems should not rely on reversibility of sanitized keys.

---

### `sources/virtualization-containers/moby/vendor/go.opencensus.io/internal/traceinternals.go`

- **Purpose**: Internal trace-related shared types/flags, including local span-store controls and summary data shapes.
- **Important symbols/config**
  - `var Trace interface{}`: opaque hook for internal trace functionality (`TODO(#412): remove this`).
  - `var LocalSpanStoreEnabled bool`: feature flag for local span store behavior.
  - Data structs:
    - `BucketConfiguration` (`Name`, success/error max samples)
    - `PerMethodSummary` (`Active`, `LatencyBuckets`, `ErrorBuckets`)
    - `LatencyBucketSummary` (`MinLatency`, `MaxLatency`, `Size`)
    - `ErrorBucketSummary` (`ErrorCode`, `Size`)
- **Dependencies**
  - Stdlib: `time` (`time.Duration` in latency summaries)
- **Integration role**
  - Provides shared schema/flags for trace diagnostics/aggregation paths (especially local span store summaries and bucketed views).
- **Risks / caveats**
  - `Trace interface{}` is weakly typed global state; misuse/type assertions can fail at runtime.
  - Global booleans/interfaces can introduce race/synchronization concerns if mutated concurrently.
  - Presence of TODO suggests transitional API surface that may change/remove in upstream versions.
- **Study notes**
  - This file is mostly contract definitions; real behavior lives in other packages that populate/read these structs and globals.

