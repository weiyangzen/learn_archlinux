# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/ssocreds/sso_credentials_provider.go

Source group: `group-032983-ff2e420f58db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/ssocreds/doc.go`

- **Purpose**
  - Package-level contract for `ssocreds`: obtain AWS role credentials via an existing AWS SSO/OIDC cached login token.
  - Clarifies this package does **not** perform initial interactive SSO login.

- **Important symbols/configuration**
  - Shared config keys: `sso_session`, `sso_account_id`, `sso_role_name`, plus `[sso-session ...]` fields like `sso_start_url`, `sso_region`, `sso_registration_scopes`.
  - Programmatic path helper: `StandardCachedTokenFilepath("session-or-start-url")`.
  - Recommended wrappers: `aws.NewCredentialsCache(provider)` for credential reuse.

- **Dependencies**
  - AWS SDK v2 config loading (`config.LoadDefaultConfig`), SSO clients (`sso`, `ssooidc`), and local SSO cache under `~/.aws/sso/cache`.

- **Integration role**
  - Serves as the usage and behavior spec for the concrete implementations in this package (`Provider`, `SSOTokenProvider`, cache file helpers).

- **Risks**
  - Operational dependence on pre-existing CLI login state (`aws sso login`).
  - Misconfigured profile fields or malformed/expired cached token lead to runtime auth failures.

- **Study notes**
  - Two flows are documented: shared-config-driven and fully programmatic; both converge on cached token retrieval and SSO role exchange.

---

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/ssocreds/sso_cached_token.go`

- **Purpose**
  - Implements cached SSO token file path derivation, token JSON (de)serialization, token validation, and atomic token file writes.

- **Important symbols/configuration**
  - `StandardCachedTokenFilepath(key)`: `~/.aws/sso/cache/<sha1(key)>.json`.
  - `tokenKnownFields` + `token` with `UnknownFields` passthrough.
  - `loadCachedToken`: requires non-empty `accessToken` and valid `expiresAt`.
  - `storeCachedToken`/`writeCacheFile`: temp file + `os.Rename` replacement.
  - `rfc3339` custom type for strict RFC3339 timestamp parse/format.

- **Dependencies**
  - Stdlib: `crypto/sha1`, `encoding/json`, `os`, `time`, `filepath`.
  - SDK internals: `shareddefaults.UserHomeDir`, `sdk.NowTime`.

- **Integration role**
  - Shared persistence layer used by both credential retrieval and token refresh logic in other files.

- **Risks**
  - **Notable bug/quirk:** in `(*token).UnmarshalJSON`, JSON decode failure returns `nil` instead of error (`return nil`), potentially masking malformed top-level JSON.
  - SHA1 usage is for filename derivation only (not security-sensitive crypto), but opaque mapping can complicate debugging.
  - Atomic rename behavior can vary across filesystems/platform edge cases.

- **Study notes**
  - Unknown field preservation is intentional for forward compatibility when rewriting token files.
  - File mode preservation during refresh is handled by callers (`os.Stat` + `storeCachedToken`).

---

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/ssocreds/sso_credentials_provider.go`

- **Purpose**
  - AWS credentials provider (`Provider`) that exchanges an SSO access token for temporary AWS role credentials (`GetRoleCredentials`).

- **Important symbols/configuration**
  - `ProviderName = "SSOProvider"`.
  - `Options`: `Client`, `AccountID`, `RoleName`, `StartURL`, optional `CachedTokenFilepath`, optional `SSOTokenProvider`, `CredentialSources`.
  - `Retrieve(ctx)`: chooses token source (`SSOTokenProvider` vs cached file), validates expiration, calls SSO API, returns `aws.Credentials`.
  - `InvalidTokenError`: standardized expired/invalid-session error wrapper.
  - `ProviderSources()`: default credential source metadata fallback.

- **Dependencies**
  - AWS SDK `aws`, SSO service client interface, internal clock `sdk.NowTime`.

- **Integration role**
  - Core bridge from local SSO session state to runtime AWS request signing credentials.

- **Risks**
  - If not wrapped in `aws.CredentialsCache` (as docs recommend), repeated calls can create unnecessary token/API churn.
  - Runtime dependence on token freshness and cache readability.
  - Expiration conversion uses SSO millis epoch (`time.Unix(0, expiration*ms)`); correctness depends on API contract.

- **Study notes**
  - Supports both legacy direct cache file access and newer token-provider-based flow for shared config sessions.

---

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/ssocreds/sso_token_provider.go`

- **Purpose**
  - Bearer token provider that reads cached SSO token and refreshes it via OIDC `CreateToken` when expired.

- **Important symbols/configuration**
  - `SSOTokenProviderOptions`: `Client`, per-call `ClientOptions`, `CachedTokenFilepath`.
  - `RetrieveBearerToken(ctx)`: load cache, refresh if expired, return `bearer.Token`.
  - `refreshToken`: requires `ClientID`, `ClientSecret`, `RefreshToken`; calls `CreateToken` with `GrantType=refresh_token`; updates cache on disk.

- **Dependencies**
  - AWS SDK `aws`, OIDC service client (`ssooidc`), Smithy bearer auth interface (`bearer.TokenProvider`), internal clock `sdk.NowTime`, filesystem I/O.

- **Integration role**
  - Supplies renewable bearer access tokens for `Provider` when session-based shared config is used; enables long-running non-interactive credential retrieval.

- **Risks**
  - Explicitly **not concurrency-safe**; must be externally wrapped (e.g., token cache) to avoid races and redundant refreshes.
  - Refresh fails hard if cached file lacks refresh metadata (`clientId/clientSecret/refreshToken`), requiring re-login.
  - Requires write permission to cache file path to persist refreshed token.

- **Study notes**
  - Preserves file mode on rewrite (`os.Stat` -> `storeCachedToken`), which helps maintain existing permission posture.
  - Refresh window is reactive (on `RetrieveBearerToken` call after expiry), not proactive background renewal.

