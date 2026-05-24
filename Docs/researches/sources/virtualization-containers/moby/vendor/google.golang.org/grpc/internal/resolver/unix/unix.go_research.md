# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/resolver/unix/unix.go

Source group: `group-034456-8f00973a5c9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/resolver/unix/unix.go`

### Purpose
Implements gRPC resolver builders for Unix domain socket targets, supporting both `unix` and `unix-abstract` schemes. It converts a parsed resolver target into a single `resolver.Address` and pushes it to the client connection state.

### Important symbols / configuration
- `const unixScheme = "unix"` and `const unixAbstractScheme = "unix-abstract"`: two registered resolver schemes.
- `type builder struct { scheme string }`: resolver builder parameterized by scheme.
- `(*builder).Build(...)`:
  - Rejects non-empty authority (`target.URL.Host`).
  - Derives endpoint from `target.URL.Path`, fallback `target.URL.Opaque`.
  - For `unix-abstract`, prefixes address with `@` (Go-specific abstract socket notation).
  - Wraps address with `networktype.Set(addr, "unix")`.
  - Calls `cc.UpdateState(...)` with one address, returns `nopResolver`.
- `(*builder).OverrideAuthority(...) string`: forces authority to `"localhost"`.
- `type nopResolver`: no-op `ResolveNow`/`Close`.
- `init()`: registers both builders globally via `resolver.Register(...)`.

### Dependencies
- Standard library: `fmt` (error formatting).
- gRPC internals/APIs:
  - `google.golang.org/grpc/resolver`
  - `google.golang.org/grpc/internal/transport/networktype`

### Integration role
- Acts as the resolver layer between gRPC dial target parsing and transport dialing for Unix sockets.
- Ensures resolved address carries network type `"unix"` so lower transport layers dial correctly.
- Vendor placement indicates Moby relies on this behavior from vendored gRPC code during local IPC-style gRPC connections.

### Risks / edge cases
- Strict authority check may fail targets that include host-like authorities unexpectedly.
- Endpoint extraction depends on URL parse shape (`Path` vs `Opaque`), reflecting historical compatibility concerns.
- Abstract socket handling is Go-runtime-specific (`@` convention); cross-language assumptions can mismatch.
- `cc.UpdateState(...)` return value/error is not handled in this version (if API returns error in some versions, behavior may differ).

### Study notes
- Comment references gRPC target parsing change around PR `#4817`; useful context for why `Path`/`Opaque` handling is explicit.
- `OverrideAuthority = "localhost"` is security/TLS-relevant behavior worth tracing where authority is consumed.
- Compare with non-Unix resolvers in vendored gRPC to understand consistency of `networktype.Set(...)` usage.

