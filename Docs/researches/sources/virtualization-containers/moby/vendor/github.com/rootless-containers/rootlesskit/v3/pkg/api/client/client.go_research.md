# Research: sources/virtualization-containers/moby/vendor/github.com/rootless-containers/rootlesskit/v3/pkg/api/client/client.go

Source group: `group-033910-da689cb2dc69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/rootless-containers/rootlesskit/v3/pkg/api/client/client.go`

### Purpose
Implements a small HTTP-over-UNIX-socket client for RootlessKit’s API (`v1`), exposing:
- daemon info retrieval (`Info`)
- port management (`AddPort`, `ListPorts`, `RemovePort`)

It wraps transport setup (`httputil.NewHTTPClient`) and presents a higher-level `Client` + `port.Manager` abstraction.

### Important symbols / configuration
- `type Client interface`
  - `HTTPClient() *http.Client`
  - `PortManager() port.Manager`
  - `Info(context.Context) (*api.Info, error)`
- `New(socketPath string) (Client, error)`
  - Builds HTTP client bound to UNIX socket path (no `unix://` prefix).
- `NewWithHTTPClient(hc *http.Client) Client`
  - Injects custom HTTP client.
- `type client struct`
  - Embeds `*http.Client`
  - `version string` hardcoded to `"v1"` (TODO for negotiation)
  - `dummyHost string` set to `"rootlesskit"` for URL construction.
- `type portManager struct { *client }`
  - Implements `port.Manager` methods via REST endpoints:
    - `POST /v1/ports`
    - `GET /v1/ports`
    - `DELETE /v1/ports/{id}`

### Dependencies
- Standard library: `net/http`, `context`, `encoding/json`, `fmt`, `bytes`
- Internal packages:
  - `pkg/api` (`api.Info`)
  - `pkg/httputil` (UNIX-socket HTTP client creation + response status validation)
  - `pkg/port` (`Spec`, `Status`, `Manager`)

### Integration role
This is the consumer-side adapter between callers (likely CLI/runtime control paths) and the RootlessKit API server. It centralizes request creation, context propagation, JSON marshal/unmarshal, and status checking, so higher layers interact with typed Go objects rather than raw HTTP.

### Risks / edge cases
- API version fixed to `"v1"`; no negotiation/fallback if server API changes.
- `dummyHost` is synthetic; code assumes transport ignores real DNS host (works for UNIX-socket HTTP, but tightly coupled to transport behavior).
- No retry/backoff/timeout policy here; behavior depends entirely on injected `http.Client`.
- JSON decoding is strict enough to fail on malformed responses; no partial recovery paths.
- No explicit request body size guards (generally acceptable for these small payloads).

### Study notes
- Error handling pattern is consistent: build request → attach context → `Do` → `defer Body.Close` → `httputil.Successful` → decode.
- `PortManager()` returns a fresh `portManager` wrapper each call; state is effectively shared through underlying `client`.
- Useful place to inspect next: server-side handlers for `/v1/info` and `/v1/ports*` to confirm schema/semantics of `port.Spec` and `port.Status`.

