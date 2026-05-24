# Research: sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/oauthflow/client_credentials.go

Source group: `group-037404-f3988fd501d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/oauthflow/client_credentials.go`
- **Purpose:** Implements an OIDC ID token fetcher using OAuth2 Client Credentials grant, then verifies the returned `id_token`.
- **Important symbols/configuration:** `DefaultFlowClientCredentials`, `NewClientCredentialsFlow`, `CodeURL()`, `clientCredentialsFlow()`, `GetIDToken()`, cached `codeURL`, `scope="openid email"`, optional `redirect_uri`.
- **Dependencies:** `net/http`, `net/url`, `encoding/json`, `github.com/coreos/go-oidc/v3/oidc`, `golang.org/x/oauth2`; reuses package-level `tokenResp` and `SubjectFromToken`.
- **Integration role:** One `TokenGetter`-style implementation used by higher-level flow orchestration (`OIDConnect`) to obtain verified subject identity without browser/device interaction.
- **Risks:** 3s discovery timeout may be too short in high-latency networks; strict issuer equality can fail for logically equivalent issuer forms; prints `"Token received!"` directly to stdout (library side effect); comment cites RFC8628 though client-credentials is not RFC8628.
- **Study notes:** Discovery endpoint is authoritative source for token endpoint (`token_endpoint`), and ID token verification is done with provider verifier + client ID binding.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/oauthflow/device.go`
- **Purpose:** Implements OAuth2 Device Authorization Grant flow for CLI use, including polling loop and ID token verification.
- **Important symbols/configuration:** `DeviceFlowTokenGetter`, `NewDeviceFlowTokenGetterForIssuer`, deprecated `NewDeviceFlowTokenGetter`, `CodeURL()`, `deviceFlow()`, `GetIDToken()`, `deviceResp`, `tokenResp`, injectable `MessagePrinter` and `Sleeper`.
- **Dependencies:** `oidc.Provider` (including `Endpoint().TokenURL`), PKCE helper (`NewPKCE`), HTTP form posts, OIDC discovery (`device_authorization_endpoint`), `oauth2.Config`.
- **Integration role:** Interactive non-browser-token path for environments where user can approve in external browser/device page; returns normalized `OIDCIDToken`.
- **Risks:** Infinite polling loop depends on provider behavior; no explicit global timeout tied to `expires_in`; per-request `defer resp.Body.Close()` inside loop can accumulate until function return; hardcoded scopes and polling behavior may not fit all providers.
- **Study notes:** Handles standard device flow errors (`authorization_pending`, `slow_down`, `access_denied`, `expired_token`) and uses PKCE even in device flow for stronger CLI security.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/oauthflow/doc.go`
- **Purpose:** Package-level doc stub declaring `oauthflow` utilities for OAuth2/OIDC token acquisition.
- **Important symbols/configuration:** Only package comment.
- **Dependencies:** None directly.
- **Integration role:** Documentation anchor for the vendored package.
- **Risks:** Minimal; no behavioral logic.
- **Study notes:** Confirms package intent spans multiple grant types, not just one flow.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/oauthflow/flow.go`
- **Purpose:** Core abstractions and shared logic: token getter interface, default/public getters, OIDC connect entrypoint, subject extraction, and static-token parsing path.
- **Important symbols/configuration:** `TokenGetter`, `OIDCIDToken`, `OIDConnect`, `ConnectorIDOpt`, `DefaultIDTokenGetter`, public-instance getters (GitHub/Google/Microsoft connector IDs), `SubjectFromToken`, `SubjectFromUnverifiedToken`, `StaticTokenGetter`, `allowedSignatureAlgorithms`.
- **Dependencies:** `oidc.NewProvider`, `oauth2.Config`, `go-jose` signed JWT parsing, `sigstore/pkg/oauth` for interactive success HTML, JSON claim parsing.
- **Integration role:** Central wiring layer used by callers to pick auth flow strategy while getting consistent `OIDCIDToken` output.
- **Risks:** `StaticTokenGetter` intentionally skips cryptographic verification (documented, but security-sensitive if misused); email-verified handling via custom `stringAsBool` may reject unusual provider encodings; global var defaults may be mutated by callers.
- **Study notes:** Subject selection prefers verified email over `sub`; this affects identity semantics across providers and should be understood by downstream authorization logic.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/oauthflow/interactive.go`
- **Purpose:** Browser-based OAuth2 authorization code flow with local callback listener, PKCE, nonce/state validation, and fallback out-of-band (OOB) code entry.
- **Important symbols/configuration:** `InteractiveIDTokenGetter`, `GetIDToken`, `doOobFlow`, `startRedirectListener`, `getCode`, `oobRedirectURI`, injectable IO (`Input`/`Output`), `ExtraAuthURLParams`.
- **Dependencies:** `pkg/browser` for URL open, `cryptoutils` for random state/nonce, `oidc` verifier, local HTTP server/listener (`net/http`, `net`), `oauth2.Config.Exchange`.
- **Integration role:** Default user-facing login flow (`DefaultIDTokenGetter`) and base for connector-specific public-instance getters.
- **Risks:** 120s callback timeout may be short for some users; OOB flow depends on provider support (increasingly deprecated in OAuth ecosystems); local listener binding can fail in constrained/containerized environments; callback handler trusts query transport but validates `state`.
- **Study notes:** Security checks are layered: PKCE + state + nonce + optional access-token hash verification, then claim-based subject extraction.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/oauthflow/pkce.go`
- **Purpose:** PKCE helper generation and request-option builders for auth/token exchanges.
- **Important symbols/configuration:** `PKCE` struct, `NewPKCE`, `AuthURLOpts`, `TokenURLOpts`, `PKCES256`, `providerIsAzureBacked`, `azureregex`.
- **Dependencies:** `oidc.Provider` discovery claims, `cryptoutils.GenerateRandomURLSafeString`, SHA-256 + base64url encoding, `oauth2.SetAuthURLParam`.
- **Integration role:** Shared security primitive consumed by interactive and device flows to prevent authorization code interception.
- **Risks:** Unsupported advertised challenge methods are printed to stdout (`fmt.Printf`) instead of structured logging; Azure PKCE fallback is heuristic based on auth URL regex; hard failure when PKCE unsupported can reduce compatibility with legacy IdPs.
- **Study notes:** Enforces S256 preference, uses high-entropy verifier (384 bits), and includes explicit Azure exception because some Azure-backed providers omit PKCE advertisement in discovery docs.

