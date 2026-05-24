# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/internal/externalaccountuser/externalaccountuser.go

Source group: `group-032814-ee4bc8bad345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/internal/externalaccountuser/externalaccountuser.go`

**Purpose**
- Implements a token provider for **external authorized user credentials** (Google workforce/external account flow) using an OAuth refresh token and STS token exchange.
- Wraps provider with `auth.NewCachedTokenProvider` so callers get cached access tokens.

**Important Symbols / Configuration**
- `Options`:
  - Required by `validate()`: `ClientID`, `ClientSecret`, `RefreshToken`, `TokenURL`.
  - Declares but does not use locally: `Audience`, `TokenInfoURL`, `Scopes`.
  - Optional runtime hooks: `Client` (`*http.Client`), `Logger` (`*slog.Logger`).
- `NewTokenProvider(opts)`:
  - Rejects invalid config with fixed error string.
  - Returns cached provider around internal `tokenProvider`.
- `tokenProvider.Token(ctx)`:
  - Builds `stsexchange.ClientAuthentication` with `auth.StyleInHeader`.
  - Calls `stsexchange.RefreshAccessToken` with form content-type header.
  - Rejects negative `ExpiresIn`.
  - Updates in-memory `opts.RefreshToken` if STS rotates it.
  - Returns `auth.Token{Value, Expiry, Type: Bearer}`.

**Dependencies**
- Internal auth stack:
  - `cloud.google.com/go/auth`
  - `cloud.google.com/go/auth/credentials/internal/stsexchange`
  - `cloud.google.com/go/auth/internal`
- Logging adapter: `github.com/googleapis/gax-go/v2/internallog`.
- Standard libs: `context`, `errors`, `net/http`, `time`, `log/slog`.

**Integration Role**
- Acts as a vendored credential adapter in Moby’s dependency tree for Google auth flows.
- Bridges refresh-token credentials to short-lived bearer access tokens via STS.
- Relies on upstream `CachedTokenProvider` for synchronization/caching guarantees.

**Risks / Edge Cases**
- Validation enforces `ClientSecret` always; comment suggests conditional requirement, so config strictness may reject otherwise valid setups.
- `Options` fields (`Audience`, `TokenInfoURL`, `Scopes`) are currently ignored here; potential confusion/misaligned expectations.
- Refresh token mutation (`opts.RefreshToken = ...`) is safe only under caching guard assumption noted in comment.
- Only checks `ExpiresIn < 0`; zero-expiry tokens can still be produced (immediate expiration behavior).

**Study Notes**
- Confirm how `stsexchange.RefreshAccessToken` interprets optional fields and whether unused `Options` are consumed elsewhere.
- Trace who constructs `Options` to verify `ClientSecret` requirement matches real credential file formats.
- Check cache policy defaults in `auth.NewCachedTokenProvider(tp, nil)` for refresh timing behavior.

