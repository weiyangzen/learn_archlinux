# Research: sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/jwt/jwt.go

Source group: `group-034289-1edfe5f02506`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/jwt/jwt.go`

**Purpose**
Implements OAuth 2.0 JWT bearer flow (“two-legged OAuth”) for service-account style authentication: build/sign JWT assertion, exchange at token endpoint, return `oauth2.TokenSource`/`http.Client`.

**Important Symbols / Configuration**
- `Config`: core input for flow.
  - Identity/signing: `Email`, `PrivateKey`, `PrivateKeyID`
  - Delegation/scope: `Subject`, `Scopes`
  - Endpoint/audience/lifetime: `TokenURL`, `Audience`, `Expires`
  - Custom claims: `PrivateClaims`
  - Token selection behavior: `UseIDToken`
- `defaultGrantType`: JWT bearer grant URN.
- `defaultHeader`: JWS header defaults (`RS256`, `JWT`).
- `TokenSource(ctx)`: wraps `jwtSource` with `oauth2.ReuseTokenSource`.
- `Client(ctx)`: OAuth2-enabled HTTP client via `oauth2.NewClient`.
- `jwtSource.Token()`: full token acquisition pipeline.

**Dependencies**
- Standard lib: `context`, `encoding/json`, `net/http`, `net/url`, `time`, etc.
- OAuth/JWT internals:
  - `golang.org/x/oauth2` (token/client abstractions, `RetrieveError`)
  - `golang.org/x/oauth2/internal` (`ParseKey`)
  - `golang.org/x/oauth2/jws` (JWT encode/decode)

**Integration Role**
Vendorized auth helper used by code needing non-interactive service credentials. It bridges config -> signed JWT -> token endpoint response -> reusable OAuth2 token source/client. Supports providers returning both access token and `id_token` (optional `UseIDToken` path).

**Risks / Edge Cases**
- `PrivateKey` parsing failure aborts flow.
- `TokenURL`/network failures surface as wrapped fetch errors.
- Non-2xx response returns `oauth2.RetrieveError` with buffered body (up to 1 MiB).
- `Expires` and `ExpiresIn` use local `time.Now()`; clock skew can affect validity.
- If `id_token` is present, expiry is overwritten from decoded JWT `exp`.
- `UseIDToken=true` hard-fails when response lacks `id_token`.
- JSON unmarshalling for `raw` extras ignores errors intentionally.

**Study Notes**
- Backward compatibility preserved by setting both `sub` and legacy `prn`.
- `Audience` defaults to `TokenURL` unless explicitly set.
- `ReuseTokenSource` means callers usually won’t hit token endpoint per request.
- Returned token always includes extras (`WithExtra(raw)`) for provider-specific fields.

