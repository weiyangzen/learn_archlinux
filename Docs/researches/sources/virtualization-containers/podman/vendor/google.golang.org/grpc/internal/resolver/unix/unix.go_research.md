# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/resolver/unix/unix.go

Source group: `group-035971-0811540fa8e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/resolver/unix/unix.go`

**Purpose**
- Implements gRPC internal resolvers for Unix domain socket targets.
- Registers two schemes: `unix` and `unix-abstract`.
- Converts parsed resolver target URLs into a single static `resolver.Address` and pushes it to `ClientConn`.

**Important symbols / configuration**
- `const unixScheme = "unix"` and `const unixAbstractScheme = "unix-abstract"`: resolver schemes exposed to gRPC.
- `type builder struct { scheme string }`: scheme-specific resolver builder.
- `(*builder).Build(...)`:
  - Rejects non-empty authority (`target.URL.Host`), enforcing local socket semantics.
  - Derives endpoint from `target.URL.Path`, fallback `target.URL.Opaque` (compatibility with historical target parsing behavior).
  - For `unix-abstract`, prefixes `@` to address (Go abstract-socket convention).
  - Wraps address with `networktype.Set(addr, "unix")` and calls `cc.UpdateState(...)`.
  - Returns `nopResolver` (no dynamic re-resolution).
- `(*builder).OverrideAuthority(...) string`: always returns `"localhost"`.
- `type nopResolver`: no-op `ResolveNow` and `Close`.
- `init()`: registers both builders via `resolver.Register(...)`.

**Dependencies**
- `google.golang.org/grpc/resolver`: resolver interfaces, target/state/address types, registration.
- `google.golang.org/grpc/internal/transport/networktype`: tags address with network type `"unix"`.
- `fmt`: error formatting for invalid authority.

**Integration role**
- Part of vendored gRPC internals used by Podman’s dependency graph.
- Enables dialing gRPC endpoints over Unix sockets (filesystem and abstract namespace) without DNS or service discovery.
- `OverrideAuthority("localhost")` likely supports authority-sensitive layers (e.g., credential/host checks) for non-hostname transports.

**Risks / edge cases**
- Strict authority validation may reject user-supplied targets that include host/authority even if otherwise parseable.
- Endpoint extraction depends on URL parse shape (`Path` vs `Opaque`); malformed/atypical URIs could resolve unexpectedly.
- `nopResolver` means no runtime endpoint updates; unsuitable for changing socket paths (by design).
- Abstract socket handling uses `@` convention; portability/interop assumptions differ from C/C++ `\0` prefix behavior (noted in comment).

**Study notes**
- This file is a compatibility bridge between old manual dial-target parsing and newer `url.Parse`-based resolver targets.
- Key behavior to remember: both schemes ultimately force transport network `"unix"` and emit exactly one address.

