# Research: sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/internal/impersonate/impersonate.go

Source group: `group-034285-073aaa077939`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/internal/impersonate/impersonate.go`

**Purpose**
- Implements a custom `oauth2.TokenSource` (`ImpersonateTokenSource`) that exchanges an existing credential (`Ts`) for a short-lived impersonated GCP service account access token via an HTTP endpoint (`URL`).

**Important symbols / configuration**
- `generateAccessTokenReq`: JSON request payload with:
  - `Delegates []string` (optional delegation chain)
  - `Lifetime string` (e.g. `"3600s"` default, or `TokenLifetimeSeconds`)
  - `Scope []string` (required effective permission scopes)
- `impersonateTokenResponse`: expected JSON response fields:
  - `AccessToken`
  - `ExpireTime` (RFC3339)
- `ImpersonateTokenSource` fields:
  - Required: `Ctx`, `Ts`, `URL`, `Scopes`
  - Optional: `Delegates`, `TokenLifetimeSeconds`
- `Token()`:
  - Marshals request JSON
  - Builds OAuth2-authenticated client with `oauth2.NewClient(its.Ctx, its.Ts)`
  - POSTs to impersonation endpoint
  - Limits body read to `1<<20` (1 MiB)
  - Accepts only HTTP 2xx
  - Parses expiry with `time.RFC3339`
  - Returns `oauth2.Token{TokenType: "Bearer"}`

**Dependencies**
- Stdlib: `bytes`, `context`, `encoding/json`, `fmt`, `io`, `net/http`, `time`
- External: `golang.org/x/oauth2`

**Integration role**
- Vendor-internal OAuth helper used where Google service account impersonation is needed.
- Bridges source identity (`Ts`) to target service-account access token, then hands token back through standard `oauth2.TokenSource` interface for upstream consumers.

**Risks / edge cases**
- No explicit validation for missing `Ctx`, `Ts`, `URL`, or empty `Scopes`; failures occur at runtime.
- `TokenLifetimeSeconds` is only string-formatted here; server-side policy limits are not enforced client-side.
- Non-2xx responses include raw body in error (useful, but may expose server detail in logs).
- Assumes `expireTime` is RFC3339; format drift breaks parsing.
- Fixed 1 MiB response cap could truncate unusually large error payloads.

**Study notes**
- Pattern: token exchange via OAuth2-authenticated HTTP client + JSON request/response + strict expiry parsing.
- Good reference for implementing custom `oauth2.TokenSource` adapters.
- Delegation-chain semantics are documented in comments; authorization correctness depends on IAM roles outside this code.

