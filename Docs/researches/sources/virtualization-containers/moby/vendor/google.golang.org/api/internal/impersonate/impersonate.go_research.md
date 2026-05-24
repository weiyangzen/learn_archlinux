# Research: sources/virtualization-containers/moby/vendor/google.golang.org/api/internal/impersonate/impersonate.go

Source group: `group-034374-abfde8707dc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/api/internal/impersonate/impersonate.go`

### Purpose
Implements a small internal helper to obtain **Google IAM impersonated access tokens** via `generateAccessToken`, wrapping it as an `oauth2.TokenSource`.

### Important symbols / configuration
- `type Config`
  - `Target` (required by intent): service account to impersonate.
  - `Scopes` (enforced required): OAuth scopes for impersonated token.
  - `Delegates` (optional): delegation chain accounts.
- `TokenSource(ctx, ts, config)`
  - Validates non-empty scopes.
  - Builds `impersonatedTokenSource` with:
    - IAM resource name (`projects/-/serviceAccounts/%s`)
    - default `lifetime = "3600s"` (max/long refresh interval)
  - Returns `oauth2.ReuseTokenSource(nil, its)` to cache/reuse until expiry.
- `impersonatedTokenSource.Token()`
  - Creates HTTP client from base source `ts`.
  - POSTs JSON to:
    - `https://iamcredentials.googleapis.com/v1/{serviceAccount}:generateAccessToken`
  - Parses `{accessToken, expireTime}` and returns `oauth2.Token`.

### Dependencies
- Stdlib: `bytes`, `context`, `encoding/json`, `fmt`, `io`, `net/http`, `time`.
- External: `golang.org/x/oauth2`.
- External service/API contract: Google IAM Credentials API (`generateAccessToken` endpoint, RFC3339 expiry format).

### Integration role
- Vendor-internal auth plumbing used where code must call Google APIs as an impersonated service account, while authenticating the token-minting request with an existing base credential (`ts`).

### Risks / edge cases
- `config` nil is not checked; caller passing nil will panic.
- `Target` is marked required in comments but not validated in code.
- Error on non-2xx includes raw body text (useful, but may expose details in logs).
- Hard-coded 1MB response read limit is safe but assumes small API errors/responses.
- No retry/backoff logic here; relies on higher layers if needed.

### Study notes
- Delegation chain is transformed to IAM full resource names before request.
- Token freshness is primarily handled by `ReuseTokenSource` + parsed `Expiry`.
- Core protocol shape:
  - Request: `delegates`, `lifetime`, `scope`
  - Response: `accessToken`, `expireTime` (RFC3339)

