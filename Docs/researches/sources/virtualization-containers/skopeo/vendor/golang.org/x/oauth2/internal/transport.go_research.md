# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/oauth2/internal/transport.go

Source group: `group-037621-2afa1e399b9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/oauth2/internal/doc.go`
- **Purpose**: Package marker and minimal package-level documentation for `internal`, explicitly stating it supports `golang.org/x/oauth2`.
- **Important symbols/configuration**: Only package declaration `package internal`; no runtime logic.
- **Dependencies**: None.
- **Integration role**: Anchors the internal support package in vendored `x/oauth2`; clarifies intended package boundary.
- **Risks**: None in behavior; only documentation drift risk if package scope changes.
- **Study notes**: Treat as package intent file, not implementation.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/oauth2/internal/oauth2.go`
- **Purpose**: Parses private key bytes into `*rsa.PrivateKey` for OAuth2 flows that require client key material.
- **Important symbols/configuration**:
  - `ParseKey(key []byte) (*rsa.PrivateKey, error)`
  - Accepts PEM-wrapped or raw key bytes.
  - Tries `x509.ParsePKCS8PrivateKey`, then fallback `x509.ParsePKCS1PrivateKey`.
  - Rejects non-RSA parsed keys.
- **Dependencies**: `crypto/rsa`, `crypto/x509`, `encoding/pem`, `errors`, `fmt`.
- **Integration role**: Utility used by higher OAuth2 credential logic to normalize key formats before signing/assertion operations.
- **Risks**:
  - No support for encrypted PEM/passphrase-protected keys.
  - Error message reflects parse failure but not full cause chain context.
  - Accepts only RSA, so EC/EdDSA keys fail even if valid for other ecosystems.
- **Study notes**: Key format compatibility is intentionally narrow; this is a frequent source of auth misconfiguration.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/oauth2/internal/token.go`
- **Purpose**: Core token retrieval/parsing and auth-style negotiation internals for OAuth2 token endpoints.
- **Important symbols/configuration**:
  - `Token` mirrors external `oauth2.Token` to avoid circular dependency.
  - `expirationTime` custom JSON unmarshal handles `expires_in` as string/number and clamps to `int32`.
  - `AuthStyle` enum: `Unknown`, `InParams`, `InHeader`.
  - `LazyAuthStyleCache` + `AuthStyleCache` memoize working client auth style per `(tokenURL, clientID)`.
  - `RetrieveToken(...)` probes auth style when unknown, retries alternate style on failure.
  - `doTokenRoundTrip(...)` executes request via context client, reads up to 1 MiB body, parses form or JSON response, maps OAuth error fields, and returns `RetrieveError` on protocol/application failure.
- **Dependencies**: `context`, `encoding/json`, `io`, `mime`, `net/http`, `net/url`, `strconv`, `strings`, `sync`, `sync/atomic`, `time`, `math`, `errors`, `fmt`.
- **Integration role**: Main internal bridge between OAuth2 client configs and remote token endpoints; normalizes provider quirks and error handling for callers.
- **Risks**:
  - Auth-style fallback may mask root server-side misconfiguration by succeeding on second strategy.
  - Cache is unbounded (expected small keyspace, but still growth risk in highly dynamic multi-tenant endpoints).
  - `ExpiresIn` vs `Expiry` requires caller discipline; comments explicitly state app responsibility in some paths.
  - Non-JSON/form content types default to JSON parse path; odd provider content types can produce parse errors.
  - `token.Raw` JSON unmarshal ignores optional-field errors by design.
- **Study notes**:
  - This file encodes pragmatic interoperability over strict spec purity.
  - Error model distinguishes HTTP status failure and OAuth error payloads (including 200-with-error providers).
  - Refresh token preservation logic avoids accidental clearing during refresh flows.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/oauth2/internal/transport.go`
- **Purpose**: Provides context-scoped HTTP client lookup for internal OAuth2 HTTP calls.
- **Important symbols/configuration**:
  - `var HTTPClient ContextKey`
  - `type ContextKey struct{}`
  - `ContextClient(ctx)` returns context-injected `*http.Client` or `http.DefaultClient`.
- **Dependencies**: `context`, `net/http`.
- **Integration role**: Shared transport hook used by token retrieval (`doTokenRoundTrip`) so callers can inject custom client behavior (timeouts, proxies, TLS, tracing).
- **Risks**:
  - Falls back silently to `http.DefaultClient` if context key/value mismatch.
  - Uses `context.WithValue` pattern; misuse can lead to unexpected transport selection.
- **Study notes**: Key type design prevents external construction of same key type/value pattern, reducing collision risk while keeping public variable mutable only by reference.

