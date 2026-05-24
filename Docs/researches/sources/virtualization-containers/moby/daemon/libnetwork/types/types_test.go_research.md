# Research: sources/virtualization-containers/moby/daemon/libnetwork/types/types_test.go

Source group: `group-032602-3e0bada8fb1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/types/types.go`

**Purpose**
- Defines shared foundational types and helpers used across `libnetwork`: protocol/port models, IP/network utilities, route/stat structs, and error classification/constructors.

**Important symbols and configuration**
- `IPFamily` constants map directly to syscall address families: `IP`, `IPv4`, `IPv6`.
- Transport and port modeling:
  - `Protocol` (`ICMP`, `TCP`, `UDP`, `SCTP`) with `String()` and `ParseProtocol()`.
  - `TransportPort` and `PortBinding` (+ `HostAddr()`, `Copy()`, `Equal()`, `String()`).
- IP/network helpers:
  - `GetIPNetCopy`, `GetIPNetCanonical`, `CompareIPNet`, `ParseCIDR`.
  - `compareIPMask` (core compatibility gate for mixed IPv4 / v4-in-v6 forms).
  - `GetHostPartIP`, `GetBroadcastIP`.
- Routing/stats:
  - `RouteType` (`NEXTHOP`, `CONNECTED`), `StaticRoute.Copy()`.
  - `InterfaceStatistics` and printable `String()`.
- Error model:
  - Marker interfaces: `MaskableError`, `InternalError`.
  - Constructors wrapping Moby errdefs (`InvalidParameterErrorf`, `NotFoundErrorf`, etc.).
  - Internal concrete error types: `internal`, `maskInternal`.

**Dependencies**
- Stdlib: `net`, `syscall`, `bytes`, `strconv`, `strings`, `fmt`, `slices`.
- External:
  - `github.com/ishidawataru/sctp` for SCTP host address materialization.
  - `github.com/moby/moby/v2/errdefs` for canonical error typing/wrapping.

**Integration role**
- Acts as a cross-package contract layer: other libnetwork components can pass/compare addresses and routes consistently, and emit errors with standardized semantics consumed by higher layers (daemon/API translation).

**Risks / edge cases**
- `ParseProtocol()` returns `0` for unknown strings; if not validated by caller, unknown protocol may propagate silently.
- `PortBinding.String()` omits unset fields by design; downstream parsers must tolerate multiple string shapes.
- `compareIPMask` only accepts specific v4-in-v6 mask prefix forms; non-conventional masks are rejected (good for safety, but strictness can surprise callers).
- SCTP path depends on platform/library support (noted as unsupported on Windows in comments).

**Study notes**
- Key design pattern: copy-on-read via `slices.Clone` to avoid aliasing mutable `net.IP` / `net.IPMask`.
- Important semantic distinction: `ParseCIDR()` preserves the input host IP (`ipNet.IP = ip`) rather than network base; this is intentional and tested.
- Error constructors split “API-visible typed errors” (errdefs) vs “internal marker errors” (`InternalError` / `MaskableError`).

---

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/types/types_test.go`

**Purpose**
- Validates core behavior of error constructors and IP/mask utility functions in `types.go`, especially tricky mixed-representation IP logic.

**Important symbols and coverage**
- `TestErrorConstructors`:
  - Confirms message formatting and type classification via containerd errdefs predicates (`IsInvalidArgument`, `IsNotFound`, etc.).
  - Verifies marker-interface behavior for `InternalError` and `MaskableError`.
- `TestCompareIPMask`:
  - Exercises valid/invalid combinations across:
    - IPv4, IPv4-in-IPv6, IPv6.
    - Conventional and non-conventional masks.
- `TestGetHostPartIP` and `TestGetBroadcastIP`:
  - Verifies bitwise host/broadcast calculations and error surfaces for incompatible IP/mask inputs.
- `TestParseCIDR`:
  - Confirms `ParseCIDR` keeps host bits in `IP` while carrying parsed mask.

**Dependencies**
- Test libs: `gotest.tools/v3/assert`, `gotest.tools/v3/assert/cmp`.
- Error-type checks use `github.com/containerd/errdefs` predicates; implies Moby errdefs wrappers remain compatible with containerd-style classification.

**Integration role**
- Serves as behavioral contract for network-address normalization and error taxonomy; protects callers that rely on exact compatibility/error semantics in routing, endpoint config, and daemon error handling.

**Risks / gaps**
- No explicit tests for `PortBinding.String()`, `PortBinding.HostAddr()`, `Protocol.String()/ParseProtocol()` unknown-value roundtrips, or `StaticRoute.Copy()` deep-copy guarantees.
- Compatibility assumption between `moby/errdefs` wrapping and `containerd/errdefs` predicates is indirectly tested; future changes in wrapping behavior could break classification unexpectedly.

**Study notes**
- Tests intentionally include malformed masks to enforce strict compatibility checks; this is a strong signal that rejecting ambiguous representations is expected behavior.
- IPv4 representation subtleties (`net.IPv4(...)[12:]` vs full 16-byte form) are central to this module’s correctness.

