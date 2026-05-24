# Research: sources/virtualization-containers/skopeo/vendor/github.com/coreos/go-oidc/v3/oidc/verify.go

Source group: `group-037271-3069599bb3da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/coreos/go-oidc/v3/oidc/jose.go`

- **Purpose**: Centralizes JOSE signing algorithm identifiers used across token parsing/verification.
- **Important symbols/config**:
  - `RS256/384/512`, `ES256/384/512`, `PS256/384/512`, `EdDSA` string constants (RFC 7518 naming).
  - `allAlgs []jose.SignatureAlgorithm`: allowlist passed to `jose.ParseSigned(...)` in other files.
- **Dependencies**: `github.com/go-jose/go-jose/v4` for canonical algorithm types/constants.
- **Integration role**: Shared algorithm vocabulary for both static and remote key verification paths.
- **Risks**:
  - If this list diverges from verifier policy, parse/verify behavior can become inconsistent.
  - Includes broad set; security posture depends on stricter filtering in verifier config (`verify.go`).
- **Study notes**:
  - This file is policy-adjacent: changing values affects all JWT parsing entry points.
  - `allAlgs` is parse-time permissiveness, not final trust policy.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/coreos/go-oidc/v3/oidc/jwks.go`

- **Purpose**: Implements `KeySet` verification against either static public keys or remote JWKS (`jwks_uri`), with caching and request de-duplication.
- **Important symbols/config**:
  - `StaticKeySet{PublicKeys []crypto.PublicKey}` and `VerifySignature(...)`.
  - `RemoteKeySet` fields: `jwksURL`, `ctx` (config context), `mu`, `inflight`, `cachedKeys`.
  - `newRemoteKeySet`: uses `context.WithoutCancel(ctx)` intentionally (keeps config values, ignores cancellation lifecycle).
  - `parsedJWTKey`: context key for reusing pre-parsed `*jose.JSONWebSignature`.
  - `keysFromRemote`: singleflight-like pattern via custom `inflight` struct/channel.
- **Dependencies**:
  - Crypto key types (`rsa`, `ecdsa`, `ed25519`), HTTP GET, `go-jose` JWS/JWK parsing.
  - Helper functions from package (`doRequest`, `unmarshalResp`).
- **Integration role**:
  - Used by `IDTokenVerifier` (`verify.go`) as signature backend.
  - Used by `Provider.UserInfo` when response is JWT (`oidc.go`).
- **Risks**:
  - `RemoteKeySet` background refresh ignores caller cancellation for fetch execution; only wait can be canceled.
  - Cache update is all-or-nothing per fetch; repeated network failures keep stale/empty cache.
  - No explicit cache TTL/backoff logic here; refresh mainly triggered by verify miss / `kid` mismatch.
  - Static key type comment omits `ed25519` though code supports it (doc drift).
- **Study notes**:
  - Verification tries cache first, then remote JWKS (key rotation strategy aligned with OIDC guidance).
  - Multiple signatures in JWT are not handled here; upstream verifier constrains signature count.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/coreos/go-oidc/v3/oidc/oidc.go`

- **Purpose**: Core OIDC provider/discovery, endpoint metadata, UserInfo retrieval, token claim helpers, and utility decoding primitives.
- **Important symbols/config**:
  - Scopes: `ScopeOpenID`, `ScopeOfflineAccess`.
  - Context helpers: `ClientContext` (inject custom HTTP client), `InsecureIssuerURLContext` (issuer override for off-spec providers).
  - `Provider` with discovery metadata, algorithm list, and shared remote keyset cache.
  - `supportedAlgorithms` map: package-supported ID token signing algs.
  - `ProviderConfig` + `NewProvider(ctx)` for manual/off-spec metadata bootstrap.
  - `NewProvider(ctx, issuer)` for discovery via `/.well-known/openid-configuration`.
  - `UserInfo(...)`: supports JSON and `application/jwt` userinfo payloads.
  - `IDToken.VerifyAccessToken(...)`: computes OIDC `at_hash` from signing alg family.
- **Dependencies**:
  - `golang.org/x/oauth2`, HTTP/mime/json/time, crypto hash packages, shared JWKS verifier.
- **Integration role**:
  - Entry point for constructing provider state used by `verify.go` verifier factory methods.
  - Supplies shared `KeySet` and algorithm constraints to verification flow.
- **Risks**:
  - `InsecureIssuerURLContext` can weaken issuer validation in multi-tenant scenarios.
  - `VerifyAccessToken` correctness depends on preserved `sigAlgorithm` from parsed JWT header.
  - Discovery/metadata parsing trusts remote content type loosely via `unmarshalResp`.
  - `Provider.Claims` unavailable for manual `ProviderConfig.NewProvider` unless `rawClaims` is set (expected but easy to miss).
- **Study notes**:
  - `doRequest` consistently honors context-injected HTTP client across package.
  - `stringAsBool` and flexible `audience`/`jsonTime` parsing are interoperability shims for non-strict providers.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/coreos/go-oidc/v3/oidc/verify.go`

- **Purpose**: Implements ID token verification pipeline (parse, signature verification, issuer/audience/time checks, distributed claims handling).
- **Important symbols/config**:
  - `KeySet` interface abstraction for signature verification backend.
  - `IDTokenVerifier{keySet, config, issuer}` and constructor `NewVerifier`.
  - `Config` controls checks: `ClientID`, `SupportedSigningAlgs`, skip flags, custom clock, insecure signature bypass.
  - Provider helpers: `Verifier` (background JWKS context) and `VerifierContext`.
  - `Verify(...)` workflow:
    - Builds allowed JOSE alg list (defaults to `RS256` if none supplied).
    - Parses signed JWT with alg constraints.
    - Enforces single signature.
    - Verifies signature via `KeySet` unless `InsecureSkipSignatureCheck`.
    - Validates issuer, audience/client ID, expiry, optional `nbf` (5 min skew allowance).
  - `resolveDistributedClaim(...)`: fetches and verifies distributed claim JWT.
- **Dependencies**:
  - `go-jose` for signed JWT handling, HTTP/io/json/time, oauth2 for nonce helper.
  - Package-level helpers/types from other files (`parsedJWTKey`, `idToken`, `doRequest`).
- **Integration role**:
  - Security-critical validator used after provider discovery/manual config setup.
  - Feeds `IDToken` object consumed by application logic and optional access-token hash validation.
- **Risks**:
  - `InsecureSkipSignatureCheck` is dangerous outside tightly controlled token-endpoint flows.
  - If `SkipIssuerCheck`/`SkipClientIDCheck` used incorrectly, token substitution risks increase.
  - Distributed claim resolution does outbound HTTP and token verify; endpoint trust and latency/failure behavior matter.
  - Google issuer compatibility exception is intentionally narrow; other off-spec issuers will fail unless checks are skipped.
- **Study notes**:
  - Optimization: parsed JWS is passed via context (`parsedJWTKey`) to avoid double parse in keyset verification.
  - Error typing includes `TokenExpiredError`, useful for caller-specific handling.


