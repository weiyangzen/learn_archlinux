# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolver/authorizer.go

Source group: `group-033689-98c80b19146f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolver/authorizer.go`

- **Purpose**
  - Implements registry auth orchestration for resolver requests: parses `WWW-Authenticate` challenges, fetches/caches auth state, and injects `Authorization` headers for Basic/Bearer flows.
- **Important symbols / config**
  - `authHandlerNS`: per-namespace cache of `authFetcher` and resolved hosts; keyed by `host/session`.
  - `dockerAuthorizer`: containerd-compatible authorizer (`Authorize`, `AddResponses`).
  - `authFetcher`: executes Basic/Bearer auth, caches scoped bearer tokens in `scopedTokens`.
  - `defaultExpiration = 60`: fallback token lifetime (seconds) when server omits expiry.
  - Scope helpers: `parseScopes`, `normalize`, `contains` for deterministic scope merging/containment checks.
- **Dependencies**
  - containerd docker auth stack: `docker`, `auth`, `remotes/errors`, `errdefs`.
  - BuildKit session auth APIs: `session`, `session/auth` (credentials, token authority, token fetch).
  - `flightcontrol.Group`: deduplicates concurrent token/host fetches.
- **Integration role**
  - Used by resolver hosts in `pool.go` to attach an authorizer to each registry host client.
  - Bridges BuildKit session credentials/token authority into containerd registry auth challenges.
- **Risks / edge cases**
  - Cache growth risk: `scopedTokens` and fetchers can grow with scope/session cardinality; cleanup is mostly external (`Pool.gc`).
  - Correctness depends on lock discipline (`muHandlers`) around `fetchers`; misuse elsewhere could race.
  - `insufficient_scope` handling is intentionally strict and can stop retries when old scopes already cover requested scopes.
  - Expiry uses 90% of server lifetime; clock skew or bad server timestamps can still cause token churn.
- **Study notes**
  - Auth flow is challenge-driven (`AddResponses` after 401-like responses), then header injection on subsequent requests.
  - Supports two credential modes for bearer: BuildKit token authority (`sessionauth.FetchToken`) and direct username/secret OAuth/token endpoints.
  - Includes GET-then-POST fallback behavior for registry quirks (Docker Hub/GCR/Artifactory compatibility paths).

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolver/pool.go`

- **Purpose**
  - Provides shared resolver pooling and auth namespace reuse across requests, with session-aware isolation for push scopes.
- **Important symbols / config**
  - `DefaultPool`, `Pool{m map[string]*authHandlerNS}`.
  - `GetResolver(...)`: builds cache key from normalized image name + `ScopeType`; includes session IDs when `Push=true`.
  - `gc()`: periodic cleanup every 5 minutes; evicts stale fetchers (>10m unused) and empty namespaces.
  - `Resolver`: wrapper around `remotes.Resolver` with session, local image store fallback, and resolve modes.
  - `ResolveMode{Default,ForcePull,PreferLocal}` and parsing/string mapping to protobuf attrs.
- **Dependencies**
  - containerd remotes/images/docker resolver stack.
  - distribution reference parsing (`ParseNormalizedNamed`).
  - BuildKit session manager/group + logging + solver pb attrs.
- **Integration role**
  - Central entry point for obtaining BuildKit-aware resolvers with shared auth/host caches.
  - Connects auth handling (`authorizer.go`) and registry host configuration (`resolver.go`) to pull/push operations.
  - Adds optional local image store short-circuit via `WithImageStore`.
- **Risks / edge cases**
  - Cache key policy is security-sensitive: push scopes isolated by session to avoid token leakage; pull scopes intentionally shared.
  - `Fetcher()` triggers a best-effort initial `Resolve` when counter is zero; hidden side effect can add network/auth latency.
  - Background GC uses `time.AfterFunc` recursively; long-running processes rely on this for memory/token cache hygiene.
- **Study notes**
  - `HostsFunc` memoizes host configs per domain via `flightcontrol`, then clones host slice to safely inject per-instance authorizer.
  - Local image lookup normalizes default tag to `latest` and validates digest when canonical ref is provided.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolver/resolver.go`

- **Purpose**
  - Builds registry host configuration from BuildKit registry config, including TLS material, insecure/plain-HTTP behavior, mirrors, and transport defaults.
- **Important symbols / config**
  - `NewRegistryConfig(map[string]config.RegistryConfig)`: returns `docker.RegistryHosts` callback with mirrors + defaults.
  - `fillInsecureOpts(...)`: applies TLS config, insecure skip-verify, and HTTP fallback behavior.
  - `loadTLSConfig(...)`: loads CAs and client cert/key pairs from explicit fields and `TLSConfigDir` auto-discovery (`*.crt`, `*.cert` + matching `.key`).
  - `newDefaultTransport()`: tuned HTTP transport; explicitly disables HTTP/2 via empty `TLSNextProto`.
  - `httpFallback`: tries HTTPS first, falls back to HTTP on TLS/port errors, and remembers fallback host.
- **Dependencies**
  - stdlib networking/TLS/x509/syscall/runtime.
  - containerd docker host abstractions.
  - BuildKit resolver config model + tracing transport wrapper.
- **Integration role**
  - Supplies the `docker.RegistryHosts` implementation consumed by pooled resolvers in `pool.go`.
  - Encodes operational policy for mirror usage, registry aliases (`docker.io` -> `registry-1.docker.io`), and secure/insecure dialing.
- **Risks / edge cases**
  - `InsecureSkipVerify` reduces TLS guarantees; correctness depends on explicit config intent.
  - Auto-loading cert dirs may silently skip unreadable/nonexistent dirs except non-permission/non-not-exist errors.
  - HTTP fallback can mask misconfigured TLS endpoints by transparently downgrading to HTTP for certain failures.
  - HTTP/2 disabled for performance reasons on push; may trade off multiplexing features.
- **Study notes**
  - Mirror hosts are pull/resolve only; primary registry host keeps push capability.
  - `tracing.NewTransport` wraps all clients/transports, so trace instrumentation is built-in at transport layer.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolver/utils.go`

- **Purpose**
  - Utility parser for registry mirror strings into `(host, path)` components.
- **Important symbols / config**
  - `extractMirrorHostAndPath(mirror string) (string, string)`: supports raw host input and URL-like input; trims trailing `/` from path.
- **Dependencies**
  - stdlib `net/url`, `fmt`, `strings`.
- **Integration role**
  - Used by `newMirrorRegistryHost` (`resolver.go`) to construct mirror `RegistryHost` with correct host and `/v2`-prefixed path.
- **Risks / edge cases**
  - On parse failure, returns original string as host and empty path; callers must tolerate malformed mirror values.
  - Does not validate scheme semantics beyond host/path extraction.
- **Study notes**
  - Uses second parse attempt with `//` prefix to handle host-only inputs like `mirror.example.com/ns`.

