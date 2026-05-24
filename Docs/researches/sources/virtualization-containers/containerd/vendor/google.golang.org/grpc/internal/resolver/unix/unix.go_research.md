# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/resolver/unix/unix.go

Source group: `group-029239-e62b68ec920c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/resolver/unix/unix.go`

### Purpose
Implements gRPC internal resolvers for Unix domain socket targets, covering both `unix` and `unix-abstract` schemes. It converts a parsed resolver target into a single resolved `resolver.Address` and pushes it to gRPC’s client connection state.

### Important symbols and configuration
- `const unixScheme = "unix"` / `unixAbstractScheme = "unix-abstract"`: registered resolver schemes.
- `type builder struct { scheme string }`: scheme-specific resolver builder.
- `(*builder).Build(...)`:
  - Rejects non-empty authority (`target.URL.Host`), enforcing local socket semantics.
  - Derives endpoint from `target.URL.Path`, fallback to `target.URL.Opaque` (compatibility with URL parsing changes).
  - For `unix-abstract`, prefixes `@` to address (Go abstract namespace convention).
  - Wraps address with `networktype.Set(addr, "unix")` and calls `cc.UpdateState(...)`.
  - Returns `nopResolver` (no background watch/re-resolution logic).
- `(*builder).OverrideAuthority(...) string`: always `"localhost"`.
- `type nopResolver`: no-op `ResolveNow` and `Close`.
- `init()`: registers both scheme builders globally via `resolver.Register`.

### Dependencies
- `google.golang.org/grpc/resolver`: resolver APIs (`Target`, `ClientConn`, `Address`, `State`, registration).
- `google.golang.org/grpc/internal/transport/networktype`: tags address with network type (`"unix"`).
- `fmt`: error formatting for invalid authority.

### Integration role
This file is part of vendored gRPC internals used by containerd’s dependency tree. It enables dial targets like Unix sockets to resolve correctly inside gRPC transport setup, ensuring the connection layer gets a properly typed Unix address.

### Risks / edge cases
- No endpoint validation beyond empty/non-empty host; malformed paths propagate downstream.
- `cc.UpdateState(...)` return value is ignored; potential missed error handling if API behavior changes.
- `nopResolver` means no dynamic updates; suitable for static Unix socket endpoints only.
- Abstract socket behavior is Go-specific (`@` convention), with comment noting cross-language difference from C++ (`\0` prefix).

### Study notes
- Key compatibility detail: uses `target.URL.Path`/`Opaque` because older manual parsing behavior stripped leading `/`, which breaks Unix socket paths.
- `OverrideAuthority` to `"localhost"` avoids authority ambiguity for non-TCP schemes.
- Good reference point for how gRPC resolvers can be one-shot state updaters when endpoint discovery is static.

