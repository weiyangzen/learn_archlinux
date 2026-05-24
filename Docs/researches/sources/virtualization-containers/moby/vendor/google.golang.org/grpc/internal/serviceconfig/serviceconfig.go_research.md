# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/serviceconfig/serviceconfig.go

Source group: `group-034457-8c4e2c1511e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/serviceconfig/duration.go`

- **Purpose**
  - Defines `serviceconfig.Duration` as a `time.Duration` wrapper with protobuf-JSON-compatible duration encoding/decoding (`"123.456s"` style) for gRPC service config parsing.

- **Important symbols / configuration**
  - `type Duration time.Duration`: custom JSON behavior on top of Go duration.
  - `MarshalJSON()`: emits seconds with optional fractional nanos, trimming to protobuf JSON precision buckets (0/3/6/9 fractional digits).
  - `UnmarshalJSON()`: validates suffix `s`, optional sign, whole/fractional parsing, max 9 fractional digits, enforces protobuf max seconds (`315_576_000_000`), then converts to Go nanoseconds.
  - Saturation behavior: clamps over/underflow to `math.MaxInt64` / `math.MinInt64` duration bounds instead of failing.

- **Dependencies**
  - Stdlib only: `encoding/json`, `fmt`, `math`, `strconv`, `strings`, `time`.

- **Integration role**
  - Used by service-config structs that need duration fields parsed from JSON according to protobuf rules, while remaining compatible with Go runtime duration limits.

- **Risks / edge cases**
  - Input normalization is permissive in some cases (e.g., optional whole/fractional components as long as one has digits).
  - Overflow does not return error; it clamps. Callers expecting strict rejection must account for this.
  - Negative handling depends on sign plus parsed components; malformed edge strings are mostly guarded but worth fuzzing.

- **Study notes**
  - Compare behavior with protobuf `durationpb` canonicalization rules, especially formatting precision trimming and boundary handling.
  - Good candidate for table tests around: empty numeric parts, max proto seconds, >9 fractional digits, and Go duration overflow boundaries.

---

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/serviceconfig/serviceconfig.go`

- **Purpose**
  - Core internal types/utilities for parsing gRPC service config JSON, especially load-balancer selection/config and per-method retry/timeout/message-size settings.

- **Important symbols / configuration**
  - `BalancerConfig`:
    - Represents one chosen LB policy (`Name`) plus parsed LB config (`Config`).
    - `UnmarshalJSON()` consumes service-config `loadBalancingConfig` list in order and selects the first **registered** policy.
    - If selected policy config parse fails: entire service config invalid.
    - If no supported policy found: invalid (`error` with policy names).
  - `intermediateBalancerConfig []map[string]json.RawMessage`: temporary representation for ordered list parsing.
  - `MarshalJSON()` for `BalancerConfig`: writes a single-entry list; emits `{}` when `Config == nil`.
  - `MethodConfig`: method-level knobs (`WaitForReady`, `Timeout`, `MaxReqSize`, `MaxRespSize`, `RetryPolicy`), mostly pointer fields to model “unset vs set”.
  - `RetryPolicy`: max attempts, exponential backoff tuple, retryable status code set (`map[codes.Code]bool`).

- **Dependencies**
  - Stdlib: `encoding/json`, `fmt`, `time`.
  - gRPC internals/APIs: `balancer`, `codes`, `grpclog`, external `google.golang.org/grpc/serviceconfig` (for LB config interface types).

- **Integration role**
  - Bridges raw service-config JSON into runtime gRPC client behavior:
    - LB policy resolution via registered balancer builders/parsers.
    - Method-level defaults for timeout/failfast/message limits/retries.

- **Risks / edge cases**
  - Policy selection is order-sensitive; an unsupported earlier policy is skipped, but first supported one is authoritative.
  - Builders without `ConfigParser` accept only effectively empty config; non-empty config logs warning and still stops selection.
  - Error semantics are strict once a supported policy is chosen (bad config invalidates whole service config).

- **Study notes**
  - Track where `MethodConfig`/`RetryPolicy` are validated and enforced (this file defines shape, not full validation logic).
  - Review balancer registration lifecycle to understand when “no supported policies” can happen in real deployments.

