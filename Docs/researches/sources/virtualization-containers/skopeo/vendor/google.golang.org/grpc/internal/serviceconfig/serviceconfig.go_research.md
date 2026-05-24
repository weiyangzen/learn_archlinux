# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/serviceconfig/serviceconfig.go

Source group: `group-037728-37bcedc18182`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/serviceconfig/duration.go`

- **Purpose**
  - Defines `serviceconfig.Duration` (alias of `time.Duration`) with protobuf-JSON-compatible duration encoding/decoding (`"Xs"` with fractional seconds), matching gRPC service config expectations.

- **Important symbols / behavior**
  - `type Duration time.Duration`: custom JSON wire behavior.
  - `MarshalJSON()`:
    - Emits quoted seconds string with `s` suffix.
    - Normalizes fractional precision to `0/3/6/9` digits by trimming trailing zero groups.
    - Handles negative sign separately from sec/ns split.
  - `UnmarshalJSON()`:
    - Requires string ending in `s`; supports optional sign and optional whole/fractional parts.
    - Rejects malformed forms (missing `s`, too many decimals, >9 fractional digits, no numeric content).
    - Enforces protobuf max seconds (`315_576_000_000`).
    - Converts to nanoseconds and **saturates** to Go `time.Duration` min/max on overflow instead of erroring.

- **Dependencies**
  - Stdlib only: `encoding/json`, `fmt`, `math`, `strconv`, `strings`, `time`.

- **Integration role**
  - Shared parsing primitive for service config fields that carry durations (e.g., retry backoffs/timeouts in config JSON).

- **Risks / edge cases**
  - Saturation to `math.MaxInt64/MinInt64` may hide overflow intent (no explicit overflow error).
  - Empty string would panic at `s[0]` if suffix check didn’t fail first; current suffix check prevents that in practice.
  - Negative fractional handling relies on sec/ns sign normalization and later recomposition; worth regression tests around boundary values.

- **Study notes**
  - Compare accepted syntax here with protobuf duration JSON spec details (especially permissiveness around missing whole/fractional parts).
  - Boundary tests: max protobuf seconds, max/min `time.Duration`, fractional precision trimming/expansion.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/serviceconfig/serviceconfig.go`

- **Purpose**
  - Core internal types/utilities for parsing gRPC service config structures: load balancer policy selection/config, per-method settings, and retry policy model.

- **Important symbols / configuration**
  - `BalancerConfig`:
    - Fields: `Name`, `Config`.
    - JSON shape is a one-entry object inside a list (`[{ "policy": {...} }]`).
    - `UnmarshalJSON()` walks policies in order and picks first registered balancer.
    - If chosen policy config parsing fails => whole service config invalid.
    - If none registered => invalid config.
  - `intermediateBalancerConfig []map[string]json.RawMessage`:
    - Preserves raw LB policy config blobs for deferred parse by balancer-specific parser.
  - `MethodConfig`:
    - Optional pointers for `WaitForReady`, `Timeout`, `MaxReqSize`, `MaxRespSize`, `RetryPolicy`.
    - Pointer usage distinguishes “unset” vs explicit zero/false.
  - `RetryPolicy`:
    - Go-native representation of A6 retry config (attempts, backoff tuple, retryable status-code set).

- **Dependencies**
  - Stdlib: `encoding/json`, `fmt`, `time`.
  - gRPC packages: `balancer`, `codes`, `grpclog`, external `serviceconfig` types.

- **Integration role**
  - Sits at service-config ingestion boundary:
    - Decodes resolver-provided JSON config.
    - Bridges generic JSON into registered balancer parsers.
    - Supplies typed method/retry settings for client behavior.

- **Risks / edge cases**
  - Unknown LB policies are skipped silently until a supported one appears; ordering therefore materially affects effective policy.
  - Balancer without `ConfigParser` accepts only `{}` meaningfully; non-empty config only logs warning.
  - Validation for `RetryPolicy` constraints is documented but not enforced in this file (likely elsewhere), so invalid structs could exist if unchecked upstream.

- **Study notes**
  - Trace where `MethodConfig` and `RetryPolicy` are validated/applied to confirm hard guarantees.
  - Review resolver/service-config pipeline to see how `BalancerConfig.UnmarshalJSON` errors propagate and fail channel setup.

