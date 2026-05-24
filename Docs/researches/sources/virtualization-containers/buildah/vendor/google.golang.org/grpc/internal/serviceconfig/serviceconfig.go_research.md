# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/serviceconfig/serviceconfig.go

Source group: `group-028194-f67a512005af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/serviceconfig/duration.go`

**Purpose**
- Implements `serviceconfig.Duration` as a `time.Duration` wrapper with protobuf-JSON-compatible duration encoding/decoding (`"123.456s"` format).

**Important symbols / behavior**
- `type Duration time.Duration`: custom JSON handling around Go duration.
- `MarshalJSON()`:
  - Converts to seconds + nanos, preserves sign.
  - Emits fractional precision in protobuf style (0/3/6/9 digits after trimming trailing `000` groups).
  - Always serializes as quoted string with trailing `s`.
- `UnmarshalJSON()`:
  - Requires JSON string ending in `s`.
  - Supports optional `-`, optional integer/fractional parts (but at least one digit total).
  - Fractional part limited to 9 digits, padded to nanoseconds.
  - Enforces protobuf max seconds (`315_576_000_000`).
  - Clamps values outside Go `time.Duration` range to `math.MaxInt64` / `math.MinInt64` duration.

**Dependencies**
- Stdlib only: `encoding/json`, `fmt`, `math`, `strconv`, `strings`, `time`.

**Integration role**
- Shared parser/serializer for service config fields that are duration-typed, ensuring interop with gRPC/protobuf JSON contract while staying safe with Go duration bounds.

**Risks / edge cases**
- `if s[0] == '-'` assumes non-empty string after suffix check; malformed `"s"` still safe (index 0 exists), but empty string would fail earlier due to missing suffix.
- Range handling is saturating (clamp) rather than hard error for Go-duration overflow; callers must know this semantic.
- Decimal parsing is strict; nonconforming but human-typed durations fail fast.

**Study notes**
- Compare this behavior with official `durationpb` JSON rules to confirm exact compatibility expectations.
- If debugging config issues, inspect whether upstream values exceed protobuf limit vs Go limit (different checks).

---

### `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/serviceconfig/serviceconfig.go`

**Purpose**
- Defines core internal data structures and JSON handling for gRPC service config parsing, especially load-balancer policy selection and method/retry settings.

**Important symbols / configuration**
- `BalancerConfig`:
  - Fields: `Name`, `Config`.
  - `UnmarshalJSON()` processes `loadBalancingConfig` entries in order and picks first registered policy.
  - Validates each entry has exactly one `{policy: config}` pair.
  - If policy registered and implements `balancer.ConfigParser`, parses policy config.
  - If policy registered but no parser, accepts only `{}` silently (warns on non-empty config).
  - Errors when no supported policy exists in list.
- `MarshalJSON()` emits canonical one-entry array form.
- `MethodConfig`:
  - Per-method knobs: `WaitForReady`, `Timeout`, payload limits (`MaxReqSize`, `MaxRespSize`), `RetryPolicy`.
  - Pointer fields encode “unset vs explicitly set”.
- `RetryPolicy`:
  - Go-native struct for A6 retries: attempts, backoff params, and retryable status-code set (`map[codes.Code]bool`).

**Dependencies**
- Stdlib: `encoding/json`, `fmt`, `time`.
- gRPC internals/APIs:
  - `google.golang.org/grpc/balancer`
  - `google.golang.org/grpc/codes`
  - `google.golang.org/grpc/grpclog`
  - `google.golang.org/grpc/serviceconfig` (external LB config interface)

**Integration role**
- Acts as bridge between raw service config JSON and runtime gRPC client behavior:
  - LB policy resolution depends on balancer registry at runtime.
  - Parsed method/retry fields feed per-RPC defaults and retry machinery elsewhere in gRPC stack.

**Risks / edge cases**
- Behavior is registry-dependent: same JSON may be valid/invalid depending on compiled/registered balancers.
- First supported policy short-circuits evaluation; order in config materially changes behavior.
- Non-parser balancers may ignore non-empty config (only warning), which can mask misconfiguration.
- Invalid config for first supported policy fails whole service config, even if later policies might parse.

**Study notes**
- For runtime troubleshooting, inspect balancer registration timing and names (`balancer.Get(name)`).
- Cross-check how `MethodConfig` and `RetryPolicy` are validated/consumed in adjacent files; this file mostly defines structure and LB parse selection rules.

