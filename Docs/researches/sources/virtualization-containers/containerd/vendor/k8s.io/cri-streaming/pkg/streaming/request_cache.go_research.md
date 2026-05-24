# Research: sources/virtualization-containers/containerd/vendor/k8s.io/cri-streaming/pkg/streaming/request_cache.go

Source group: `group-029395-45cbf21ef252`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/k8s.io/cri-streaming/pkg/streaming/.import-restrictions`
- **Purpose**: Enforces a package-level import policy to keep `cri-streaming/pkg/streaming` independent from the monolithic `k8s.io/kubernetes` module.
- **Important config/symbols**:
  - `selectorRegexp: k8s[.]io/kubernetes`
  - `forbiddenPrefixes: ['']` (empty prefix effectively forbids all imports matching selector)
- **Dependencies**: Policy tooling in Kubernetes/containerd vendoring workflow (not runtime code).
- **Integration role**: Maintains clean layering so this library stays reusable outside kubelet internals.
- **Risks**: If bypassed/ignored in CI, forbidden coupling can creep in and break downstream consumers.
- **Study notes**: Treat this as an architectural boundary file, not functional behavior.

### `sources/virtualization-containers/containerd/vendor/k8s.io/cri-streaming/pkg/streaming/doc.go`
- **Purpose**: Package documentation anchor for `streaming`.
- **Important config/symbols**:
  - Declares package intent: “CRI server-side streaming interfaces and implementations.”
- **Dependencies**: None beyond Go package doc conventions.
- **Integration role**: Signals that this package is the server-side CRI streaming layer (exec/attach/port-forward support).
- **Risks**: No runtime risk; only drift risk if docs become stale.
- **Study notes**: Use this as the top-level semantic entry point before reading implementation files.

### `sources/virtualization-containers/containerd/vendor/k8s.io/cri-streaming/pkg/streaming/errors.go`
- **Purpose**: Centralizes streaming error construction and HTTP translation from gRPC-style errors.
- **Important symbols/configuration**:
  - `NewErrorTooManyInFlight()` → `codes.ResourceExhausted`
  - `WriteError(err, w)` maps:
    - `codes.NotFound` → `404`
    - `codes.ResourceExhausted` → `429` + `Retry-After` = `cacheTTL.Seconds()`
    - default → `500`
- **Dependencies**:
  - `google.golang.org/grpc/codes`
  - `google.golang.org/grpc/status`
  - `net/http`, `strconv`
  - package-level `cacheTTL` from `request_cache.go`
- **Integration role**: Bridges internal request-cache saturation/not-found semantics to client-facing HTTP behavior.
- **Risks**:
  - Tight coupling to global `cacheTTL`; changing TTL affects API retry semantics.
  - Defaulting unknown errors to `500` may hide distinguishable client errors if not wrapped as gRPC status.
- **Study notes**: Error surface is intentionally minimal; capacity pressure is modeled as temporary (`429` with retry hint).

### `sources/virtualization-containers/containerd/vendor/k8s.io/cri-streaming/pkg/streaming/request_cache.go`
- **Purpose**: Single-use token cache for exec/attach/port-forward requests, with TTL expiry and max in-flight limiting.
- **Important symbols/configuration**:
  - `cacheTTL = 1 * time.Minute`
  - `maxInFlight = 1000`
  - `tokenLen = 8`
  - `requestCache` with `tokens map[string]*list.Element`, age-ordered `ll *list.List`, `lock sync.Mutex`
  - `Insert(req)`, `Consume(token)`, `gc()`, `uniqueToken()`
- **Dependencies**:
  - stdlib: `container/list`, `crypto/rand`, `encoding/base64`, `sync`, `time`, `math`, `fmt`
  - `k8s.io/utils/clock` for testable time source
- **Integration role**: Core handshake mechanism: CRI RPC creates URL token; follow-up HTTP streaming call consumes token exactly once.
- **Risks**:
  - **Potential uniqueness-check bug**: `uniqueToken()` checks `c.tokens[encoded]` but returns `token := encoded[:tokenLen]`; map keys are inserted as truncated token, so collision check may be against wrong key form.
  - Hard cap (`maxInFlight`) can reject legitimate bursts under load.
  - TTL expiry can race slow clients, producing `404` after token issuance.
- **Study notes**:
  - GC is O(expired entries) thanks to age-ordered list.
  - One-shot consumption is a security and correctness feature (prevents token replay).

### `sources/virtualization-containers/containerd/vendor/k8s.io/cri-streaming/pkg/streaming/server.go`
- **Purpose**: Implements CRI streaming server lifecycle and HTTP endpoints for `exec`, `attach`, and `portforward`.
- **Important symbols/configuration**:
  - Interfaces: `Server`, `Runtime`
  - `Config` fields: `Addr`, `BaseURL`, timeouts, supported protocols, optional `TLSConfig`
  - `DefaultConfig`: 4h idle timeout + default protocol sets
  - `NewServer(config, runtime)`: builds REST routes (`GET`/`POST` on `/exec/{token}`, `/attach/{token}`, `/portforward/{token}`)
  - Validation: `validateExecRequest`, `validateAttachRequest`
  - Flow: `Get*` validates + caches request + returns tokenized URL
  - Serving: `Start(stayUp)` (only `stayUp=true` implemented), `Stop()`, `ServeHTTP`
  - Endpoint handlers consume token then call:
    - `remotecommandserver.ServeExec`
    - `remotecommandserver.ServeAttach`
    - `portforward.ServePortForward`
  - `criAdapter` maps CRI `Runtime` to remotecommand/portforward interfaces
- **Dependencies**:
  - Kubernetes CRI API: `k8s.io/cri-api/pkg/apis/runtime/v1`
  - streaming helpers: `k8s.io/cri-streaming/pkg/streaming/remotecommand`, `.../portforward`
  - routing: `github.com/emicklei/go-restful/v3`
  - gRPC status/codes, stdlib `net/http`, `net/url`, `tls`, etc.
- **Integration role**: This is the package’s orchestration hub connecting CRI RPC URL issuance to actual upgraded streaming sessions.
- **Risks**:
  - `stayUp=false` is unimplemented; callers relying on auto-shutdown behavior will fail.
  - Token cache behavior directly affects availability and 404 rates.
  - Validation blocks unsupported stream flag combinations (`TTY && Stderr`), which may surprise misconfigured clients.
  - Route path prefix derived from `path.Dir(BaseURL.Path)` can be subtle if `BaseURL.Path` is unusual.
- **Study notes**:
  - Two-phase interaction is key: RPC `Get*` first, HTTP stream second.
  - `BaseURL` host is updated from actual listener address, correctly handling `Addr` with port `0`.
  - Adapter intentionally ignores pod identity fields and maps container/podSandbox IDs into expected interfaces.

