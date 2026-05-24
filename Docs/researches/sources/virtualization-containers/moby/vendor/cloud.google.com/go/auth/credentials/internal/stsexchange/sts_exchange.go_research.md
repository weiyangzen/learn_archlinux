# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/internal/stsexchange/sts_exchange.go

Source group: `group-032817-6e008bce8dc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/internal/stsexchange/sts_exchange.go`

**Purpose**
- Implements OAuth2 STS interactions for vendored Google auth code:
  - `ExchangeToken` for token-exchange grant (`urn:ietf:params:oauth:grant-type:token-exchange`)
  - `RefreshAccessToken` for refresh-token grant
- Builds form-encoded POST requests, injects client auth, sends HTTP request, validates status, unmarshals token response.

**Important symbols / configuration**
- Constants:
  - `GrantType`, `TokenType`, internal `jwtTokenType` (declared but not used here).
- `Options`:
  - Core runtime config: `Client`, `Endpoint`, `Request`, `Authentication`, `Headers`, `ExtraOpts`, `RefreshToken`, optional `Logger`.
- `TokenRequest` / `TokenResponse`:
  - Request carries audience/scope/subject token details.
  - Response decodes access token fields including `expires_in` and optional `refresh_token`.
- `ClientAuthentication.InjectAuthentication`:
  - Supports `auth.StyleInHeader` (Basic auth header) or default body fields (`client_id`, `client_secret`).

**Dependencies**
- Stdlib: `context`, `net/http`, `net/url`, `encoding/json`, `encoding/base64`, `strings`, `strconv`, `fmt`, `log/slog`.
- Internal/vendor deps:
  - `cloud.google.com/go/auth` (`auth.Style`)
  - `cloud.google.com/go/auth/internal` (`DoRequest`)
  - `github.com/googleapis/gax-go/v2/internallog` (request/response debug logging).

**Integration role**
- Low-level STS transport layer used by higher-level credential flows in Google auth vendored under Moby.
- Encapsulates wire format and auth-style handling so callers pass structured `Options`/`TokenRequest`.

**Risks / edge cases**
- `ExchangeToken` dereferences `opts.Request` without nil checks; nil `Request` will panic.
- No default `Content-Type` set in this file; relies on caller-provided headers for `application/x-www-form-urlencoded`.
- Status check treats HTTP `300` as success (`> 300` is failure); likely should reject redirects (`>= 300`) for strict token endpoint behavior.
- Debug logging can include sensitive fields (subject token, access token, client credentials depending on auth style).
- `TokenRequest` has fields (`ActingParty`, `GrantType`, `Resource`, `RequestedTokenType`) not used in request building here; potential mismatch/confusion.
- Variable shadowing in `ExchangeToken` (`opts, err := json.Marshal(...)`) is legal but readability-hostile.

**Study notes**
- This file is focused on request assembly and response parsing, not token caching/refresh scheduling.
- Authentication injection is intentionally dual-path (header vs body) per OAuth client auth style.
- `internal.DoRequest` behavior (timeouts, retries, body handling) is critical for reliability but lives outside this file.

