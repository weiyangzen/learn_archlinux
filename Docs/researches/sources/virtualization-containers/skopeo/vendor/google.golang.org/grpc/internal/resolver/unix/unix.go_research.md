# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/resolver/unix/unix.go

Source group: `group-037727-060b0273dc14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/resolver/unix/unix.go`

**Purpose**
- Implements gRPC resolver builders for Unix socket dialing targets.
- Supports two schemes: `unix` and `unix-abstract`.
- Converts parsed resolver target URL into a single resolved address and pushes it to gRPC client connection state.

**Important symbols / configuration**
- `const unixScheme = "unix"` and `const unixAbstractScheme = "unix-abstract"`: registered resolver schemes.
- `type builder struct { scheme string }`: scheme-specific resolver builder.
- `(*builder).Build(...)`:
  - Rejects non-empty `target.URL.Host` (authority) as invalid.
  - Computes endpoint from `target.URL.Path`, falls back to `target.URL.Opaque` if path empty.
  - For `unix-abstract`, prefixes address with `@` (Go convention for abstract Unix sockets).
  - Wraps address with `networktype.Set(addr, "unix")` and calls `cc.UpdateState(...)`.
  - Returns `nopResolver` (no dynamic re-resolution).
- `(*builder).OverrideAuthority(...) string`: forces authority to `"localhost"`.
- `nopResolver`: no-op `ResolveNow` and `Close`.
- `init()`: registers both builders via `resolver.Register`.

**Dependencies**
- `google.golang.org/grpc/resolver`: resolver interfaces, target parsing outputs, state/address APIs.
- `google.golang.org/grpc/internal/transport/networktype`: attaches network type `"unix"` to resolved address.
- `fmt`: error formatting for invalid authority.

**Integration role**
- Loaded at init-time in vendored gRPC internals; contributes resolver plugins for Unix transports.
- Ensures dial targets using `unix://...` or `unix-abstract://...` resolve correctly despite historical parsing behavior changes noted in comments.
- Provides static, one-shot resolution suitable for local socket endpoints.

**Risks / edge cases**
- Strict authority check means any non-empty host in target URL fails resolution.
- Path/opaque fallback relies on parsed URL shape; malformed target forms may produce unexpected endpoints.
- `unix-abstract` uses `@` semantics specific to Go; cross-language expectations can differ (comment mentions C++ `\0` behavior).
- No refresh logic (`nopResolver`), so endpoint changes are not dynamically re-resolved.

**Study notes**
- The comment references gRPC parser transition (manual parsing to `url.Parse`); this file is compatibility-focused around that change.
- Key behavior to remember: abstract sockets are expressed by prefixing `@`, and all resolved addresses are explicitly tagged with network `"unix"`.

