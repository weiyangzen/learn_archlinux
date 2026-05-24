# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/policy_config_sigstore.go

Source group: `group-037528-bd80d1cf46e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/docker.go`
- **Purpose:** High-level Docker-manifest signing and verification helpers around the lower-level signature format.
- **Important symbols/config:** `SignOptions{Passphrase}`, `SignDockerManifestWithOptions`, `VerifyDockerManifestSignature`, `VerifyImageManifestSignatureUsingKeyIdentityList`.
- **Dependencies:** `manifest.Digest`/`manifest.MatchesDigest`, `reference.ParseNormalizedNamed`, `verifyAndExtractSignature`, `internal.NewInvalidSignatureError`.
- **Integration role:** Bridges caller-facing Docker reference strings + manifest bytes to generic signing mechanisms and shared signature validation rules.
- **Risks:** Passphrase rejects newline only (other passphrase constraints are mechanism-specific); strict reference string equality after normalization can reject semantically equivalent-but-differently-presented inputs.
- **Study notes:** Verification enforces both identity (`docker-reference`) and payload binding (`docker-manifest-digest`) via callbacks.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/fulcio_cert.go`
- **Purpose:** Validate Fulcio-issued certs and combine Rekor SET verification with cert-chain/identity checks.
- **Important symbols/config:** `fulcioTrustRoot`, `fulcioIssuerInCertificate`, `verifyFulcioCertificateAtTime`, `verifyRekorFulcio`, `parseLeafCertFromPEM`.
- **Dependencies:** `x509`, `asn1`, Sigstore `certificate` OIDs, `cryptoutils`, `internal.VerifyRekorSET`.
- **Integration role:** Supplies public key extraction for sigstore policy paths that trust Fulcio+Rekor.
- **Risks:** SCT verification is intentionally not implemented; subject matching is email-only (explicit FIXME for URI/OtherName/workflow attributes); manual duplicate-extension handling reflects Go-version compatibility concerns.
- **Study notes:** Handles v1/v2 issuer OIDs and rejects inconsistent duplicates; verifies cert chain at Rekor timestamp (`relevantTime`).

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/mechanism.go`
- **Purpose:** Defines abstract signing/verification interface and common constructors for GPG mechanisms.
- **Important symbols/config:** `SigningMechanism`, `signingMechanismWithPassphrase`, `signingMechanismWithVerificationIdentityLookup`, `SigningNotSupportedError`, `NewGPGSigningMechanism`, `NewEphemeralGPGSigningMechanism`.
- **Dependencies:** `golang.org/x/crypto/openpgp` only for untrusted parsing path (`gpgUntrustedSignatureContents`).
- **Integration role:** Contract layer used by atomic-signature code and policy evaluators, decoupling backend implementation (`gpgme`/`openpgp`/`sequoia`).
- **Risks:** OpenPGP package is deprecated/frozen; key ID returned by untrusted parsing is explicitly not a full identity.
- **Study notes:** Verification identity may require backend-specific mapping (e.g., subkey -> primary key).

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/mechanism_gpgme.go`
- **Purpose:** Main GPG backend implementation using `gpgme`, including signing with optional passphrase callback.
- **Important symbols/config:** `gpgmeSigningMechanism`, `newGPGMEContext`, `SignWithPassphrase`, `Verify`, `keyIdentityForVerificationKeyIdentity`.
- **Dependencies:** `github.com/proglottis/gpgme`, filesystem cleanup via `os.RemoveAll`, internal invalid-signature errors.
- **Integration role:** Default full-featured mechanism when build tags permit; used by policy verification and signing APIs.
- **Risks:** `Close()` does not close gpgme context explicitly (only temp-dir cleanup); passphrase callback writes newline-terminated passphrase; signature validation relies on selected `gpgme` status fields.
- **Study notes:** `Verify` expects exactly one signature packet; returns signer fingerprint for identity matching.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/mechanism_gpgme_only.go`
- **Purpose:** Build-tag-specific ephemeral GPG mechanism with gpgme-only backend.
- **Important symbols/config:** `newEphemeralGPGSigningMechanism`, `importKeysFromBytes`.
- **Dependencies:** temp dirs (`os.MkdirTemp`), `gpgme.Context.Import`.
- **Integration role:** Creates isolated keyring limited to provided public keys for verification workflows.
- **Risks:** Temporary key material lifecycle depends on `Close()` being called; failed import results depend on gpgme import reporting.
- **Study notes:** Returns imported fingerprints (`res.Imports[i].Fingerprint`) where `Result == nil`.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/mechanism_openpgp.go`
- **Purpose:** `containers_image_openpgp` fallback backend (verify-only in practice).
- **Important symbols/config:** `openpgpSigningMechanism`, `SupportsSigning` returning `SigningNotSupportedError`, `Verify` with signature lifetime checks.
- **Dependencies:** deprecated `x/crypto/openpgp`, `GNUPGHOME`/`~/.gnupg/pubring.gpg`.
- **Integration role:** Alternate backend when compiled with openpgp tag instead of gpgme.
- **Risks:** Deprecated crypto library; runtime `time.Now()` expiry logic can produce clock-sensitive outcomes; keyring loading depends on legacy `pubring.gpg`.
- **Study notes:** Imports armored or binary keyrings; normalizes fingerprints to uppercase for compatibility with gpgme-style identity formatting.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/mechanism_sequoia.go`
- **Purpose:** `containers_image_sequoia` backend for ephemeral verification through internal Sequoia bindings.
- **Important symbols/config:** `sequoiaEphemeralSigningMechanism`, `newEphemeralGPGSigningMechanism`, `SupportsSigning`/`Sign*` hard-fail.
- **Dependencies:** `signature/internal/sequoia`.
- **Integration role:** Verification backend for ephemeral key imports under sequoia build.
- **Risks:** Signing intentionally unsupported in this API path; initialization failure from dynamic/static sequoia setup blocks use.
- **Study notes:** Delegates verify/close to `inner *sequoia.SigningMechanism`; untrusted-content extraction still uses generic OpenPGP parser helper.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/pki_cert.go`
- **Purpose:** Validate non-Fulcio PKI certificate chains and enforce subject constraints.
- **Important symbols/config:** `pkiTrustRoot`, `verifyPKI`, `validate`.
- **Dependencies:** `x509`, `cryptoutils.UnmarshalCertificatesFromPEM`, shared `parseLeafCertFromPEM`.
- **Integration role:** Trust-root path used by sigstore policy when `pki` source is configured.
- **Risks:** Subject checks limited to email/hostname; misspelled error text (`veryfing`) indicates low polish but not behavior impact.
- **Study notes:** Combines configured trusted intermediates with optional untrusted chain intermediates before leaf verify.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/policy_config.go`
- **Purpose:** Strict JSON parsing and constructors for core policy model (`Policy`, requirements, reference matchers).
- **Important symbols/config:** `DefaultPolicy`, `NewPolicyFromFile/Bytes`, `InvalidPolicyFormatError`, many `NewPR*`/`NewPRM*` constructors, strict `UnmarshalJSON` methods.
- **Dependencies:** `internal.ParanoidUnmarshalJSONObject*`, transport lookup (`transports.Get`), docker reference parser, storage `configfile` reader.
- **Integration role:** Entry point for loading runtime signature policy from config/environment and building validated policy objects.
- **Risks:** Parser is strict but not user-friendly in error locality; some validation gaps called out via FIXME (e.g., short-name handling nuances).
- **Study notes:** Enforces non-empty requirement arrays and exact field semantics; defaults `signedIdentity` for `signedBy` to `matchRepoDigestOrExact`.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/policy_config_sigstore.go`
- **Purpose:** Option-style constructors and strict JSON parsing for `sigstoreSigned`, Fulcio, and PKI policy variants.
- **Important symbols/config:** `PRSigstoreSignedOption` and `With*` helpers, `newPRSigstoreSigned`, `newPRSigstoreSignedFulcio`, `newPRSigstoreSignedPKI`.
- **Dependencies:** core policy types plus `internal.ParanoidUnmarshalJSONObject`.
- **Integration role:** Encodes mutual-exclusion and required-field rules for sigstore policy configuration.
- **Risks:** Field-name inconsistencies in error text (`rekorPublickey*` casing) may confuse users; strict “exactly one key source”/“at most one Rekor source” can be brittle for misconfigured policies.
- **Study notes:** `signedIdentity` is mandatory in constructor path; JSON unmarshal path defaults it to `matchRepoDigestOrExact` when omitted.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/policy_eval.go`
- **Purpose:** Top-level policy evaluation engine and `PolicyContext` lifecycle/state machine.
- **Important symbols/config:** `PolicyContext`, `GetSignaturesWithAcceptedAuthor`, `IsRunningImageAllowed`, `RequireSignatureVerification`, `requirementsForImageRef`.
- **Dependencies:** `unparsedimage.FromPublic`, `types.UnparsedImage`, logging via `logrus`.
- **Integration role:** Orchestrates requirement selection by transport/scope and executes requirement-level checks.
- **Risks:** Strict context state transitions (`Ready`/`InUse` etc.) can fail on misuse; comments warn this does not validate image layers; some setup/destroy caching TODOs remain.
- **Study notes:** Scope resolution order is exact identity -> parent namespaces -> transport default (`""`) -> global default.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/policy_eval_baselayer.go`
- **Purpose:** Stub evaluator for `signedBaseLayer` requirement.
- **Important symbols/config:** `prSignedBaseLayer.isRunningImageAllowed` returns hard failure.
- **Dependencies:** `logrus`, `PolicyRequirementError`.
- **Integration role:** Placeholder requirement type currently unusable for allowing images.
- **Risks:** Any policy using `signedBaseLayer` will deny images (`not implemented yet`).
- **Study notes:** `isSignatureAuthorAccepted` returns `sarUnknown`; `verifiesSignatures` is false.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/policy_eval_signedby.go`
- **Purpose:** Evaluator for legacy `signedBy` requirement (currently GPG key type path).
- **Important symbols/config:** `prSignedBy.isSignatureAuthorAccepted`, `isRunningImageAllowed`, `verifiesSignatures`.
- **Dependencies:** `newEphemeralGPGSigningMechanism`, `verifyAndExtractSignature`, `manifest.MatchesDigest`, `multierr`.
- **Integration role:** Verifies at least one signature against configured trusted GPG keys and identity/digest constraints.
- **Risks:** Other `keyType` values explicitly unimplemented; key data is loaded per check (no caching), increasing overhead.
- **Study notes:** For run-allow path, one accepted signature is sufficient; otherwise aggregates per-signature rejection reasons.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/policy_eval_sigstore.go`
- **Purpose:** Evaluator for `sigstoreSigned` requirement, including public-key, Fulcio+Rekor, or PKI trust roots.
- **Important symbols/config:** `configBytesSources`, `loadBytesFromConfigSources`, `prepareTrustRoot` methods, `isSignatureAccepted`, `isRunningImageAllowed`.
- **Dependencies:** Sigstore cryptoutils, internal sigstore verification (`VerifySigstorePayload`, `VerifyRekorSET`), manifest digest check.
- **Integration role:** Main runtime verifier for sigstore attachment signatures in policy evaluation.
- **Risks:** `isSignatureAuthorAccepted` intentionally unimplemented for this requirement (API asymmetry); trust roots rebuilt per signature (FIXME for caching); only sigstore MIME signature attachments are considered.
- **Study notes:** Enforces one key-source mode; Rekor is optional for plain public-key mode, required for Fulcio mode, disallowed for PKI mode.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/policy_eval_simple.go`
- **Purpose:** Evaluators for trivial requirements: allow-all and reject-all.
- **Important symbols/config:** `prInsecureAcceptAnything` and `prReject` methods.
- **Dependencies:** `transports.ImageName` for readable rejection messages.
- **Integration role:** Base policy behaviors and composition anchors in requirement lists.
- **Risks:** `insecureAcceptAnything` does not cryptographically verify signatures; safe only when explicitly intended.
- **Study notes:** `prReject` rejects both signatures and runtime allowance consistently; both report `verifiesSignatures=false`.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/policy_reference_match.go`
- **Purpose:** Implement identity matching strategies used by `signedBy`/`sigstoreSigned` requirements.
- **Important symbols/config:** `parseImageAndDockerReference`, `matchRepoDigestOrExactReferenceValues`, `prmRemapIdentity.remapReferencePrefix`.
- **Dependencies:** docker `reference` parsing/normalization; `private.UnparsedImage`.
- **Integration role:** Determines whether signature-claimed identity is acceptable for the current image/policy matcher.
- **Risks:** Errors collapse to `false` (silent mismatch) in matcher methods; remap prefix validity partly deferred and has known short-name caveats.
- **Study notes:** `matchRepoDigestOrExact` allows repo-name match for digest-addressed images while digest integrity is checked separately via manifest-digest validation.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/policy_types.go`
- **Purpose:** Canonical in-memory policy type definitions and requirement/matcher private implementations.
- **Important symbols/config:** `Policy`, `PolicyRequirements`, requirement structs (`prSignedBy`, `prSigstoreSigned`, etc.), matcher structs (`prm*`), enum-like identifiers.
- **Dependencies:** Primarily internal type wiring and JSON tags; interfaces for Fulcio/PKI trust-root preparation.
- **Integration role:** Schema backbone used by config parsing and evaluation logic.
- **Risks:** API marked unstable; comments indicate doc-sync requirement and future TODO areas (TOFU, matcher flexibility).
- **Study notes:** `prSigstoreSigned` models mutually exclusive trust modes and optional Rekor constraints depending on mode.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/simple.go`
- **Purpose:** Atomic container signature payload model, strict JSON parse/format, signing, verification extraction, and untrusted info extraction.
- **Important symbols/config:** `Signature`, `untrustedSignature`, `newUntrustedSignature`, `verifyAndExtractSignature`, `GetUntrustedSignatureInformationWithoutVerifying`.
- **Dependencies:** `digest`, `internal` strict JSON helpers/errors, `version.Version`, signing mechanism interfaces.
- **Integration role:** Core format layer consumed by Docker sign/verify helpers and `signedBy` policy verification.
- **Risks:** “Untrusted info” API can be misused for security decisions (explicit warning); current format handling assumes OpenPGP path in untrusted extraction.
- **Study notes:** Verification pipeline is: cryptographic verify -> key identity allowlist (with optional primary-key lookup) -> strict payload parse -> digest/ref policy callbacks.

