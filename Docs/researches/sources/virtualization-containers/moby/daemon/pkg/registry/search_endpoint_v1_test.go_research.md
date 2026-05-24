# Research: sources/virtualization-containers/moby/daemon/pkg/registry/search_endpoint_v1_test.go

Source group: `group-032634-54a447a24998`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/pkg/registry/auth.go`
- **Purpose:** V2 auth plumbing for login/search, credential-store adapters, registry ping challenge parsing, and auth-config resolution.
- **Important symbols/config:** `AuthClientID="docker"`, `loginCredentialStore` (mutable token sink), `staticCredentialStore` (read-only creds), `loginV2`, `v2AuthHTTPClient`, `PingV2Registry`, `resolveAuthConfig`, `ConvertToHostname`.
- **Dependencies:** Docker distribution auth/challenge/transport packages, Moby `registry.AuthConfig`, shared `Headers`, `newTransport`, and `translateV2AuthError`.
- **Integration role:** Used by `Service.Auth` and search path needing token-capable clients; bridges daemon auth config into distribution client handlers.
- **Risks:** No retry/backoff; auth failure handling is status-code coarse; `resolveAuthConfig` legacy key matching may select unexpected creds if multiple legacy keys normalize to same host.
- **Study notes:** `loginV2` copies auth config so `SetRefreshToken` updates are returned via `credentialAuthConfig.IdentityToken`.

## `sources/virtualization-containers/moby/daemon/pkg/registry/auth_test.go`
- **Purpose:** Verifies auth-config resolution behavior.
- **Important coverage:** Official index resolves to `IndexServer` credentials; private/non-official should not auto-resolve to official creds; full URL/scheme/path legacy keys resolve via hostname normalization.
- **Integration role:** Guards backward compatibility for credential lookup across old/new config key formats.
- **Risks/gaps:** Focused on username/password equality only; no tests for identity-token precedence/collisions.

## `sources/virtualization-containers/moby/daemon/pkg/registry/config.go`
- **Purpose:** Registry service configuration model and validation (mirrors, insecure registries, security classification).
- **Important symbols/config:** Docker Hub constants (`IndexName`, `IndexServer`, `DefaultV2Registry`), `ServiceOptions`, `loadMirrors`, `loadInsecureRegistries`, `isSecureIndex`, `isCIDRMatch`, `ValidateMirror`, `ValidateIndexName`, `getAuthConfigKey`.
- **Dependencies:** `reference.DomainRegexp`, `netip`, DNS via `lookupIP`, rootless/runtime OS checks, logging.
- **Integration role:** Core config source for endpoint lookup (`service_v2.go`), auth keying (`auth.go`), and search index security.
- **Risks:** Runtime DNS lookup in `isCIDRMatch` can be slow/non-deterministic; insecure registry scheme stripping warns but still accepts transformed value; host/port validation edge cases depend on regex+`net.ParseIP`.
- **Study notes:** Loopback CIDRs are always appended, making localhost insecure by default unless overridden by explicit index config semantics.

## `sources/virtualization-containers/moby/daemon/pkg/registry/config_test.go`
- **Purpose:** Validates mirror/index parsing and service-config construction error typing.
- **Important coverage:** Mirror normalization and rejection cases; insecure registry parsing (CIDR, IPv4/IPv6, scheme handling); `newServiceConfig` success/failure paths; index-name normalization and hyphen boundary checks.
- **Integration role:** Regression safety for daemon config UX and `InvalidArgument` errdefs behavior.
- **Risks/gaps:** Does not deeply test duplicate mirror dedup order or DNS-driven CIDR behavior.

## `sources/virtualization-containers/moby/daemon/pkg/registry/errors.go`
- **Purpose:** Error translation/wrapping into typed error categories.
- **Important symbols:** `translateV2AuthError`, wrappers `unauthorizedErr`, `invalidParameterErr`, `systemErr`, `errUnknown`.
- **Dependencies:** distribution `errcode`, `url.Error`, `pkg/errors`.
- **Integration role:** Standardizes error class signals consumed by callers (`cerrdefs.IsUnauthorized`, `IsInvalidArgument`, etc.).
- **Risks:** `translateV2AuthError` only handles a narrow unauthorized shape (`url.Error` + distribution code), so some auth failures stay untyped.

## `sources/virtualization-containers/moby/daemon/pkg/registry/registry.go`
- **Purpose:** TLS/cert loading and base HTTP transport/header helpers for registry traffic.
- **Important symbols/config:** `hostCertsDir`, `newTLSConfig`, `loadTLSConfig`, `Headers`, `newTransport`.
- **Dependencies:** system cert pool, cert/key files in `CertsDir()/host`, `otelhttp` instrumentation.
- **Integration role:** Shared transport/TLS foundation for v1/v2 endpoint clients and auth/search calls.
- **Risks:** Cert directory parse errors surface as invalid-parameter; `AppendCertsFromPEM` return value ignored (bad PEM may silently not extend roots).

## `sources/virtualization-containers/moby/daemon/pkg/registry/registry_mock_test.go`
- **Purpose:** Shared mock HTTP/HTTPS registry test server and handlers.
- **Important symbols:** `testHTTPServer`, `testHTTPSServer`, `/v1/_ping`, `/v1/search`, `/v2/version` handlers.
- **Integration role:** Fixture layer reused by registry/search endpoint tests.
- **Risks/gaps:** Mock behavior is simplified and not token-auth complete (noted elsewhere).

## `sources/virtualization-containers/moby/daemon/pkg/registry/registry_test.go`
- **Purpose:** High-level behavior tests for mirror endpoint selection and secure/insecure classification.
- **Important coverage:** Pull includes mirrors, push excludes mirrors; many `isSecureIndex` scenarios with mocked DNS.
- **Integration role:** Validates interplay between service config and endpoint lookup logic.
- **Risks/gaps:** DNS mock is deterministic; real resolver failures/timeouts not exercised.

## `sources/virtualization-containers/moby/daemon/pkg/registry/search.go`
- **Purpose:** Registry search API implementation with filter parsing and result post-filtering.
- **Important symbols/config:** `acceptedSearchFilterTags`, `Service.Search`, `searchUnfiltered`, `splitReposSearchTerm`, `newIndexInfo`, `defaultSearchLimit`, `searchRepositories`.
- **Dependencies:** internal `filters.Args`, v1 endpoint builder, optional v2 auth client for tokenized search scope.
- **Integration role:** User-facing search path; ties config/index security/auth into actual HTTP calls.
- **Risks:** Still v1 endpoint-centric for search; `is-automated` forced false (intentional compatibility) may surprise old clients; limit hard-clamped `[1,100]`.

## `sources/virtualization-containers/moby/daemon/pkg/registry/search_endpoint_v1.go`
- **Purpose:** Build/validate v1 search endpoints, ping behavior, redirect header policy.
- **Important symbols:** `newV1Endpoint`, `newV1EndpointFromStr`, `trimV1Address`, `v1Endpoint.ping`, `trustedLocation`, `addRequiredHeadersToRedirectedRequests`.
- **Dependencies:** shared TLS/transport helpers, `IndexServer` special-case, JSON/body/header ping interpretation.
- **Integration role:** Critical compatibility layer for legacy search flows and auth header safety across redirects.
- **Risks:** HTTP fallback enabled for insecure registries; trusted redirect allowlist is fixed to `docker.com`/`docker.io`; v1-only logic is legacy by design.

## `sources/virtualization-containers/moby/daemon/pkg/registry/search_endpoint_v1_test.go`
- **Purpose:** Tests endpoint normalization, ping semantics, v2 rejection, auth-header forwarding rules on redirects.
- **Important coverage:** Secure vs insecure endpoint behavior; parse matrix (`/v1`, bare host, `/v2` error); trusted-location authorization propagation.
- **Integration role:** Protects security-sensitive redirect logic and endpoint fallback behavior.
- **Risks/gaps:** Does not deeply validate mixed proxy/TLS edge cases.

## `sources/virtualization-containers/moby/daemon/pkg/registry/search_session.go`
- **Purpose:** v1 auth transport that injects Basic/Token auth and tracks modified requests for cancellation.
- **Important symbols:** `authTransport`, `RoundTrip`, `CancelRequest`, `authorizeClient`, `onEOFReader`.
- **Dependencies:** `trustedLocation` redirect policy, cookie jar, shared endpoint ping.
- **Integration role:** Authentication middleware for v1-style registry/search flows and v2->v1 fallback behavior.
- **Risks:** `token` field is read/written without explicit mutex protection, so concurrent `RoundTrip` access may race; relies on `Referer` heuristic to detect redirects.

## `sources/virtualization-containers/moby/daemon/pkg/registry/search_test.go`
- **Purpose:** End-to-end-ish search behavior tests (success, error typing, filter semantics, index-info derivation).
- **Important coverage:** `searchRepositories` happy path; invalid filters and server 500 mapping; `is-automated` deprecation behavior; star/official filtering; `newIndexInfo` with mirrors and insecure CIDRs.
- **Integration role:** Main regression net for search semantics and classification logic.
- **Risks/gaps:** Mocked token behavior sidesteps full v1 token handshake.

## `sources/virtualization-containers/moby/daemon/pkg/registry/service.go`
- **Purpose:** Thread-safe registry service facade for config lifecycle, auth, endpoint lookup entrypoints.
- **Important symbols:** `Service`, `NewService`, `ServiceConfig`, `ReplaceConfig`, `Auth`, `ResolveAuthConfig`, `LookupPullEndpoints`, `LookupPushEndpoints`, `IsInsecureRegistry`.
- **Dependencies:** `newServiceConfig`, `lookupV2Endpoints`, `loginV2`, `resolveAuthConfig`.
- **Integration role:** Primary daemon-facing API for registry interactions.
- **Risks:** `Auth` short-circuits on unauthorized/cancel/deadline and stops trying weaker endpoints (intentional security posture); endpoint iteration error quality depends on last error.

## `sources/virtualization-containers/moby/daemon/pkg/registry/service_v2.go`
- **Purpose:** Constructs ordered v2 endpoint candidates for pull/push.
- **Important logic:** For Docker Hub namespace/host, optional mirrors first then default registry; for private registries always HTTPS first, add HTTP only when insecure (`InsecureSkipVerify` true).
- **Dependencies:** `newTLSConfig`, `isSecureIndex`, mirror URL parsing.
- **Integration role:** Central routing policy for registry network targets.
- **Risks:** Recomputes mirror parse/TLS load on each lookup (explicit TODO, potential overhead).

