# Research: sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/internal/stsexchange/sts_exchange.go

Source group: `group-034286-f526f71f6f0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/internal/stsexchange/clientauth.go`

**Purpose**
- Defines how OAuth client credentials (`client_id`/`client_secret`) are attached to STS token requests per RFC 6749 client-auth patterns.

**Important symbols / configuration**
- `ClientAuthentication`
- `AuthStyle oauth2.AuthStyle`: supports header/basic, params/body, and autodetect fallback behavior.
- `InjectAuthentication(values url.Values, headers http.Header)`: mutates request form/body or headers in place.
- Guard clause: no-op if `ClientID`, `ClientSecret`, `values`, or `headers` are empty/nil.

**Dependencies**
- `golang.org/x/oauth2` for `AuthStyle` constants.
- `encoding/base64` for Basic auth value.
- `net/http`, `net/url` for request structures.

**Integration role**
- Called by STS request builder (`makeRequest` in `sts_exchange.go`) before HTTP dispatch.
- Centralizes auth injection logic so all STS flows (exchange and refresh) share identical client-auth behavior.

**Risks / edge cases**
- Requires both ID and secret; does not support public clients (client_id-only).
- Uses `headers.Add("Authorization", ...)` (append), so repeated calls can create multiple Authorization headers.
- `AuthStyleAutoDetect` currently behaves like params/body, not true runtime detection.
- Credential placement in params may increase exposure risk in logs/tracing if form bodies are recorded.

**Study notes**
- Compare behavior with RFC 6749 §2.3.1 and RFC 7617 for strict compliance.
- Check upstream `oauth2` auth-style expectations to confirm `AutoDetect` semantics are intentional.

---

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/internal/stsexchange/sts_exchange.go`

**Purpose**
- Implements STS token exchange and refresh flows over HTTP POST with form-encoded payloads, plus response parsing/validation.

**Important symbols / configuration**
- `ExchangeToken(...)`: builds RFC token-exchange fields (`grant_type`, `requested_token_type`, `subject_token(_type)`, `audience`, `scope`) and optional JSON `options`.
- `RefreshAccessToken(...)`: refresh-token flow (`grant_type=refresh_token`).
- `makeRequest(...)`: shared transport path.
- `defaultHeader()`: sets `Content-Type: application/x-www-form-urlencoded`.
- `TokenExchangeRequest`: input struct (includes fields not currently serialized in request, e.g. acting party/resource).
- `Response`: decoded token response (`access_token`, `expires_in`, optional `refresh_token`, etc.).

**Dependencies**
- `golang.org/x/oauth2` (`oauth2.NewClient`).
- Standard libs: `context`, `net/http`, `net/url`, `encoding/json`, `io`, `strings`, `strconv`, `fmt`.

**Integration role**
- Core STS client utility in vendored Google OAuth internals.
- Consumed by higher-level credential providers needing federated token exchange or token refresh.
- Reuses `ClientAuthentication.InjectAuthentication` for consistent auth strategy.

**Risks / edge cases**
- If caller passes non-nil `headers` without `Content-Type`, default is skipped; request may be malformed for strict servers.
- `Content-Length` manually set via `Add`; redundant with Go client auto-handling and may duplicate if pre-set.
- Error on non-2xx includes raw body string, which may leak sensitive server details into logs.
- Response body capped at 1 MiB (good for DoS control), but large error payloads are truncated silently.
- `TokenExchangeRequest` has fields (`ActingParty`, `Resource`, `GrantType`, `RequestedTokenType`) not used in current request construction, which can confuse maintainers expecting full RFC feature coverage.

**Study notes**
- Verify RFC 8693 coverage gaps (actor token/resource/custom requested token type handling).
- Audit call sites to ensure header initialization includes content type when custom headers are supplied.
- Consider whether `oauth2.NewClient(ctx, nil)` transport behavior is acceptable in all embedding environments (timeouts, proxies, custom transport).

