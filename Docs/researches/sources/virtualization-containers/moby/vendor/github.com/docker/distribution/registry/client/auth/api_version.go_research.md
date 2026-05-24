# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/auth/api_version.go

Source group: `group-033297-9a0156ce2318`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/auth/api_version.go`

**Purpose**
- Defines a minimal API-version model and helpers to parse advertised API versions from HTTP headers.

**Important symbols / configuration**
- `type APIVersion { Type, Version string }`: normalized representation.
- `(APIVersion).String()`: emits `"<type>/<version>"`.
- `APIVersions(resp, versionHeader)`: reads all header values for `versionHeader`, splits by whitespace, parses each token.
- `ParseAPIVersion(versionStr)`: splits on first `/`; lowercases type; if missing `/`, returns `Type: "unknown"`.

**Dependencies**
- Standard library only: `net/http`, `strings`.

**Integration role**
- Utility for auth/registry client flow to interpret server-declared API compatibility from response headers (e.g., registry version negotiation).

**Risks / edge cases**
- Format is not validated (`TODO` notes this explicitly).
- Invalid tokens are silently accepted as `unknown/<raw>`, which may hide protocol issues.
- `APIVersions` assumes non-nil `resp` and reads canonicalized header key only.

**Study notes**
- This file is intentionally tolerant/parsing-only; correctness enforcement likely happens elsewhere (or not at all).
- Good candidate for hardening if stricter interoperability checks are needed.

---

### `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/auth/session.go`

**Purpose**
- Core auth session machinery for registry client requests: challenge-based authorizer, bearer token acquisition/caching, and basic-auth fallback.

**Important symbols / configuration**
- `AuthenticationHandler` interface: pluggable scheme handlers (`Scheme`, `AuthorizeRequest`).
- `CredentialStore` interface: source of basic creds + refresh-token persistence.
- `NewAuthorizer(...)` / `endpointAuthorizer.ModifyRequest`: resolves `/v2/` ping endpoint, retrieves challenges, applies matching handlers in priority order.
- `tokenHandler`: bearer implementation with:
  - cache fields: `tokenCache`, `tokenExpiration`, guarded by `tokenLock`.
  - options: `OfflineAccess`, `ForceOAuth`, `ClientID`, `Scopes`, `Logger`.
  - `Scheme() == "bearer"`.
  - `AuthorizeRequest`: adds `Authorization: Bearer <token>`, includes extra pull scope from `from` query param.
- Token fetch paths:
  - `fetchTokenWithOAuth` (POST form; grant=`refresh_token` or `password`).
  - `fetchTokenWithBasicAuth` (GET with `service` and repeated `scope` params; optional basic auth + offline token request).
  - `fetchToken` chooses OAuth when refresh token exists or `forceOAuth`, else basic path.
- `minimumTokenLifetimeSeconds = 60`: compatibility floor for legacy clients.
- `basicHandler`: `Scheme() == "basic"`, sets request basic auth or returns `ErrNoBasicAuthCredentials`.

**Dependencies**
- Stdlib: `net/http`, `net/url`, `encoding/json`, `sync`, `time`, etc.
- Internal distribution packages:
  - `registry/client` for status/error handling.
  - `auth/challenge` for parsed WWW-Authenticate challenges.
  - `transport` for request modifier interface.

**Integration role**
- Sits in HTTP transport pipeline, transforming outbound registry requests based on previously observed auth challenges.
- Bridges credential storage, challenge discovery, and token service interactions.
- Supports both modern bearer token exchange and basic auth fallback.

**Risks / edge cases**
- `ModifyRequest` only triggers for paths containing `/v2/` or `/v1/`; other paths bypass auth modification.
- `fetchToken` requires challenge `realm`; missing/invalid realm fails hard.
- OAuth password grant transmits username/password to token realm; trust boundary is realm URL.
- Token cache is single-entry per handler instance; additional scopes force non-cached fetches.
- Scope de-dup is exact string match; semantically equivalent but differently ordered scopes are treated distinct.
- If creds store is nil/empty in basic flow, request may proceed unauthenticated until server rejects.
- `ErrNoToken` on successful response lacking `token`/`access_token`.

**Study notes**
- Concurrency model is simple and safe (single mutex around cache and refresh).
- Refresh token persistence (`SetRefreshToken`) is critical for reducing password-grant usage.
- Behavior intentionally normalizes short expirations to 60s for backward compatibility, which may differ from server intent.

