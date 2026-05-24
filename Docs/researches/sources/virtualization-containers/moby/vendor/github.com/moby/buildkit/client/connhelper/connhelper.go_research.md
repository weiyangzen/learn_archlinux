# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/connhelper/connhelper.go

Source group: `group-033548-8d5498d9a797`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/connhelper/connhelper.go`

### Purpose
Provides a small registry-based extension point for BuildKit client connection logic, keyed by URL scheme. It lets scheme-specific helpers return a custom `ContextDialer` for remote daemon connections.

### Important symbols / configuration
- `var helpers map[string]func(*url.URL) (*ConnectionHelper, error)`
  - Global registry mapping URL scheme (e.g., `ssh`, etc.) to helper factory.
- `type ConnectionHelper`
  - Contains `ContextDialer func(ctx context.Context, addr string) (net.Conn, error)`.
  - Intended to be passed into gRPC dial options (`grpc.WithContextDialer`, per comment).
- `GetConnectionHelper(daemonURL string) (*ConnectionHelper, error)`
  - Parses URL.
  - Returns:
    - parse error if URL invalid,
    - `nil, nil` if no helper for scheme,
    - helper result otherwise.
- `Register(scheme string, fn ...)`
  - Installs/overwrites a helper in `helpers`.

### Dependencies
- Standard library only:
  - `context` (dial context)
  - `net` (`net.Conn`)
  - `net/url` (scheme parsing)

### Integration role
- Core hook point between BuildKit client URL handling and transport-specific dialing.
- Other files/packages are expected to call `Register(...)` (typically in `init`) for supported schemes.
- Callers of `GetConnectionHelper` must handle the “no helper” case (`nil, nil`) as normal fallback behavior.

### Risks / caveats
- Global mutable map with no synchronization:
  - Concurrent `Register`/reads can race if used dynamically.
- `Register` silently overwrites existing scheme handlers.
- URL parsing behavior affects helper selection; malformed or scheme-less inputs skip helper usage via parse or no-match paths.

### Study notes
- This file is intentionally minimal and policy-free: registration, lookup, and return semantics only.
- Key contract to remember: “not found” is not an error; it is `nil, nil`.
- To understand real behavior, inspect scheme-specific helper implementations that call `Register`.

