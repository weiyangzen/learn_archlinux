# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/auth/challenge/authchallenge.go

Source group: `group-033298-39873eb6b302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/auth/challenge/addr.go`

**Purpose**
- Normalizes URL host addressing for auth challenge keying by ensuring `host:port` form.
- Vendor-copied helper logic from Go `net/http` internals.

**Important symbols / configuration**
- `hasPort(s string) bool`: detects explicit port, including IPv6 bracketed host handling.
- `portMap`: default ports for `http` (`80`) and `https` (`443`).
- `canonicalAddr(url *url.URL) string`: returns `url.Host` with guaranteed `:port` suffix.

**Dependencies**
- Standard library: `net/url`, `strings`.
- Consumed by `normalizeURL` in `authchallenge.go`.

**Integration role**
- Provides stable endpoint canonicalization so challenge cache lookups don’t miss due to implicit vs explicit default ports.

**Risks**
- Unknown URL schemes are not in `portMap`; `canonicalAddr` can produce `host:` (empty port suffix).
- Assumes caller already validated URL semantics.

**Study notes**
- Behavior mirrors Go transport normalization pattern; useful to compare with current upstream `net/http` if debugging edge cases.

---

### `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/auth/challenge/authchallenge.go`

**Purpose**
- Parses `WWW-Authenticate` headers from `401 Unauthorized` responses and stores per-endpoint auth challenges.
- Exposes a `Manager` interface and a thread-safe in-memory implementation (`simpleManager`).

**Important symbols / configuration**
- `Challenge`: `{ Scheme string, Parameters map[string]string }`.
- `Manager` interface:
  - `GetChallenges(endpoint url.URL) ([]Challenge, error)`
  - `AddResponse(resp *http.Response) error`
- `NewSimpleManager()`: returns `simpleManager` with internal map.
- `normalizeURL(*url.URL)`: lowercases host and enforces canonical `host:port`.
- `simpleManager.Challenges map[string][]Challenge`: keyed by normalized full URL string.
- Parser pipeline:
  - `ResponseChallenges` (only parses on HTTP 401)
  - `parseAuthHeader`
  - `parseValueAndParams`
  - tokenization helpers: `skipSpace`, `expectToken`, `expectTokenOrQuoted`
- `octetTypes` init table marks RFC2616 token/space classes for efficient parsing.

**Dependencies**
- Standard library: `fmt`, `net/http`, `net/url`, `strings`, `sync`.
- Internal dependency: `canonicalAddr` from `addr.go`.

**Integration role**
- Sits between HTTP client responses and auth flow logic, caching challenges for future authenticated requests to same normalized endpoint.
- Non-401 responses effectively clear cached challenge state for that endpoint (`nil` stored).

**Risks**
- Cache key includes `Path`; challenges may fragment by path even on same registry host.
- Parser is strict; malformed header segment causes early return from `parseValueAndParams`, potentially dropping valid trailing data.
- Only `WWW-Authenticate` canonical key is read; relies on Go header canonicalization behavior.
- Unknown schemes/ports in normalization can create odd keys (`host:`) from `addr.go`.
- In-memory map has no eviction/TTL; lifecycle depends on manager instance scope.

**Study notes**
- RFC reference in comments is older (`2617`/`2616`); modern auth spec lineage is RFC 7235/9110, useful when checking interoperability.
- Good file to trace when auth negotiation fails after 401s: inspect normalized URL keys and raw header parse outcomes.

