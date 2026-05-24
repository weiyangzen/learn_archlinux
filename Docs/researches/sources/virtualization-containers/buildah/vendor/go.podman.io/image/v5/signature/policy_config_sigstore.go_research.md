# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/policy_config_sigstore.go

Source group: `group-027994-880114fb3ab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/docker.go`
- **Purpose:** Public helpers to sign and verify Docker/OCI manifest signatures in the “simple/atomic” signature format.
- **Important symbols/config:** `SignOptions.Passphrase`; `SignDockerManifestWithOptions`; `VerifyImageManifestSignatureUsingKeyIdentityList`; passphrase rejects `\n` for gpgme compatibility.
- **Dependencies/integration:** Uses `manifest.Digest` / `manifest.MatchesDigest`, `reference.ParseNormalizedNamed`, `verifyAndExtractSignature`, and `internal.NewInvalidSignatureError`.
- **Risks:** Signature reference comparison relies on normalized string equality; malformed input becomes verification failure. Newline passphrase prohibition may surprise callers.
- **Study notes:** This is a thin orchestration layer over `simple.go` verification rules and pluggable signing mechanisms.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/fulcio_cert.go`
- **Purpose:** Validate Fulcio-issued cert chains and bind cert identity (OIDC issuer + email) for sigstore verification.
- **Important symbols/config:** `fulcioTrustRoot`; `fulcioIssuerInCertificate` (handles v1/v2 issuer extensions + duplicate/inconsistency checks); `verifyFulcioCertificateAtTime`; `verifyRekorFulcio`.
- **Dependencies/integration:** `x509`, `asn1`, `cryptoutils.UnmarshalCertificatesFromPEM`, Fulcio OIDs from `github.com/sigstore/fulcio/pkg/certificate`, Rekor SET verification via `internal.VerifyRekorSET`.
- **Risks:** Explicitly does not validate SCT; only email subject matching is implemented (URI/OtherName workflow identities are TODO); manual extension handling is complex.
- **Study notes:** Cert validity is anchored to Rekor SET time (`relevantTime`) rather than wall-clock time at verification call.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/mechanism.go`
- **Purpose:** Defines `SigningMechanism` abstraction and common OpenPGP untrusted-content parsing helper.
- **Important symbols/config:** `SigningMechanism`, `signingMechanismWithPassphrase`, `signingMechanismWithVerificationIdentityLookup`, `SigningNotSupportedError`, `NewGPGSigningMechanism`, `NewEphemeralGPGSigningMechanism`.
- **Dependencies/integration:** Uses deprecated `golang.org/x/crypto/openpgp` only for parsing untrusted signature payload (`gpgUntrustedSignatureContents`), not for trust decisions.
- **Risks:** Key ID returned by `UntrustedSignatureContents` is intentionally not a trust identity; deprecated OpenPGP parser remains technical debt.
- **Study notes:** This file is the compatibility contract that build-tag-specific backends implement.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/mechanism_gpgme.go`
- **Purpose:** GPGME-backed OpenPGP signing/verification implementation.
- **Important symbols/config:** `gpgmeSigningMechanism`; `newGPGMEContext`; `SignWithPassphrase` uses callback + `PinEntryLoopback`; `Verify` validates one signature and checks status/validity flags.
- **Dependencies/integration:** `github.com/proglottis/gpgme`; uses `internal.NewInvalidSignatureError`; `UntrustedSignatureContents` delegates to shared parser.
- **Risks:** `Close()` only removes ephemeral dir and does not explicitly free gpgme context; passphrase callback behavior depends on gpgme/pinentry environment.
- **Study notes:** `keyIdentityForVerificationKeyIdentity` resolves subkey fingerprint to primary key fingerprint for policy matching.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/mechanism_gpgme_only.go`
- **Purpose:** Non-sequoia build variant for ephemeral keyring verification/signing using gpgme.
- **Important symbols/config:** `newEphemeralGPGSigningMechanism` creates temp GNUPG home; `importKeysFromBytes` imports keys and returns fingerprints.
- **Dependencies/integration:** `os.MkdirTemp`, `os.RemoveAll`, gpgme import APIs.
- **Risks:** Temp directory lifecycle relies on correct `Close()` usage by caller.
- **Study notes:** This path is used when build tags select gpgme and not sequoia/openpgp fallback.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/mechanism_openpgp.go`
- **Purpose:** Build-tag fallback (`containers_image_openpgp`) using Go’s deprecated OpenPGP implementation, mainly verify-only.
- **Important symbols/config:** `openpgpSigningMechanism`; reads `pubring.gpg` from `GNUPGHOME` or `~/.gnupg`; `SupportsSigning`/`Sign*` return `SigningNotSupportedError`.
- **Dependencies/integration:** `golang.org/x/crypto/openpgp`; `homedir` helper; returns fingerprints uppercased for gpgme compatibility.
- **Risks:** Deprecated crypto stack; signature expiry uses `time.Now()` (runtime-dependent); only legacy keyring format handling here.
- **Study notes:** Exists as compatibility path; primary recommendation in comments is gpgme (or newer sequoia APIs elsewhere).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/mechanism_sequoia.go`
- **Purpose:** Sequoia-backed ephemeral mechanism (verification-focused) behind `containers_image_sequoia`.
- **Important symbols/config:** `sequoiaEphemeralSigningMechanism`; `newEphemeralGPGSigningMechanism` imports key blobs; `SupportsSigning` and `Sign*` intentionally reject.
- **Dependencies/integration:** `go.podman.io/image/v5/signature/internal/sequoia`.
- **Risks:** Signing via this legacy mechanism is unsupported; callers must use newer sequoia signer APIs elsewhere.
- **Study notes:** Keeps legacy interface compatibility while steering signing to different code paths.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/pki_cert.go`
- **Purpose:** Verify non-Fulcio PKI certificates and extract public key for sigstore payload verification.
- **Important symbols/config:** `pkiTrustRoot`; `verifyPKI`; optional trusted intermediates plus optional untrusted intermediate chain from signature.
- **Dependencies/integration:** `x509.Verify`, `cryptoutils.UnmarshalCertificatesFromPEM`, `parseLeafCertFromPEM`, `internal.NewInvalidSignatureError`.
- **Risks:** Subject checks are limited to exact email containment and `VerifyHostname`; policy misconfiguration can over/under-constrain trust.
- **Study notes:** Reuses certificate parsing helper from Fulcio path, keeping behavior aligned.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/policy_config.go`
- **Purpose:** Strict JSON parsing and programmatic constructors for policy model (`Policy`, requirements, identity matchers).
- **Important symbols/config:** `DefaultPolicy`, `NewPolicyFromFile/Bytes`, `InvalidPolicyFormatError`, custom `UnmarshalJSON` methods, constructor families (`NewPR*`, `NewPRM*`).
- **Dependencies/integration:** `internal.ParanoidUnmarshal...` for unknown/duplicate field rejection; transport scope validation via `transports.Get(...).ValidatePolicyConfigurationScope`.
- **Risks:** Complex parser surface; many invariants enforced at unmarshal time. Some error strings show capitalization/consistency issues but are functional.
- **Study notes:** Central place defining policy compatibility guarantees and defaulting (`signedIdentity` default often `matchRepoDigestOrExact`).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/policy_config_sigstore.go`
- **Purpose:** Option-pattern constructors and strict JSON decoding for `sigstoreSigned`, Fulcio, and PKI policy requirement variants.
- **Important symbols/config:** `PRSigstoreSignedOption` and `PRSigstoreSignedFulcioOption`/`PKIOption`; `newPRSigstoreSigned` enforces exactly-one key source and Rekor/Fulcio/PKI constraints.
- **Dependencies/integration:** Uses shared `InvalidPolicyFormatError` and strict unmarshal helpers; plugs into generic policy requirement decoding in `policy_config.go`.
- **Risks:** Many mutually-exclusive fields increase configuration-error risk; inconsistent field-name spellings in error text (`rekorPublickey...`) can hinder debugging.
- **Study notes:** This file is policy-shape enforcement; cryptographic behavior is implemented in `policy_eval_sigstore.go`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/policy_eval.go`
- **Purpose:** Top-level policy evaluation engine and `PolicyContext` lifecycle/state management.
- **Important symbols/config:** `PolicyRequirement` interface; `PolicyContext` states (`pcReady`, `pcInUse`, etc.); `RequireSignatureVerification`; scope resolution in `requirementsForImageRef`.
- **Dependencies/integration:** Works with `types.UnparsedImage` via `unparsedimage.FromPublic`; transport identity/namespaces; uses per-requirement evaluators.
- **Risks:** Stateful context is not concurrency-safe by design (state machine rejects misuse); signatures accepted for author do not imply runtime allow.
- **Study notes:** Runtime allow path is AND over requirements; optional global `requireSigned` enforces at least one signature-verifying requirement.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/policy_eval_baselayer.go`
- **Purpose:** Stub evaluator for `signedBaseLayer`.
- **Important symbols/config:** `isSignatureAuthorAccepted` returns `sarUnknown`; `isRunningImageAllowed` always rejects with “not implemented yet”.
- **Dependencies/integration:** Conforms to `PolicyRequirement` interface; logs via `logrus`.
- **Risks:** Any policy using `signedBaseLayer` currently hard-fails runtime allow.
- **Study notes:** Parser allows creating this requirement, but evaluator intentionally blocks usage.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/policy_eval_signedby.go`
- **Purpose:** Evaluate `signedBy` requirement (currently only `GPGKeys` key type implemented).
- **Important symbols/config:** Loads key material via `loadBytesFromConfigSources`; `newEphemeralGPGSigningMechanism`; `verifyAndExtractSignature` with identity and manifest-digest callbacks.
- **Dependencies/integration:** Uses `image.Manifest(ctx)` + `manifest.MatchesDigest`; aggregates failures with `multierr.Format`.
- **Risks:** Unsupported `keyType` values reject at runtime (not parse-time); ephemeral mechanism setup per check is potentially expensive.
- **Study notes:** Acceptance rule is “at least one image signature accepted by this requirement”.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/policy_eval_sigstore.go`
- **Purpose:** Evaluate `sigstoreSigned` policy using key-based, Fulcio+Rekor, or PKI certificate trust paths.
- **Important symbols/config:** `configBytesSources` + `loadBytesFromConfigSources`; trust-root builders (`prepareTrustRoot`); `isSignatureAccepted`; MIME filter for sigstore signature attachments.
- **Dependencies/integration:** `cryptoutils`, `internal.VerifyRekorSET`, `verifyRekorFulcio`, `verifyPKI`, `internal.VerifySigstorePayload`, image manifest digest check.
- **Risks:** `isSignatureAuthorAccepted` for sigstore explicitly unimplemented; trust roots are rebuilt per call; logic depends on annotations presence and correct MIME typing.
- **Study notes:** Supports optional Rekor inclusion for plain public-key mode; mandatory Rekor when Fulcio is used.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/policy_eval_simple.go`
- **Purpose:** Evaluators for simple requirement types: allow-all and reject-all.
- **Important symbols/config:** `prInsecureAcceptAnything` allows running but returns `sarUnknown` for author acceptance; `prReject` denies both signature and runtime.
- **Dependencies/integration:** Uses `transports.ImageName` for user-facing error text.
- **Risks:** `insecureAcceptAnything` can be misunderstood as signature verification; code clearly separates those semantics.
- **Study notes:** These serve as baseline/non-cryptographic policy primitives.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/policy_reference_match.go`
- **Purpose:** Implements identity matching strategies used by `signedBy`/`sigstoreSigned`.
- **Important symbols/config:** Matchers: `matchExact`, `matchRepoDigestOrExact`, `matchRepository`, `exactReference`, `exactRepository`, `remapIdentity`; helpers for parse/remap logic.
- **Dependencies/integration:** Heavy use of `docker/reference` parsing and normalization; errors generally collapse to `false` matches.
- **Risks:** Parsing failures silently become non-match; remap prefix logic has edge-case comments around short names/domain handling.
- **Study notes:** `matchRepoDigestOrExact` is nuanced: digest-intended references allow repo-name match while digest equivalence is enforced elsewhere via manifest checks.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/policy_types.go`
- **Purpose:** Canonical in-memory policy type model and JSON field/type identifiers.
- **Important symbols/config:** `Policy`, `PolicyTransportScopes`, `PolicyRequirements`; requirement structs (`prSignedBy`, `prSigstoreSigned`, etc.); matcher structs and enums.
- **Dependencies/integration:** Backing schema for `policy_config*.go` parsing and `policy_eval*.go` enforcement.
- **Risks:** Public API marked unstable; comments note doc-sync requirement with `containers-policy.json` manpage.
- **Study notes:** Type-level comments encode important invariants but actual enforcement occurs in constructor/unmarshal paths.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/simple.go`
- **Purpose:** Implements atomic/simple signature payload format, parsing, signing, and verification glue.
- **Important symbols/config:** `Signature`, `untrustedSignature`, `newUntrustedSignature`, `verifyAndExtractSignature`, `GetUntrustedSignatureInformationWithoutVerifying`.
- **Dependencies/integration:** Uses strict JSON parsing helpers, digest parsing, `SigningMechanism` interface, and policy-provided validation callbacks.
- **Risks:** “Untrusted” info API is easy to misuse if treated as verified; key identity reconciliation depends on optional mechanism extension.
- **Study notes:** Central trust boundary: cryptographic verification via mechanism first, then strict payload parse and policy callbacks for digest/reference checks.

