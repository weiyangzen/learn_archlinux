# Research: sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/registered_claims.go

Source group: `group-033398-2d92a6716c41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/.gitignore`
- **Purpose:** Repo hygiene for upstream jwt module.
- **Important symbols/config:** Ignores `.DS_Store`, `bin`, `.idea/`.
- **Dependencies:** None.
- **Integration role:** No runtime impact; only affects contributor workflows.
- **Risks:** Minimal; could hide locally built artifacts during debugging.
- **Study notes:** Confirms this vendored subtree mirrors a standalone upstream repo layout.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/LICENSE`
- **Purpose:** MIT license grant and liability disclaimer.
- **Important symbols/config:** Copyright attribution to Dave Grijalva and golang-jwt maintainers.
- **Dependencies:** None.
- **Integration role:** Governs legal redistribution/use of vendored code in Moby.
- **Risks:** Compliance risk if notices are removed in downstream redistribution.
- **Study notes:** Standard permissive license; no copyleft obligations.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/MIGRATION_GUIDE.md`
- **Purpose:** Breaking-change migration guidance (especially v5).
- **Important symbols/config:** New import path `github.com/golang-jwt/jwt/v5`; parser options (`WithLeeway`, `WithAudience`, etc.); `Claims` redesign; `Token.Signature` now `[]byte`; `Sign/Verify` now byte-based signatures.
- **Dependencies:** References examples/tests and parser/validator API.
- **Integration role:** Upgrade map for consumers moving from v3/v4 behavior.
- **Risks:** Silent behavior shifts if teams only change import path (e.g., `iat` no longer checked by default).
- **Study notes:** Key conceptual shift is separation of claims data access from validation logic.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/README.md`
- **Purpose:** High-level usage, security caveats, supported algorithms, install/docs links.
- **Important symbols/config:** Advises validating `alg`; documents `UnsafeAllowNoneSignatureType` handling for `alg=none`.
- **Dependencies:** RFC7519 references; docs site; pkg.go.dev examples.
- **Integration role:** Primary operational guidance for integrators.
- **Risks:** Users may overlook strict parser options and algorithm allowlisting.
- **Study notes:** Security guidance here aligns with parser option `WithValidMethods`.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/SECURITY.md`
- **Purpose:** Vulnerability reporting and supported-version policy.
- **Important symbols/config:** v5 supported (as of Nov 2024), possible critical backports for v4; report via GitHub Security Advisory.
- **Dependencies:** GitHub security workflow.
- **Integration role:** Defines disclosure channel for vendor consumers.
- **Risks:** Policy date-bound; may become stale without update.
- **Study notes:** Good reference for maintenance expectations when pinned in vendor.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/VERSION_HISTORY.md`
- **Purpose:** Historical change log summary for pre-v5 and v4 transition context.
- **Important symbols/config:** Notable security fix mention (CVE-2020-26160), API-break history.
- **Dependencies:** Links to GitHub PRs/releases.
- **Integration role:** Backward compatibility archaeology for old behavior in downstream code.
- **Risks:** Not the canonical current changelog; easy to misread as latest source of truth.
- **Study notes:** Useful for diagnosing legacy token-validation assumptions.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/claims.go`
- **Purpose:** Defines core `Claims` interface for validation.
- **Important symbols/config:** Getter-only contract (`exp`, `iat`, `nbf`, `iss`, `sub`, `aud`).
- **Dependencies:** `NumericDate`, `ClaimStrings`.
- **Integration role:** Decouples claim storage representation from validator logic.
- **Risks:** Custom claims must implement all getters correctly or validation breaks subtly.
- **Study notes:** Central to v5 redesign; no `Valid()` here.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/doc.go`
- **Purpose:** Package-level godoc entry.
- **Important symbols/config:** Declares package `jwt` and short description.
- **Dependencies:** None.
- **Integration role:** Documentation only.
- **Risks:** Reference URL points to older draft-style JWT doc string.
- **Study notes:** Minimal file; behavior-free.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/ecdsa.go`
- **Purpose:** ECDSA signing/verification implementation for ES256/384/512.
- **Important symbols/config:** `SigningMethodECDSA`, globals `SigningMethodES256/384/512`, `ErrECDSAVerification`; init-time registration.
- **Dependencies:** `crypto/ecdsa`, `crypto.Hash`, `math/big`, shared error helpers.
- **Integration role:** Plugged via `RegisterSigningMethod`; parser resolves by `alg`.
- **Risks:** Strict key-type and curve-bit checks; signature length mismatch fails hard; hash availability dependency.
- **Study notes:** Signature format is raw concatenated fixed-width `r||s` bytes, not ASN.1 DER.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/ecdsa_utils.go`
- **Purpose:** PEM parsing helpers for ECDSA keys.
- **Important symbols/config:** `ParseECPrivateKeyFromPEM`, `ParseECPublicKeyFromPEM`, `ErrNotECPublicKey`, `ErrNotECPrivateKey`.
- **Dependencies:** `encoding/pem`, `crypto/x509`.
- **Integration role:** Utility entrypoints for application key loading.
- **Risks:** Accepts multiple encodings (EC private, PKCS8, cert public key), so callers must ensure expected key provenance.
- **Study notes:** Public parse supports cert fallback (`x509.ParseCertificate`).

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/ed25519.go`
- **Purpose:** EdDSA (`Ed25519`) signing/verification method.
- **Important symbols/config:** `SigningMethodEd25519`, global `SigningMethodEdDSA`, `ErrEd25519Verification`; sign path expects `crypto.Signer`.
- **Dependencies:** `crypto/ed25519`, `crypto.Signer`.
- **Integration role:** Registered algorithm `"EdDSA"` in signing method registry.
- **Risks:** Key type constraints are strict; invalid public key length returns `ErrInvalidKey`.
- **Study notes:** Sign uses `crypto.Hash(0)` intentionally (Ed25519 handles hashing internally).

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/ed25519_utils.go`
- **Purpose:** PEM parsing helpers for Ed25519 keys.
- **Important symbols/config:** `ParseEdPrivateKeyFromPEM`, `ParseEdPublicKeyFromPEM`, type errors for Ed keys.
- **Dependencies:** `x509` PKCS8/PKIX parsers, PEM decoding.
- **Integration role:** Bridges key material from files/certs into accepted runtime key types.
- **Risks:** Strict type assertions; non-Ed keys in valid PEM parse still fail.
- **Study notes:** Returns `crypto.PrivateKey/PublicKey` interfaces, not concrete-only signatures.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/errors.go`
- **Purpose:** Shared error taxonomy and composition utilities.
- **Important symbols/config:** Sentinel errors (`ErrTokenMalformed`, `ErrTokenInvalidClaims`, etc.); `joinedError`; `newError` wraps multiple `%w`.
- **Dependencies:** `errors`, `fmt`, `strings`.
- **Integration role:** Enables consistent classification + `errors.Is` matching across parser/validator/signing methods.
- **Risks:** Multiple wrapped causes can complicate naive string-based error checks.
- **Study notes:** `joinedError` intentionally comma-joins messages instead of newline style from `errors.Join`.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/hmac.go`
- **Purpose:** HMAC signing/verification for HS256/384/512.
- **Important symbols/config:** `SigningMethodHMAC`, globals for each variant, `ErrSignatureInvalid`.
- **Dependencies:** `crypto/hmac`, `crypto.Hash`.
- **Integration role:** Symmetric-key JWT support via registry.
- **Risks:** Accepts only `[]byte` keys; weak human-derived secrets remain an app-layer security risk.
- **Study notes:** Uses constant-time `hmac.Equal` for comparison.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/map_claims.go`
- **Purpose:** Default dynamic claims implementation (`map[string]any`).
- **Important symbols/config:** `MapClaims` plus parsing helpers (`parseNumericDate`, `parseClaimsString`, `parseString`).
- **Dependencies:** `encoding/json`, shared types/errors.
- **Integration role:** Default claim type in parser/token creation.
- **Risks:** Loose typing can hide malformed claims until validation; `json.Number` float conversion may lose precision for extreme values.
- **Study notes:** Missing fields often map to zero/nil without error; callers should enforce required-claim options.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/none.go`
- **Purpose:** Implements spec-required but unsafe `alg=none`.
- **Important symbols/config:** `SigningMethodNone`, `UnsafeAllowNoneSignatureType`, `NoneSignatureTypeDisallowedError`.
- **Dependencies:** Signing method registry, shared errors.
- **Integration role:** Allows explicit opt-in only; default posture blocks unsigned tokens.
- **Risks:** Misuse of unsafe constant in app code can re-enable classic JWT bypass class.
- **Study notes:** Verify requires both explicit magic key type and empty signature bytes.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/parser.go`
- **Purpose:** Core token parse/decode/verify/validate pipeline.
- **Important symbols/config:** `Parser` fields (`validMethods`, `useJSONNumber`, validator and decode flags); `Parse`, `ParseWithClaims`, `ParseUnverified`, `DecodeSegment`, `splitToken`.
- **Dependencies:** Base64, JSON, string splitting, signing method registry, validator, token types.
- **Integration role:** Main runtime entrypoint for JWT ingestion.
- **Risks:** `ParseUnverified` can be dangerous if misused; missing `WithValidMethods` leaves `alg` downgrade risk; `WithoutClaimsValidation` disables checks.
- **Study notes:** Verification supports single key or `VerificationKeySet`; signature stored decoded (`[]byte`).

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/parser_option.go`
- **Purpose:** Functional options controlling parser and validator behavior.
- **Important symbols/config:** Security-relevant options: `WithValidMethods`, `WithAudience`/`WithAllAudiences`, `WithIssuer`, `WithSubject`, `WithLeeway`, `WithIssuedAt`, `WithPaddingAllowed`, `WithStrictDecoding`, `WithoutClaimsValidation`.
- **Dependencies:** `time`, `Parser`/`Validator` internals.
- **Integration role:** Policy surface for secure-by-configuration token validation.
- **Risks:** Misconfiguration (e.g., skipping validation, allowing padded non-standard decode) can weaken security/interoperability guarantees.
- **Study notes:** Options mutate parser-owned validator directly.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/registered_claims.go`
- **Purpose:** Strongly typed standard JWT registered claims struct.
- **Important symbols/config:** Fields for `iss/sub/aud/exp/nbf/iat/jti`; getter implementations for `Claims`.
- **Dependencies:** `NumericDate`, `ClaimStrings`.
- **Integration role:** Preferred base for custom claims via embedding.
- **Risks:** If used alone, private/public custom claims are not represented.
- **Study notes:** Cleaner than `MapClaims` for compile-time expectations.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/rsa.go`
- **Purpose:** RSA PKCS#1 v1.5 signing/verification for RS256/384/512.
- **Important symbols/config:** `SigningMethodRSA` and variant globals; init registration.
- **Dependencies:** `crypto/rsa`, hash functions, random source.
- **Integration role:** Asymmetric JWT support for common RS* algorithms.
- **Risks:** Strict key typing; uses PKCS1v15 mode (expected for RS* JWT) which has different properties than PSS.
- **Study notes:** Signature input/output is raw bytes; base64 wrapping done elsewhere.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/rsa_pss.go`
- **Purpose:** RSA-PSS signing/verification for PS256/384/512.
- **Important symbols/config:** `SigningMethodRSAPSS` with `Options` and optional `VerifyOptions`; defaults sign with `SaltLengthEqualsHash`, verify allows `SaltLengthAuto`.
- **Dependencies:** `crypto/rsa`, embedded `SigningMethodRSA`.
- **Integration role:** Standards-aligned PS* support with backward-compat verify flexibility.
- **Risks:** More permissive verify salt option improves compatibility but broadens acceptance.
- **Study notes:** Compatibility comments explain historical non-RFC signer behavior handling.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/rsa_utils.go`
- **Purpose:** PEM/cert RSA key parsing helpers.
- **Important symbols/config:** Parse functions for private/public keys (with deprecated password variant), key-type error sentinels.
- **Dependencies:** `pem`, `x509`, `rsa`.
- **Integration role:** Common utility for loading keys into runtime verification/signing.
- **Risks:** Password-based PEM decrypt helper relies on deprecated insecure RFC1423 mechanism.
- **Study notes:** Public key parse attempts PKIX, cert, then PKCS1 in order.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/signing_method.go`
- **Purpose:** Pluggable algorithm registry and interface contract.
- **Important symbols/config:** `SigningMethod` interface (`Sign`, `Verify`, `Alg`); global map + RW mutex; `RegisterSigningMethod`, `GetSigningMethod`, `GetAlgorithms`.
- **Dependencies:** `sync`.
- **Integration role:** Central dispatch from token `alg` header to algorithm implementation.
- **Risks:** Global mutable registry means runtime overrides are possible; depends on init ordering.
- **Study notes:** Thread-safe map access prevents race issues during registration/lookup.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/staticcheck.conf`
- **Purpose:** Static analysis policy for upstream repo.
- **Important symbols/config:** Enables `all` checks minus selected style/doc checks (`ST1000`, `ST1003`, `ST1016`, `ST1023`).
- **Dependencies:** Staticcheck toolchain.
- **Integration role:** Dev quality gate only; no runtime effect in vendored use.
- **Risks:** Excluded checks may hide stylistic/API naming issues, not core security logic issues.
- **Study notes:** Indicates maintainers prioritize broad linting with targeted suppressions.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/token.go`
- **Purpose:** Token model plus token creation/signing APIs.
- **Important symbols/config:** `Token` struct (`Raw`, `Method`, `Header`, `Claims`, `Signature []byte`, `Valid`); `Keyfunc`; `VerificationKey(Set)` generics-like type union; `New`, `NewWithClaims`, `SigningString`, `SignedString`, `EncodeSegment`.
- **Dependencies:** JSON marshal, base64url, signing methods.
- **Integration role:** Producer-side JWT construction and parser-side token container.
- **Risks:** Caller-controlled `Header` and `Method` require careful algorithm/key matching.
- **Study notes:** `SignedString` signs the marshaled header+claims; encoding centralized in token method.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/token_option.go`
- **Purpose:** Reserved extension hook for token-construction options.
- **Important symbols/config:** `type TokenOption func(*Token)`.
- **Dependencies:** None.
- **Integration role:** Forward-compat API scaffold; currently unused.
- **Risks:** None now; future behavior may appear without interface change.
- **Study notes:** Presence indicates planned non-breaking expansion path.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/types.go`
- **Purpose:** Core JWT value types and JSON serialization behavior.
- **Important symbols/config:** Global knobs `TimePrecision`, `MarshalSingleStringAsArray`; `NumericDate` marshal/unmarshal; `ClaimStrings` flexible single-or-array handling.
- **Dependencies:** `time`, `math`, `encoding/json`.
- **Integration role:** Governs claim encoding semantics across parser/token paths.
- **Risks:** Global mutable settings can affect process-wide behavior; float-based timestamp conversion may lose precision at extremes.
- **Study notes:** `aud` interoperability is configurable; default favors array output even for one item.

## `sources/virtualization-containers/moby/vendor/github.com/golang-jwt/jwt/v5/validator.go`
- **Purpose:** Claims validation engine used by parser and optionally standalone.
- **Important symbols/config:** `Validator` policy fields (leeway, time func, required/expected claims), `ClaimsValidator` extension interface, `Validate` aggregation flow, per-claim verify helpers.
- **Dependencies:** `time`, `slices`, shared errors/types.
- **Integration role:** Enforces semantic claim validity after signature verification.
- **Risks:** Using `NewValidator` without signature verification can produce false security confidence; options materially alter security posture.
- **Study notes:** Custom `Validate()` errors are appended, not replacing standard checks (safer than old `Valid()` override pattern).

