# Research: sources/virtualization-containers/podman/vendor/github.com/coreos/go-oidc/v3/oidc/verify.go

Source group: `group-035182-ec6aebbfd45e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/coreos/go-oidc/v3/oidc/jose.go`

**Purpose**
Defines OIDC/JWT signing algorithm constants and a canonical `allAlgs` list used when parsing signed JWTs.

**Important symbols/config**
- `RS256`…`PS512`, `EdDSA`: RFC 7518 algorithm identifiers.
- `allAlgs []jose.SignatureAlgorithm`: parse allowlist for JOSE token parsing (`jose.ParseSigned`).

**Dependencies**
- `github.com/go-jose/go-jose/v4` for typed algorithm constants.

**Integration role**
- Shared low-level primitive used by signature verification paths in `jwks.go` and `verify.go`.
- Aligns string constants used in config/filtering (`supportedAlgorithms`) with JOSE parser inputs.

**Risks**
- If algorithm sets diverge from verifier policy, parse-time acceptance and policy-time validation could drift.
- EdDSA comment says “Ed25519 using SHA-512”; EdDSA semantics can be misunderstood by maintainers if treated like RS/ES hash-selection logic.

**Study notes**
- Treat this file as authoritative algorithm vocabulary for this package.
- Compare this allowlist with `Config.SupportedSigningAlgs` behavior in `verify.go`.

---

## `sources/virtualization-containers/podman/vendor/github.com/coreos/go-oidc/v3/oidc/jwks.go`

**Purpose**
Implements `KeySet` backends for JWT signature verification:
- `StaticKeySet` for fixed in-memory public keys.
- `RemoteKeySet` for JWKS URI fetch + cache + refresh.

**Important symbols/config**
- `StaticKeySet.PublicKeys []crypto.PublicKey`: supports `*rsa.PublicKey`, `*ecdsa.PublicKey`, `ed25519.PublicKey`.
- `RemoteKeySet` fields:
  - `jwksURL`
  - `ctx` (config-carrying context; cancellation intentionally ignored)
  - `cachedKeys []jose.JSONWebKey`
  - `inflight *inflight` for single-flight refresh behavior.
- `parsedJWTKey` context key: optimization to avoid reparsing JWT after verifier already parsed it.
- `verify()`: cache-first key trial, then remote refresh if needed (especially `kid` miss), then retry.

**Dependencies**
- Crypto key types from stdlib.
- HTTP fetch via package-level `doRequest` from `oidc.go`.
- JOSE parsing/verification via `go-jose/v4`.

**Integration role**
- Primary signature validation engine behind `IDTokenVerifier` (via `KeySet` interface in `verify.go`).
- Used by provider-level verifier construction and UserInfo JWT verification path (`oidc.go`).

**Risks**
- `keysFromCache()` returns underlying slice without copy; readers are safe under lock during read, but callers receive shared slice reference.
- Background JWKS update uses context with cancel stripped (`context.WithoutCancel`), so network calls may outlive caller request lifecycle.
- Any call directly to `VerifySignature` bypasses higher-level claim checks (as warned in comments).
- Remote fetch failures after key rotation can cause transient auth failures until JWKS endpoint recovers.

**Study notes**
- Concurrency model is a custom single-flight pattern (`inflight.wait()/done()/result()`), not `x/sync/singleflight`.
- Rotation behavior follows OIDC recommendation: refresh on `kid` mismatch.
- Error paths preserve useful context (`fetching keys`, status/body on non-200).

---

## `sources/virtualization-containers/podman/vendor/github.com/coreos/go-oidc/v3/oidc/oidc.go`

**Purpose**
Core OIDC provider/client plumbing:
- Discovery (`NewProvider`)
- Direct provider construction (`ProviderConfig.NewProvider`)
- HTTP client/context wiring
- UserInfo retrieval
- Token claim helper types/parsers
- Access-token hash verification (`IDToken.VerifyAccessToken`)

**Important symbols/config**
- Scopes: `ScopeOpenID`, `ScopeOfflineAccess`.
- Context helpers:
  - `ClientContext` injects HTTP client using oauth2 key.
  - `InsecureIssuerURLContext` overrides issuer validation target.
- `Provider` stores endpoints, issuer, signing algs, raw discovery claims, and shared remote key set.
- `supportedAlgorithms` map gates discovery-advertised algs to package-supported set.
- `UserInfo(...)` supports `application/jwt` response verification via `remoteKeySet()`.
- `IDToken` user-facing model plus `Claims()` and `VerifyAccessToken()` hash logic.
- JSON compatibility helpers:
  - `stringAsBool` (`email_verified` string/bool interop)
  - `audience` (string-or-array handling)
  - `jsonTime` (int/float unix timestamp handling)
  - `unmarshalResp` with content-type-aware errors.

**Dependencies**
- `golang.org/x/oauth2` for token source and client context key.
- `net/http`, `mime`, `encoding/json`, hashing packages.
- Remote key verification via `NewRemoteKeySet`/`KeySet`.

**Integration role**
- Entry point used by callers to discover provider metadata and build verifier flows.
- Supplies shared state (`issuer`, `jwksURL`, algs) consumed by `verify.go`.
- Bridges OAuth2 token acquisition with OIDC-specific validation and UserInfo semantics.

**Risks**
- `InsecureIssuerURLContext` can weaken tenant/issuer guarantees if misused.
- Discovery algorithm filtering may yield empty `algorithms`; downstream defaults to RS256 in verifier, which can mismatch provider reality.
- UserInfo JWT verification depends on same key infrastructure; JWKS outages affect both ID token and UserInfo JWT paths.
- Minor typo-level docs/comments (“convinent”, etc.) indicate non-critical polish gaps only.

**Study notes**
- Distinguish metadata discovery-time validation from token-time validation (split across this file and `verify.go`).
- `Provider.Claims()` only works when `rawClaims` is populated (discovery path), not always when built from `ProviderConfig`.

---

## `sources/virtualization-containers/podman/vendor/github.com/coreos/go-oidc/v3/oidc/verify.go`

**Purpose**
Implements ID token verification policy and orchestration:
- Signature algorithm policy
- Signature verification via `KeySet`
- Issuer/audience/expiry/nbf checks
- Distributed claim resolution helper
- Verifier construction from provider/manual inputs

**Important symbols/config**
- `KeySet` interface abstraction for signature verification backend.
- `Config` toggles:
  - `ClientID`, `SkipClientIDCheck`
  - `SupportedSigningAlgs`
  - `SkipExpiryCheck`, `SkipIssuerCheck`
  - `Now` test hook
  - `InsecureSkipSignatureCheck` (“none” acceptance; unsafe unless tightly controlled).
- `IDTokenVerifier.Verify(...)` flow:
  - Parse signed JWT with allowed algs.
  - Reject 0 or multiple signatures.
  - Verify signature (or unsafe payload path).
  - Unmarshal claims and build `IDToken`.
  - Validate issuer/audience/time constraints.
- Google issuer compatibility exception:
  - accepts `accounts.google.com` only when expected issuer is `https://accounts.google.com`.
- `TokenExpiredError` typed error for expiry failures.

**Dependencies**
- `go-jose/v4` for JWT parse/signature metadata.
- `oauth2` for nonce auth option helper.
- `doRequest` for distributed claim fetch flow.

**Integration role**
- Main enforcement layer that callers invoke (`verifier.Verify(...)`).
- Delegates cryptographic proof to `KeySet` implementations in `jwks.go`.
- Consumes provider-discovered algorithm policy from `oidc.go` (`Provider.newVerifier` copy-on-write logic).

**Risks**
- `InsecureSkipSignatureCheck` is a high-risk bypass; only safe in narrow trusted-token-endpoint scenarios.
- `SkipIssuerCheck` and `SkipClientIDCheck` can silently weaken core OIDC guarantees.
- `resolveDistributedClaim` does an outbound fetch + nested token verify, expanding trust/network surface.
- `Verify` does not perform nonce validation by design; caller must enforce it externally.

**Study notes**
- Security boundaries are intentionally layered:
  - `Verify` handles semantic checks.
  - `KeySet.VerifySignature` handles cryptographic signature only.
- `parsedJWTKey` optimization links this file with `jwks.go` to avoid duplicate parse cost on normal path.

