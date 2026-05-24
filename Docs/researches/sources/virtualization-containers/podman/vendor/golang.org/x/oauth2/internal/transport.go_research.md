# Research: sources/virtualization-containers/podman/vendor/golang.org/x/oauth2/internal/transport.go

Source group: `group-035838-bef76bb34c35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/oauth2/internal/doc.go`

- **Purpose**: Package doc stub declaring `internal` as support code for `golang.org/x/oauth2`.
- **Important symbols/config**: Only package declaration; no runtime symbols.
- **Dependencies**: None.
- **Integration role**: Marks this directory as an internal helper layer used by higher-level oauth2 packages in vendored Podman sources.
- **Risks**: None directly; risk is only indirect if package boundaries are misunderstood.
- **Study notes**: Treat this file as package intent metadata, not behavior.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/oauth2/internal/oauth2.go`

- **Purpose**: Private key parsing utility for OAuth2 flows that need RSA signing (e.g., JWT/service-account style auth).
- **Important symbols/config**:
  - `ParseKey([]byte) (*rsa.PrivateKey, error)` is the only API.
  - Accepts PEM-wrapped or raw DER key bytes.
  - Tries `x509.ParsePKCS8PrivateKey` first, then `x509.ParsePKCS1PrivateKey`.
  - Requires unencrypted PEM (no passphrase support).
- **Dependencies**: `crypto/rsa`, `crypto/x509`, `encoding/pem`, `errors`, `fmt`.
- **Integration role**: Shared low-level helper to normalize key material before RSA-based token/signature operations in oauth2 internals.
- **Risks**:
  - Encrypted private keys fail (explicitly unsupported).
  - Non-RSA PKCS#8 keys parse but are rejected with generic “private key is invalid”.
  - Error string exposes parsing details; usually fine but may leak format hints.
- **Study notes**: Key format compatibility is intentionally narrow: PKCS#1/PKCS#8 RSA only.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/oauth2/internal/token.go`

- **Purpose**: Core token retrieval/parsing/error handling for oauth2 token endpoints, plus auth-style probing/cache.
- **Important symbols/config**:
  - `Token` mirrors public `oauth2.Token` to avoid circular dependency.
  - `RetrieveToken(...)` orchestrates request creation, auth-style fallback, refresh-token preservation, and cache update.
  - `AuthStyle` enum: `Unknown`, `InParams`, `InHeader`.
  - `LazyAuthStyleCache` + `AuthStyleCache` implement concurrency-safe per-`tokenURL`/`clientID` auth-style memory.
  - `newTokenRequest` builds `POST` form request and places credentials in params or `Authorization` header.
  - `doTokenRoundTrip` executes HTTP call via context client, limits body to 1 MiB, parses form or JSON responses, and normalizes errors.
  - `RetrieveError` captures HTTP response/body plus OAuth error fields.
  - `expirationTime.UnmarshalJSON` tolerates numeric JSON values and clamps to `math.MaxInt32`.
- **Dependencies**: `context`, `net/http`, `net/url`, `mime`, `encoding/json`, `io`, `strconv`, `strings`, `sync`, `sync/atomic`, `time`, `math`, `errors`, `fmt`.
- **Integration role**: Central compatibility layer for heterogeneous OAuth providers; shields higher layers from endpoint quirks.
- **Risks**:
  - Auth-style fallback retries on any error when probing; may mask root causes as auth-style issues.
  - `SetBasicAuth(url.QueryEscape(...))` uses escaped credentials, which is unusual and could be provider-sensitive.
  - `expires_in` parsing in form mode ignores conversion errors (`Atoi` error dropped).
  - Cache never shrinks; acceptable for small fixed provider sets, but unbounded in pathological dynamic endpoints.
  - JSON optional fields in `Raw` ignore unmarshal errors intentionally.
- **Study notes**:
  - Handles non-spec behaviors (200 responses with OAuth error payload, providers differing on credential placement).
  - Preserves prior refresh token when refresh response omits it, preventing accidental credential loss.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/oauth2/internal/transport.go`

- **Purpose**: Context-based HTTP client injection for oauth2 internals.
- **Important symbols/config**:
  - `HTTPClient` is a package-level context key variable of type `ContextKey`.
  - `ContextKey` is an empty struct type used to create a unique key type.
  - `ContextClient(ctx)` returns client from context or falls back to `http.DefaultClient`.
- **Dependencies**: `context`, `net/http`.
- **Integration role**: Lets callers override transport/timeout/proxy/TLS behavior per request context without global mutation.
- **Risks**:
  - Uses `context.WithValue` pattern; wrong key/value type silently falls back to default client.
  - Default fallback may be undesirable in hardened environments if caller expected strict custom transport.
- **Study notes**: This is the hook consumed by token retrieval (`doTokenRoundTrip`) to execute HTTP requests with caller-provided client policy.

