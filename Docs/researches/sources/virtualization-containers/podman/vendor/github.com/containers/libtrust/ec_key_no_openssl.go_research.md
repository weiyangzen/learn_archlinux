# Research: sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/ec_key_no_openssl.go

Source group: `group-035153-344a1bd52a50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/CODE-OF-CONDUCT.md`
- **Purpose:** Declares project community behavior policy by reference.
- **Important symbols/config:** External link to Containers Community CoC.
- **Dependencies:** `containers/common` repository policy document.
- **Integration role:** Vendor compliance/legal metadata; no runtime effect.
- **Risks:** Link rot or policy drift if upstream path changes.
- **Study notes:** Treat as inherited governance, not libtrust-specific rules.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/CONTRIBUTING.md`
- **Purpose:** Points contributors to Docker contribution workflow.
- **Important symbols/config:** References Docker project and `docker/docker` contribution guide.
- **Dependencies:** External process docs, not local tooling.
- **Integration role:** Historical contributor onboarding for upstream libtrust.
- **Risks:** Link targets may be outdated (Docker repo paths/process evolve).
- **Study notes:** Signals this vendored code originated in Docker ecosystem.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/LICENSE`
- **Purpose:** Apache-2.0 licensing terms for code redistribution/use.
- **Important symbols/config:** Standard Apache sections 1–9; copyright 2014 Docker.
- **Dependencies:** None at runtime; legal dependency for distribution.
- **Integration role:** Governs vendoring in Podman and derivative modifications.
- **Risks:** Must preserve notices/attribution conditions in downstream packaging.
- **Study notes:** No custom clauses beyond canonical Apache-2.0 text.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/MAINTAINERS`
- **Purpose:** Historical maintainer list.
- **Important symbols/config:** Named contacts + GitHub handles.
- **Dependencies:** None.
- **Integration role:** Provenance/ownership metadata only.
- **Risks:** Likely stale given project deprecation.
- **Study notes:** Use as historical context, not active escalation path.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/README.md`
- **Purpose:** High-level overview of libtrust authn/authz model.
- **Important symbols/config:** Deprecation warning; methods: x509, signature verification, key challenge; trust graph concept.
- **Dependencies:** Mentions planned migration into `docker/distribution`.
- **Integration role:** Architectural intent for the rest of package.
- **Risks:** Stated unmaintained status; markdown link syntax appears malformed for distribution reference.
- **Study notes:** Frames this library as legacy cryptographic identity layer.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/SECURITY.md`
- **Purpose:** Delegates vulnerability policy to Containers project policy.
- **Important symbols/config:** Link to `containers/common` security policy.
- **Dependencies:** External security disclosure process.
- **Integration role:** Vendor security reporting metadata.
- **Risks:** Policy availability depends on upstream URL stability.
- **Study notes:** No libtrust-specific vuln handling instructions.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/certificates.go`
- **Purpose:** Certificate template creation, self-signed cert generation, CA pool/bundle loading.
- **Important symbols/config:** `certTemplateInfo`, `GenerateSelfSignedServerCert`, `GenerateSelfSignedClientCert`, `GenerateCACert`, `GenerateCACertPool`, `LoadCertificateBundle/Pool`.
- **Dependencies:** `crypto/x509`, PEM parsing, libtrust `PublicKey`/`PrivateKey`.
- **Integration role:** Supports mTLS identity flows used by key manager/TLS helpers.
- **Risks:** Serial number fixed to `0` (non-unique certs); CA generation model is nonstandard (issuer template may not be CA); strict PEM block type check rejects mixed bundles.
- **Study notes:** Cert validity window is long (10 years) and backdated by 1 week.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/doc.go`
- **Purpose:** Package-level documentation for authn/authz abstractions.
- **Important symbols/config:** Describes identity via public key + trust graph.
- **Dependencies:** None directly.
- **Integration role:** Canonical package comment for Go docs.
- **Risks:** Conceptual docs may diverge from current usage in vendored consumers.
- **Study notes:** Confirms three verification modes: x509, key challenge, signature.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/ec_key.go`
- **Purpose:** EC public/private key implementation for JWK/PEM, signing, verification, parsing, generation.
- **Important symbols/config:** `ecPublicKey`, `ecPrivateKey`, curve mapping (`P-256/384/521`), `Sign`, `Verify`, `MarshalJSON`, `PEMBlock`, `GenerateECP*PrivateKey`.
- **Dependencies:** `crypto/ecdsa`, `elliptic`, `x509`, shared JOSE helpers and `signatureAlgorithm`.
- **Integration role:** One of two core crypto backends (with RSA) implementing `PublicKey`/`PrivateKey`.
- **Risks:** Rejects unsupported curves; signature format is raw `r||s` (interop-sensitive); typo/non-ASCII artifact in comment (`GenerateECP521PrivateKey` line) suggests historical editing noise.
- **Study notes:** JWK parsing validates optional `kid` against computed key ID.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/ec_key_no_openssl.go`
- **Purpose:** Default EC signing path without OpenSSL build tag.
- **Important symbols/config:** `// +build !libtrust_openssl`, `ecPrivateKey.sign`.
- **Dependencies:** Go stdlib `ecdsa.Sign`, hash from `signatureAlgorithm`.
- **Integration role:** Fallback implementation selected by build constraints.
- **Risks:** Ignores requested `hashID` argument (uses curve-bound algorithm); behavior depends on caller expectations.
- **Study notes:** Stream-hashes reader content before signing.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/ec_key_openssl.go`
- **Purpose:** OpenSSL-enabled EC signing variant.
- **Important symbols/config:** `// +build libtrust_openssl`, calls `ecdsa.HashSign(...)`.
- **Dependencies:** Nonstandard/OpenSSL-enabled `crypto/ecdsa` API surface.
- **Integration role:** Alternate performance/compat signing path behind build tag.
- **Risks:** Build portability risk if toolchain lacks expected OpenSSL extensions.
- **Study notes:** Reads full payload into memory before signing (vs streaming hash flow).

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/filter.go`
- **Purpose:** Host-pattern filtering of public keys using extended metadata.
- **Important symbols/config:** `FilterByHosts(keys, host, includeEmpty)`, reads extended field `"hosts"`, uses `filepath.Match`.
- **Dependencies:** `PublicKey.GetExtendedField`, glob matching semantics.
- **Integration role:** Used by client TLS config to select trusted host keys.
- **Risks:** Potential duplicate key insertion if multiple patterns match same host (no break after match); glob semantics may be broader than expected.
- **Study notes:** Accepts both `[]string` and `[]interface{}` host field encodings.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/hash.go`
- **Purpose:** Signature algorithm registry/mapping between JOSE alg IDs and Go hash IDs.
- **Important symbols/config:** `signatureAlgorithm`, constants `RS256/384/512`, `ES256/384/512`, selector helpers.
- **Dependencies:** `crypto` hash registry (blank imports for sha256/sha512).
- **Integration role:** Shared by RSA/EC sign/verify code paths.
- **Risks:** Limited to PKCS#1 v1.5 RSA + ECDSA families only; no modern schemes (e.g., EdDSA, PSS).
- **Study notes:** RSA default fallback is `RS256` when hash ID is unrecognized.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/jsonsign.go`
- **Purpose:** JSON Web Signature handling: create, append, parse, verify, merge, and pretty-embed signatures.
- **Important symbols/config:** `JSONSignature`, `Sign`, `SignWithChain`, `Verify`, `VerifyChains`, `JWS`, `ParseJWS`, `ParsePrettySignature`, `PrettySignature`, `Merge`.
- **Dependencies:** JOSE base64 helpers, key interfaces, x509 verification, deterministic sorting by key ID/signature.
- **Integration role:** Core payload signing/verification abstraction for higher-level trust operations.
- **Risks:** `Verify()` does not validate cert chains (only signature cryptography); `NewJSONSignatureFromMap` type switch effectively rejects most struct types; formatting metadata (`formatLength`, `formatTail`) is integrity-critical for pretty signatures.
- **Study notes:** Protected header includes timestamp + formatting reconstruction data, not just alg/key metadata.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/key.go`
- **Purpose:** Defines key interfaces and generic import/unmarshal adapters for PEM/JWK.
- **Important symbols/config:** `PublicKey`, `PrivateKey`, `FromCryptoPublicKey/PrivateKey`, `Unmarshal*PEM`, `Unmarshal*JWK`, JWK set loader.
- **Dependencies:** EC/RSA concrete implementations, x509/pem/json.
- **Integration role:** Entry point abstraction layer used across all key/cert/signing modules.
- **Risks:** Strict PEM type handling can reject otherwise parseable inputs; unsupported key types error out hard.
- **Study notes:** Interface includes extended metadata fields used for host scoping.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/key_files.go`
- **Purpose:** File-based key/keyset load/save/add utilities for PEM and JWK.
- **Important symbols/config:** `LoadKeyFile`, `LoadPublicKeyFile`, `SaveKey`, `SavePublicKey`, `LoadKeySetFile`, `AddKeySetFile`, `ErrKeyFileDoesNotExist`.
- **Dependencies:** Filesystem I/O, JSON, PEM encoders, unmarshal functions.
- **Integration role:** Persistence layer for trust key material and known-host sets.
- **Risks:** Format chosen by filename suffix only; appending PEM entries can create duplicates; uses deprecated `ioutil` APIs (maintenance signal).
- **Study notes:** Private keys saved with `0600`, public/keysets with `0644`.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/key_manager.go`
- **Purpose:** Manages authorized client keys and TLS config assembly for identity/cert auth servers.
- **Important symbols/config:** `ClientKeyManager`, `NewClientKeyManager`, `loadKeys`, `RegisterTLSConfig`, `NewIdentityAuthTLSConfig`, `NewCertAuthTLSConfig`, `newTLSConfig`, `parseAddr`.
- **Dependencies:** key file loaders, cert generation, TLS/x509, filesystem directory scans.
- **Integration role:** Server-side integration glue for mTLS trust with libtrust keys.
- **Risks:** No active filesystem watch despite TODO (stale key state); `MinVersion` set to TLS 1.0 (legacy/insecure baseline); config updates are one-time snapshots.
- **Study notes:** Identity-auth mode creates ephemeral self-signed server cert from trust key and injects trusted clients as generated CA pool.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/rsa_key.go`
- **Purpose:** RSA public/private key implementation for JWK/PEM, sign/verify, generation.
- **Important symbols/config:** `rsaPublicKey`, `rsaPrivateKey`, `Verify` (`rsa.VerifyPKCS1v15`), `Sign` (`rsa.SignPKCS1v15`), JWK parse/emit with CRT fields, `GenerateRSA2048/3072/4096PrivateKey`.
- **Dependencies:** `crypto/rsa`, `x509`, shared algorithm/util helpers.
- **Integration role:** Second core crypto backend implementing shared interfaces.
- **Risks:** Uses PKCS#1 v1.5 signatures only (no PSS); JWK private parsing is strict and may reject minimalist but valid private JWKs.
- **Study notes:** Supports multi-prime RSA via optional `oth` parsing/serialization.

### `sources/virtualization-containers/podman/vendor/github.com/containers/libtrust/util.go`
- **Purpose:** Misc utilities: trust key bootstrap, identity-auth TLS client config, JOSE/base64 helpers, key-ID derivation, JWK param parsing, PEM header mapping.
- **Important symbols/config:** `LoadOrCreateTrustKey`, `NewIdentityAuthTLSClientConfig`, `joseBase64UrlEncode/Decode`, `keyIDFromCryptoKey`, `createPemBlock`, `addPEMHeadersToKey`.
- **Dependencies:** key file helpers, TLS dial/verify, x509, encoding libs.
- **Integration role:** Connects persistence + crypto + network handshake into client trust-on-first-use flow.
- **Risks:** Temporary `InsecureSkipVerify=true` handshake with manual verification is delicate; unknown-host failure path returns before closing test TLS conn; several parsing helpers have brittle edge handling (e.g., exponent serialization loop bounds); unsupported PEM header value types are silently ignored.
- **Study notes:** Trust model pins host public keys in `known-hosts.json` via extended `"hosts"` metadata.

