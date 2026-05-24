# Research: sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/oauthflow/client_credentials.go

Source group: `group-035485-a28bd2671982`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/oauthflow/client_credentials.go`
- **Purpose**: Implements OIDC ID token retrieval via OAuth2 **client credentials** grant, including discovery of `token_endpoint` from `/.well-known/openid-configuration`.
- **Important symbols/config**:
  - `DefaultFlowClientCredentials` (`Issuer`, cached `codeURL`)
  - `CodeURL()` fetches discovery doc, enforces exact issuer match, caches token endpoint.
  - `clientCredentialsFlow(...)` posts `client_id`, `client_secret`, `scope=openid email`, `grant_type=client_credentials`, optional `redirect_uri`.
  - `GetIDToken(...)` verifies JWT via `oidc.Provider.Verifier`, then extracts subject via `SubjectFromToken`.
- **Dependencies**: `net/http`, `encoding/json`, `go-oidc`, `oauth2`; reuses `tokenResp` and `OIDCIDToken` defined in sibling files.
- **Integration role**: One `TokenGetter` implementation consumed by `OIDConnect(...)` in `flow.go`.
- **Risks**:
  - Comment says RFC8628 (device flow RFC), but this is client credentials flow (spec mismatch in docs/comments).
  - Exact issuer string comparison can fail on benign formatting differences.
  - `fmt.Println("Token received!")` writes to stdout from library path.
  - No context-aware HTTP calls/cancellation; fixed 3s timeout only on discovery, not token POST.
- **Study notes**: Good pattern for discovery + verifier-based token validation; review whether redirect URI should be sent for client credentials in your target IdP.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/oauthflow/device.go`
- **Purpose**: Implements OAuth2 **device authorization grant** flow for OIDC ID tokens, with PKCE enforcement and polling logic.
- **Important symbols/config**:
  - `DeviceFlowTokenGetter` (`MessagePrinter`, `Sleeper`, `Issuer`, cached `codeURL`) enables testability/custom UX.
  - `NewDeviceFlowTokenGetterForIssuer(...)` is preferred constructor; older constructor is deprecated.
  - `deviceFlow(...)`:
    - Calls `NewPKCE(...)`.
    - Posts to device endpoint (`CodeURL()` discovery).
    - Prints verification instructions (`verification_uri(_complete)`, `user_code`, `expires_in`).
    - Polls token endpoint using `grant_type=urn:ietf:params:oauth:grant-type:device_code`.
  - `CodeURL()` discovers `device_authorization_endpoint` with issuer check.
- **Dependencies**: `go-oidc`, `oauth2`, `net/http`, `time`, shared `tokenResp`, `SubjectFromToken`.
- **Integration role**: Primary non-browser flow `TokenGetter` for CLI environments.
- **Risks**:
  - Poll loop uses `defer resp.Body.Close()` inside loop; deferred closes accumulate until function return.
  - No explicit max poll duration bound to `expires_in`; relies on provider returning terminal error.
  - Hardcoded scope `openid email`.
- **Study notes**: Strong handling of `authorization_pending`/`slow_down`; clean seam for unit tests via injectable printer/sleeper.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/oauthflow/doc.go`
- **Purpose**: Package doc stub: declares `oauthflow` as utilities for OAuth2/OIDC token acquisition.
- **Important symbols/config**: None beyond package-level documentation.
- **Dependencies**: None.
- **Integration role**: Documentation anchor for Go package docs.
- **Risks**: None in logic.
- **Study notes**: Minimal; real behavior is in `flow.go`, `interactive.go`, `device.go`, `client_credentials.go`, `pkce.go`.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/oauthflow/flow.go`
- **Purpose**: Core abstractions and orchestration:
  - `TokenGetter` interface,
  - token model (`OIDCIDToken`),
  - shared `OIDConnect(...)` entrypoint,
  - subject extraction helpers,
  - static/unverified token path.
- **Important symbols/config**:
  - Public Sigstore connector constants for GitHub/Google/Microsoft.
  - `DefaultIDTokenGetter` and provider-specific preconfigured getters.
  - `OIDConnect(...)` builds provider/config and dispatches to chosen `TokenGetter`; skips provider creation for `StaticTokenGetter`.
  - `stringAsBool` tolerates boolean claim values encoded as string or bool.
  - `SubjectFromToken` / `SubjectFromUnverifiedToken` prefer verified email; fallback to `sub`.
  - `StaticTokenGetter` parses signed JWT payload without signature verification.
- **Dependencies**: `go-oidc`, `oauth2`, `go-jose/v4`, internal `pkg/oauth` HTML helper.
- **Integration role**: Central API surface used by callers; other files plug into this via `TokenGetter`.
- **Risks**:
  - `StaticTokenGetter` is intentionally unsafe if input token is attacker-controlled.
  - Allowed algorithms include HMAC (`HS*`), broadening accepted parse set.
  - Subject logic rejects unverified email, which may be surprising for some IdPs.
- **Study notes**: This file defines trust boundaries and should be read first when auditing auth behavior.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/oauthflow/interactive.go`
- **Purpose**: Browser-based OAuth authorization code flow with PKCE + nonce, local callback listener, and OOB fallback.
- **Important symbols/config**:
  - `InteractiveIDTokenGetter` (`HTMLPage`, extra auth params, injectable input/output).
  - `GetIDToken(...)`:
    - Generates `state` + `nonce`.
    - Starts local redirect server (`startRedirectListener`).
    - Opens browser (via `pkg/browser`), fallback to OOB on failure.
    - Exchanges code with PKCE verifier and nonce.
    - Verifies ID token + nonce + access-token hash.
  - `startRedirectListener(...)`: binds `localhost:0` by default and uses `/auth/callback`.
  - `getCode(...)`: 120s timeout.
- **Dependencies**: `go-oidc`, `oauth2`, `pkg/browser`, `cryptoutils`, `net/http`.
- **Integration role**: Default interactive `TokenGetter` used by `DefaultIDTokenGetter`.
- **Risks**:
  - Unbuffered `doneCh`/`errCh` can block sender paths if timing races occur (e.g., timeout path).
  - Listener binds to `urlListener.Host` for user-provided redirect URL; host choice correctness depends on caller config.
  - OOB flow reduces UX/security posture relative to local callback flow.
- **Study notes**: Security-critical checks are present (state, nonce, access token hash, PKCE); good reference for CLI OAuth implementations.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/oauthflow/pkce.go`
- **Purpose**: PKCE helper generation and parameter wiring for auth-code/device-related flows.
- **Important symbols/config**:
  - `PKCE` struct (`Challenge`, `Method`, `Value`).
  - `NewPKCE(...)` reads provider discovery claim `code_challenge_methods_supported`, prefers `S256`, generates verifier from 384-bit randomness, computes SHA-256 challenge.
  - `AuthURLOpts()` and `TokenURLOpts()` expose oauth2 options.
  - `providerIsAzureBacked(...)` workaround for Azure discovery not advertising PKCE.
- **Dependencies**: `go-oidc`, `oauth2`, `cryptoutils`, `crypto/sha256`, regex.
- **Integration role**: Shared security primitive used by `interactive.go` and `device.go`.
- **Risks**:
  - Prints unsupported methods to stdout (`fmt.Printf`) from library code.
  - If provider omits PKCE methods and is not Azure-pattern-matched, flow hard-fails.
- **Study notes**: Azure-specific exception is a compatibility policy decision; review if your enterprise IdPs have similar discovery quirks.

