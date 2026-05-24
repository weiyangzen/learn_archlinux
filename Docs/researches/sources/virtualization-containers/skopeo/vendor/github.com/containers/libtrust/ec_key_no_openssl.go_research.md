# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/ec_key_no_openssl.go

Source group: `group-037253-17899a2e3887`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/CODE-OF-CONDUCT.md`
- **Purpose:** Declares community behavior policy for `libtrust`.
- **Important config/symbols:** External reference to Containers Community Code of Conduct.
- **Dependencies:** Policy lives in `containers/common` repo link, not locally vendored.
- **Integration role:** Governance metadata only; no runtime impact.
- **Risks/study notes:** Link drift is possible over time; verify policy location if auditing compliance.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/CONTRIBUTING.md`
- **Purpose:** Contributor onboarding pointer.
- **Important config/symbols:** Delegates process to Docker contribution guidelines.
- **Dependencies:** External doc dependency on `docker/docker` CONTRIBUTING.
- **Integration role:** Process documentation only.
- **Risks/study notes:** Historical pointer may be stale since project is effectively legacy/vendored.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/LICENSE`
- **Purpose:** Apache-2.0 license text and copyright notice.
- **Important config/symbols:** Standard Apache clauses for redistribution, patent grant, disclaimer.
- **Dependencies:** None (self-contained legal text).
- **Integration role:** Defines legal use conditions for this vendored subtree.
- **Risks/study notes:** Downstream redistribution must preserve notices and license copy.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/MAINTAINERS`
- **Purpose:** Historical maintainer list.
- **Important config/symbols:** Named individuals and contact/github handles.
- **Dependencies:** None.
- **Integration role:** Project metadata only.
- **Risks/study notes:** Likely outdated given inactive status.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/README.md`
- **Purpose:** High-level project description and deprecation warning.
- **Important config/symbols:** States auth methods (x509/signature/key challenge) and trust-graph model.
- **Dependencies:** Mentions planned move into `docker/distribution`.
- **Integration role:** Context for why library exists in registry/auth ecosystem.
- **Risks/study notes:** Warning indicates maintenance risk; treat code as legacy.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/SECURITY.md`
- **Purpose:** Security disclosure policy pointer.
- **Important config/symbols:** Delegates to Containers Projects security policy.
- **Dependencies:** External `containers/common` SECURITY doc.
- **Integration role:** Security process metadata.
- **Risks/study notes:** Policy location may change; re-validate during audits.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/certificates.go`
- **Purpose:** Certificate template/generation helpers and PEM certificate loading.
- **Important symbols/config:** `certTemplateInfo`, `GenerateSelfSignedServerCert`, `GenerateSelfSignedClientCert`, `GenerateCACertPool`, `LoadCertificateBundle/Pool`.
- **Dependencies:** `crypto/x509`, `crypto/rand`, `encoding/pem`, libtrust `PublicKey`/`PrivateKey`.
- **Integration role:** Bridges libtrust keys into TLS certs/pools for identity/cert auth flows.
- **Risks/study notes:** Certificate serial is always `0` (non-unique); `LoadCertificateBundle` fails on any non-`CERTIFICATE` PEM block.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/doc.go`
- **Purpose:** Package-level API narrative.
- **Important symbols/config:** Describes auth via key identity and trust graph concepts.
- **Dependencies:** None (doc comment).
- **Integration role:** Establishes intended scope for consumers.
- **Risks/study notes:** Conceptual model may exceed what current vendored code still actively supports.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/ec_key.go`
- **Purpose:** EC public/private key implementation, JWK/PEM marshal/unmarshal, sign/verify, keygen.
- **Important symbols/config:** `ecPublicKey`, `ecPrivateKey`, `fromECPublicKey`, `Verify`, `Sign`, `GenerateECP256/384/521PrivateKey`.
- **Dependencies:** `crypto/ecdsa`, `elliptic`, `x509`, JOSE helpers in `util.go`, signature mapping in `hash.go`.
- **Integration role:** Core EC key path used by signing, TLS cert generation, JWK handling.
- **Risks/study notes:** Curve support limited to P-256/384/521; one comment typo (`aß`) suggests low maintenance hygiene.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/ec_key_no_openssl.go`
- **Purpose:** Default EC signing backend when `libtrust_openssl` build tag is absent.
- **Important symbols/config:** `(*ecPrivateKey).sign` uses local hash + `ecdsa.Sign`.
- **Dependencies:** Go stdlib crypto only.
- **Integration role:** Normal build-path signer.
- **Risks/study notes:** Ignores caller `hashID` and enforces curve-bound algorithm choice by design.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/ec_key_openssl.go`
- **Purpose:** Alternate EC signing backend under `libtrust_openssl` build tag.
- **Important symbols/config:** `(*ecPrivateKey).sign` calls `ecdsa.HashSign` with configured hash.
- **Dependencies:** Non-default build tag and OpenSSL-capable crypto implementation.
- **Integration role:** Optional performance/compat signing path.
- **Risks/study notes:** Portability risk: `ecdsa.HashSign` is not in standard Go `crypto/ecdsa`.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/filter.go`
- **Purpose:** Host-pattern filtering for public keys via extended metadata.
- **Important symbols/config:** `FilterByHosts(keys, host, includeEmpty)`, reads extended field `hosts`.
- **Dependencies:** `filepath.Match`, `PublicKey.GetExtendedField`.
- **Integration role:** Used to select trusted host keys in TLS client config setup.
- **Risks/study notes:** Matching logic can append the same key multiple times if multiple patterns match (no dedupe/break).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/hash.go`
- **Purpose:** Signature algorithm registry and RSA algorithm selection helpers.
- **Important symbols/config:** `signatureAlgorithm`, `rs256/384/512`, `es256/384/512`, `rsaSignatureAlgorithmByName`.
- **Dependencies:** `crypto` hashes; blank imports register SHA implementations.
- **Integration role:** Central algorithm mapping for RSA/EC sign/verify code.
- **Risks/study notes:** RSA defaults to `RS256` for unknown hash selection path.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/jsonsign.go`
- **Purpose:** JSON Web Signature (JWS-like) creation, parsing, merging, verification, and “pretty signature” embedding.
- **Important symbols/config:** `JSONSignature`, `Sign`, `SignWithChain`, `Verify`, `VerifyChains`, `ParseJWS`, `ParsePrettySignature`, `PrettySignature`, `Merge`.
- **Dependencies:** `encoding/json`, `x509`, libtrust key interfaces, JOSE base64 helpers.
- **Integration role:** Main payload-signing abstraction for signed JSON artifacts.
- **Risks/study notes:** `Verify` does not validate cert chains; `NewJSONSignatureFromMap` only accepts `map[string]interface{}` or literal `struct{}` type; signatures include timestamp in protected header (non-deterministic output).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/key.go`
- **Purpose:** Public/private key interfaces and high-level conversion/unmarshal APIs (PEM/JWK/JWK-set).
- **Important symbols/config:** `PublicKey`, `PrivateKey`, `FromCryptoPublicKey/PrivateKey`, `Unmarshal*`.
- **Dependencies:** EC/RSA implementations, `x509`, `pem`, `encoding/json`.
- **Integration role:** Primary type boundary between callers and concrete key algorithms.
- **Risks/study notes:** PEM private key parsing supports `RSA PRIVATE KEY` and `EC PRIVATE KEY` only (not PKCS#8 generic blocks).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/key_files.go`
- **Purpose:** Filesystem persistence/loading for keys and keysets in PEM/JWK.
- **Important symbols/config:** `LoadKeyFile`, `LoadPublicKeyFile`, `SaveKey`, `SavePublicKey`, `LoadKeySetFile`, `AddKeySetFile`, `ErrKeyFileDoesNotExist`.
- **Dependencies:** `ioutil`, `os`, JSON/PEM encode/decode, unmarshal helpers in `key.go`.
- **Integration role:** Backing storage used by trust key and known-host workflows.
- **Risks/study notes:** Format chosen purely by filename extension; no atomic writes/locking for concurrent writers.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/key_manager.go`
- **Purpose:** Manages authorized client keys and TLS configs for server-side auth.
- **Important symbols/config:** `ClientKeyManager`, `NewClientKeyManager`, `RegisterTLSConfig`, `NewIdentityAuthTLSConfig`, `NewCertAuthTLSConfig`, `newTLSConfig`.
- **Dependencies:** `crypto/tls`, `x509`, keyset/cert helpers.
- **Integration role:** Runtime glue between stored trusted keys and TLS server configuration.
- **Risks/study notes:** `MinVersion` is TLS 1.0 (obsolete); manager tracks configs but does not implement live reload/watch despite TODO.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/rsa_key.go`
- **Purpose:** RSA public/private key implementation with JWK/PEM serialize, sign/verify, keygen.
- **Important symbols/config:** `rsaPublicKey`, `rsaPrivateKey`, `Verify`, `Sign`, `GenerateRSA2048/3072/4096PrivateKey`, `rsaPrivateKeyFromMap`.
- **Dependencies:** `crypto/rsa`, `x509`, JOSE helpers, hash registry.
- **Integration role:** Core RSA path parallel to EC for signatures and key interchange.
- **Risks/study notes:** Uses PKCS#1 v1.5 signatures (not PSS); multi-prime JWK parse path appears to populate CRT values via copied struct (likely ineffective assignment).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/libtrust/util.go`
- **Purpose:** Shared utilities for trust key lifecycle, TLS client identity auth, JOSE/base64/key-id helpers, PEM header handling, JWK param parsing.
- **Important symbols/config:** `LoadOrCreateTrustKey`, `NewIdentityAuthTLSClientConfig`, `keyIDFromCryptoKey`, `joseBase64UrlEncode/Decode`, `createPemBlock`, parsing helpers.
- **Dependencies:** `crypto/tls`, `x509`, filesystem helpers in `key_files.go`, key conversion APIs.
- **Integration role:** High-impact integration layer tying on-disk keys + known-hosts + TLS handshake behavior.
- **Risks/study notes:** Client handshake sets `InsecureSkipVerify=true` then manually verifies; non-`UnknownAuthorityError` verification failures are not surfaced, which can permit invalid cert acceptance paths. `serializeRSAPublicExponentParam` loop indexes beyond 4-byte buffer (`i < 8`) and can panic.

