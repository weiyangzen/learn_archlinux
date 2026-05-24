# Research: sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/ec_key_no_openssl.go

Source group: `group-027640-052266ca4b36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/CODE-OF-CONDUCT.md`
- **Purpose:** Declares community behavior policy for vendored `libtrust`.
- **Important config/symbols:** None; single link to Containers community CoC.
- **Dependencies:** External policy at `containers/common`.
- **Integration role:** Compliance/governance metadata for redistributed source.
- **Risks / study notes:** Policy is delegated by URL; upstream link drift would affect clarity.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/CONTRIBUTING.md`
- **Purpose:** Points contributors to Docker’s contribution workflow.
- **Important config/symbols:** None; reference-only.
- **Dependencies:** External Docker CONTRIBUTING document.
- **Integration role:** Historical process context for vendored project.
- **Risks / study notes:** Contribution flow likely stale for current `containers/*` ownership.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/LICENSE`
- **Purpose:** Apache-2.0 license grant and conditions.
- **Important config/symbols:** Standard Apache terms (copyright, patent grant, NOTICE handling).
- **Dependencies:** None (self-contained legal text).
- **Integration role:** Governs reuse/distribution of vendored code.
- **Risks / study notes:** Redistribution must preserve notices and license text.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/MAINTAINERS`
- **Purpose:** Historical maintainer contacts.
- **Important config/symbols:** Human contact list only.
- **Dependencies:** None.
- **Integration role:** Provenance/ownership trace.
- **Risks / study notes:** Likely outdated due to project deprecation.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/README.md`
- **Purpose:** High-level scope: identity/authz via public-key crypto and trust graph.
- **Important config/symbols:** States deprecation warning and future integration into `docker/distribution`.
- **Dependencies:** TLS x509, signatures, challenge flow (conceptual).
- **Integration role:** Architectural intent for all package APIs.
- **Risks / study notes:** Explicitly “no longer actively developed”; maintenance/security debt risk.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/SECURITY.md`
- **Purpose:** Security disclosure routing to Containers security policy.
- **Important config/symbols:** External policy link only.
- **Dependencies:** `containers/common` security process.
- **Integration role:** Incident reporting path for vendored component.
- **Risks / study notes:** Delegated URL dependency; local repo has no custom process details.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/certificates.go`
- **Purpose:** Certificate generation/loading utilities for self-signed server/client certs and CA pools.
- **Important symbols/config:** `certTemplateInfo`, `GenerateSelfSignedServerCert`, `GenerateSelfSignedClientCert`, `GenerateCACert(Pool)`, `LoadCertificateBundle/Pool`.
- **Dependencies:** `crypto/x509`, `pem`, libtrust `PublicKey`/`PrivateKey`.
- **Integration role:** Supplies TLS material used by key manager and identity-auth flows.
- **Risks / study notes:** Uses fixed `SerialNumber: 0`; cert uniqueness/revocation tracking is weak. 10-year validity and backdated `NotBefore` are permissive defaults.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/doc.go`
- **Purpose:** Package-level documentation summary.
- **Important symbols/config:** Declares auth methods (x509/challenge/signature) and distributed trust graph.
- **Dependencies:** None executable.
- **Integration role:** Canonical package intent for maintainers/readers.
- **Risks / study notes:** Conceptual description may exceed what this vendored subset is actively used for.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/ec_key.go`
- **Purpose:** EC (P-256/384/521) public/private key implementation, JWK/PEM serialization, sign/verify, generation.
- **Important symbols/config:** `ecPublicKey`, `ecPrivateKey`, `fromECPublicKey`, `Verify`, `Sign`, `ec*FromMap`, `GenerateECP*PrivateKey`.
- **Dependencies:** `crypto/ecdsa`, `elliptic`, `x509`, JOSE helpers in `util.go`, signature alg mapping in `hash.go`.
- **Integration role:** One of two core key backends behind `PublicKey`/`PrivateKey` interfaces.
- **Risks / study notes:** Comment typo (`GenerateECP521PrivateKey generates aß...`). Signature algorithm choice is curve-fixed; `hashID` input is ignored for EC signing by design.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/ec_key_no_openssl.go`
- **Purpose:** Non-OpenSSL EC signing implementation.
- **Important symbols/config:** Build tag `!libtrust_openssl`; `ecPrivateKey.sign`.
- **Dependencies:** Go stdlib `ecdsa.Sign`.
- **Integration role:** Default EC signing path unless OpenSSL build tag enabled.
- **Risks / study notes:** Hash choice still driven by key’s configured algorithm, not caller hash hint.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/ec_key_openssl.go`
- **Purpose:** OpenSSL-tagged EC signing variant.
- **Important symbols/config:** Build tag `libtrust_openssl`; `ecPrivateKey.sign` uses `ecdsa.HashSign`.
- **Dependencies:** Non-standard API surface (`ecdsa.HashSign`) via build-specific environment.
- **Integration role:** Optional accelerated/alternate signing backend.
- **Risks / study notes:** Behavior portability depends on custom/OpenSSL-enabled crypto implementation availability.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/filter.go`
- **Purpose:** Filters `PublicKey` list by extended `hosts` pattern.
- **Important symbols/config:** `FilterByHosts(keys, host, includeEmpty)`, `filepath.Match`.
- **Dependencies:** Extended metadata set on keys (PEM/JWK headers).
- **Integration role:** Host trust selection in TLS client config bootstrapping.
- **Risks / study notes:** Multiple matching patterns can append the same key multiple times (no dedupe/break after match).

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/hash.go`
- **Purpose:** Signature algorithm registry/mapping for RSA and EC.
- **Important symbols/config:** `signatureAlgorithm`, `rs256/384/512`, `es256/384/512`, lookup helpers.
- **Dependencies:** `crypto.Hash` registrations for SHA-2 families.
- **Integration role:** Shared algorithm negotiation for key sign/verify paths.
- **Risks / study notes:** RSA defaults to RS256 when unknown hashID is passed to selection helper.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/jsonsign.go`
- **Purpose:** JWS-like JSON payload signing, multi-signature handling, pretty embedded signature format, verification.
- **Important symbols/config:** `JSONSignature`, `Sign`, `SignWithChain`, `Verify`, `VerifyChains`, `ParseJWS`, `ParsePrettySignature`, `PrettySignature`, `Merge`.
- **Dependencies:** `crypto/x509`, libtrust key interfaces, JOSE base64 helpers.
- **Integration role:** Higher-level signed JSON transport artifact on top of key primitives.
- **Risks / study notes:** `Verify` intentionally does not validate cert chains; callers must use `VerifyChains` when chain trust matters. `protectedHeader` injects current timestamp per signature, affecting deterministic reproducibility.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/key.go`
- **Purpose:** Core `PublicKey`/`PrivateKey` interfaces and format conversion/parsing entrypoints (PEM/JWK).
- **Important symbols/config:** interface contracts; `FromCryptoPublicKey/PrivateKey`; `Unmarshal*PEM/JWK/JWKSet`.
- **Dependencies:** EC/RSA concrete implementations, `x509`, `pem`, `encoding/json`.
- **Integration role:** Main abstraction layer consumed by certificate, TLS, and JSON-sign modules.
- **Risks / study notes:** Parsing mutates maps via helper deletion (`stringFromMap`), which is intentional but relevant for debugging/extension behavior.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/key_files.go`
- **Purpose:** Filesystem persistence for keys and key sets in PEM/JWK forms.
- **Important symbols/config:** `LoadKeyFile`, `LoadPublicKeyFile`, `SaveKey`, `SavePublicKey`, key-set loaders/adders, `ErrKeyFileDoesNotExist`.
- **Dependencies:** `os`, `pem`, `encoding/json`, parser functions from `key.go`.
- **Integration role:** Bridges runtime key objects with on-disk trust store files.
- **Risks / study notes:** Private keys saved `0600`, public/keyset `0644` (reasonable defaults). Legacy `ioutil` API used throughout.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/key_manager.go`
- **Purpose:** Manages authorized client keys and builds TLS server configs for identity or cert auth.
- **Important symbols/config:** `ClientKeyManager`, `NewClientKeyManager`, `RegisterTLSConfig`, `NewIdentityAuthTLSConfig`, `NewCertAuthTLSConfig`, `newTLSConfig`, `parseAddr`.
- **Dependencies:** `crypto/tls`, `x509`, key-file loaders, certificate generation functions.
- **Integration role:** Runtime orchestration layer tying trust keys to mTLS server behavior.
- **Risks / study notes:** `MinVersion: tls.VersionTLS10` is outdated/weak by modern standards. File watching for key reload is TODO (stale trust data risk).

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/rsa_key.go`
- **Purpose:** RSA public/private key implementation, JWK/PEM serialization, sign/verify, generation.
- **Important symbols/config:** `rsaPublicKey`, `rsaPrivateKey`, `Verify` (PKCS#1 v1.5), `Sign`, `rsa*FromMap`, `GenerateRSA*PrivateKey`.
- **Dependencies:** `crypto/rsa`, `x509`, hash mapping helpers, JOSE helpers.
- **Integration role:** Second core key backend behind shared key interfaces.
- **Risks / study notes:** Uses RSASSA-PKCS1-v1_5 (not PSS). JWK private parsing expects CRT params (strict; may reject minimal private JWKs).

### `sources/virtualization-containers/buildah/vendor/github.com/containers/libtrust/util.go`
- **Purpose:** Utility layer for trust-key bootstrap, TLS client identity auth setup, JOSE encoding/decoding, key-ID derivation, parsing helpers.
- **Important symbols/config:** `LoadOrCreateTrustKey`, `NewIdentityAuthTLSClientConfig`, `keyIDFromCryptoKey`, `joseBase64UrlEncode/Decode`, PEM header helpers, RSA/EC param parsers.
- **Dependencies:** TLS/x509/network/url/path/os plus package key/cert functions.
- **Integration role:** Central glue for client-side trust onboarding and low-level encoding/parsing shared by EC/RSA/JWS modules.
- **Risks / study notes:** `NewIdentityAuthTLSClientConfig` performs live TLS dial during config creation (side effects/timeouts). Host bootstrap with `trustUnknownHosts` can persist newly seen host keys automatically. `serializeRSAPublicExponentParam` loop indexes past a 4-byte buffer (`i < 8`), a likely panic bug.

