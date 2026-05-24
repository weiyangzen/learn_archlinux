# Research: sources/virtualization-containers/moby/pkg/authorization/middleware_unix_test.go

Source group: `group-032787-2a09d8a56198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/pkg/authorization/api.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/pkg/authorization/api.go)
- Purpose: Defines authz plugin RPC method names plus the request/response wire structs shared between daemon and authorization plugins.
- Important symbols/config: `AuthZApiRequest`, `AuthZApiResponse`, `AuthZApiImplements`; `Request` and `Response`; `PeerCertificate` custom JSON marshal/unmarshal via PEM.
- Dependencies: `crypto/x509`, `encoding/pem`, `encoding/json`.
- Integration role: Core schema contract used by plugin adapter (`plugin.go`), auth flow (`authz.go`), and tests.
- Risks: `UnmarshalJSON` ignores `pem.Decode` nil case; malformed input can panic on `derBytes.Bytes` access.
- Study notes: `RequestHeaders` is flattened `map[string]string` (multi-value headers lose multiplicity); peer certs are serialized PEM bytes inside JSON.

### [sources/virtualization-containers/moby/pkg/authorization/api_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/pkg/authorization/api_test.go)
- Purpose: Validates `PeerCertificate` JSON roundtrip behavior.
- Important symbols/config: Creates self-signed cert, runs `MarshalJSON`/`UnmarshalJSON`, asserts `Subject.Country` and `IsCA`.
- Dependencies: crypto/x509/rsa/tls, `gotest.tools/v3/assert`.
- Integration role: Guards serialization compatibility for cert data passed to plugins.
- Risks: Does not test invalid PEM/JSON path, so the nil-deref edge in `UnmarshalJSON` is unprotected.
- Study notes: Uses real cert generation, so behavior mirrors real TLS certificate structure.

### [sources/virtualization-containers/moby/pkg/authorization/authz.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/pkg/authorization/authz.go)
- Purpose: Implements per-request authz context and plugin invocation for request and response phases.
- Important symbols/config: `Ctx`, `NewCtx`, `AuthZRequest`, `AuthZResponse`, `maxBodySize=4MiB`, `sendBody`, `headers`, `authorizationError`.
- Dependencies: `net/http`, `mime`, `url`, `regexp`, containerd logger, `ioutils.NewReadCloserWrapper`.
- Integration role: Main enforcement engine called by middleware; ANDs plugin allow decisions and forwards request/response metadata.
- Risks: Header flattening overwrites repeated header values; request body inspection limited to JSON and 4MiB; `ctx.authReq` must exist before response auth; regex compiled per call (`regexp.MatchString`) has avoidable overhead.
- Study notes: Body-size check is `Peek(maxBodySize+1)` and preserves downstream body stream; skips auth endpoint bodies and sensitive auth headers.

### [sources/virtualization-containers/moby/pkg/authorization/authz_unix_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/pkg/authorization/authz_unix_test.go)
- Purpose: End-to-end Unix-socket plugin tests plus unit tests for body limits, `sendBody`, and response modifier behavior.
- Important symbols/config: `authZPluginTestServer`, `createTestPlugin`, `recordingPlugin`, large matrix in `TestSendBody`, body-limit tests against `maxBodySize`.
- Dependencies: `httptest`, `gorilla/mux`, Docker plugin client (`pkg/plugins`), Unix sockets.
- Integration role: Verifies daemon<->plugin RPC contract and critical authz flow mechanics.
- Risks: Unix-only coverage (`!windows`); some error handling in test server ignores JSON unmarshal errors.
- Study notes: Confirms over-limit request is rejected while body remains readable; validates response override API (`OverrideHeader/Body/StatusCode`).

### [sources/virtualization-containers/moby/pkg/authorization/middleware.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/pkg/authorization/middleware.go)
- Purpose: HTTP middleware wrapper integrating authz checks around API handlers.
- Important symbols/config: `Middleware`, `SetPlugins`, `RemovePlugin`, `WrapHandler`; extracts TLS CN as `user`, method `"TLS"`.
- Dependencies: `sync.Mutex`, `net/http`, `plugingetter`, containerd logger.
- Integration role: Entry point in request pipeline; runs request auth before handler and response auth after handler using `ResponseModifier`.
- Risks: `getAuthzPlugins` returns underlying slice (no copy); concurrent plugin updates could expose shared backing array behavior; response auth error only returned when handler itself succeeded.
- Study notes: Re-reads plugin list after handler to handle runtime plugin disable/remove.

### [sources/virtualization-containers/moby/pkg/authorization/middleware_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/pkg/authorization/middleware_test.go)
- Purpose: Basic tests for middleware plugin initialization and response modifier basics.
- Important symbols/config: `TestMiddleware`, `TestNewResponseModifier`, helper `setAuthzPlugins`.
- Dependencies: `httptest`, `gotest.tools/assert`.
- Integration role: Smoke-level validation for middleware setup and response wrapper behavior.
- Risks: Minimal concurrency/edge-case coverage; helper mutates middleware internals directly under lock.
- Study notes: Asserts header serialization and flush path on `ResponseModifier`.

### [sources/virtualization-containers/moby/pkg/authorization/middleware_unix_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/pkg/authorization/middleware_unix_test.go)
- Purpose: Tests full middleware `WrapHandler` flow against a live Unix-socket authz plugin server.
- Important symbols/config: Deny/allow subtests via `server.replayResponse.Allow`; middleware plugin replacement via `setAuthzPlugins`.
- Dependencies: `context`, `httptest`, Unix-only build tag.
- Integration role: Confirms middleware correctly blocks/permits requests based on plugin result.
- Risks: Limited assertion depth (does not assert response mutation details here); no TLS-user extraction assertions.
- Study notes: Uses request URI containing `/auth`, which interacts with `sendBody` behavior (body likely skipped).

### [sources/virtualization-containers/moby/pkg/authorization/plugin.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/pkg/authorization/plugin.go)
- Purpose: Defines plugin interface and adapter to Docker plugin client with lazy initialization.
- Important symbols/config: `Plugin` interface, `newPlugins` dedupe logic, global getter (`SetPluginGetter`/`GetPluginGetter`), `authorizationPlugin.initPlugin` with `sync.Once`.
- Dependencies: `plugingetter`, `plugins.Client`, `sync`.
- Integration role: Abstraction layer used by middleware/auth context to call external authz plugins.
- Risks: In `initPlugin`, `a.SetName(plugin.Name())` executes before checking `e`; if `pg.Get` errors with nil `plugin`, possible panic; global `getter` has no synchronization.
- Study notes: `newPlugins` removes duplicate names and preserves first-seen order.

### [sources/virtualization-containers/moby/pkg/authorization/response.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/pkg/authorization/response.go)
- Purpose: Implements response-capture/modification wrapper so authz plugins can inspect/override daemon responses.
- Important symbols/config: `ResponseModifier` interface; `responseModifier` implementation; `maxBufferSize=64KiB`; `Override*`, `Raw*`, `FlushAll`, `Hijack`.
- Dependencies: `net/http`, `bufio`, `net`, `encoding/json`, containerd logger.
- Integration role: Used by middleware around handler; auth phase reads captured status/headers/body and can mutate them before flush.
- Risks: Header copy uses `Add` (can duplicate values on repeated flush cycles); buffering policy is chunked and not strict cap for single large writes; hijack path flushes buffered data before connection takeover.
- Study notes: `OverrideHeader` expects JSON-encoded `http.Header` shape (`map[string][]string`), matching tests.

