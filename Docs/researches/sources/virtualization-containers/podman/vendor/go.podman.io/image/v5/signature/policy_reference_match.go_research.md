# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/policy_reference_match.go

Source group: `group-035720-6c0e8dde0040`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/docker.go`
- **Purpose:** High-level sign/verify helpers for Docker manifest signatures in the “atomic” signature format.
- **Important symbols/config:** `SignOptions{Passphrase}`, `SignDockerManifestWithOptions`, `VerifyDockerManifestSignature`, `VerifyImageManifestSignatureUsingKeyIdentityList`.
- **Dependencies:** `manifest.Digest/MatchesDigest`, `docker/reference` normalization, `verifyAndExtractSignature` from `simple.go`, `internal.NewInvalidSignatureError`.
- **Integration role:** Bridge API used by callers that only have manifest bytes + Docker reference; enforces reference and digest checks via callback rules.
- **Risks:** Passphrase newline rejection is explicit (good consistency), but reference equality uses normalized `.String()`; policy can fail if callers expect looser matching.
- **Study notes:** Wrapper path is thin; core trust decisions are delegated to `verifyAndExtractSignature` and `SigningMechanism.Verify`.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/fulcio_cert.go`
- **Purpose:** Validate Fulcio-issued certs (chain, issuer extension, SAN email) and combine with Rekor SET verification.
- **Important symbols/config:** `fulcioTrustRoot`, `fulcioIssuerInCertificate`, `verifyFulcioCertificateAtTime`, `verifyRekorFulcio`, `parseLeafCertFromPEM`.
- **Dependencies:** `x509`, ASN.1 parsing, `sigstore/cryptoutils`, Fulcio OID constants, `internal.VerifyRekorSET`.
- **Integration role:** Used by sigstore policy evaluation when `fulcio` mode is configured (`policy_eval_sigstore.go`).
- **Risks:** SCT verification intentionally skipped; only email SAN subject matching is enforced (URI/other SAN types not yet handled); duplicate extension handling has Go-version caveats.
- **Study notes:** Time anchoring uses Rekor SET time for cert validation, not local now; this is a key trust-model choice.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/mechanism.go`
- **Purpose:** Defines signing/verification abstraction and common helpers around mechanism capabilities.
- **Important symbols/config:** `SigningMechanism` interface, `signingMechanismWithPassphrase`, `signingMechanismWithVerificationIdentityLookup`, `SigningNotSupportedError`, `gpgUntrustedSignatureContents`.
- **Dependencies:** Deprecated `x/crypto/openpgp` parser used only for untrusted content extraction.
- **Integration role:** Core contract implemented by gpgme/openpgp/sequoia backends; used across signing and policy verification code.
- **Risks:** Untrusted-content parser uses deprecated library; key ID from untrusted parse is explicitly non-authoritative.
- **Study notes:** API intentionally separates “verify” from “untrusted decode”; good pattern for secure caller behavior.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/mechanism_gpgme.go`
- **Purpose:** Primary GPG/OpenPGP implementation using `gpgme`, including signing with optional passphrase.
- **Important symbols/config:** `gpgmeSigningMechanism`, `newGPGMEContext`, `SignWithPassphrase`, `Verify`, `keyIdentityForVerificationKeyIdentity`.
- **Dependencies:** `github.com/proglottis/gpgme`, internal invalid-signature error type.
- **Integration role:** Default backend when not building with openpgp-only tag; supports signing and verification.
- **Risks:** `Close()` only removes ephemeral directory, doesn’t explicitly free gpgme context; passphrase callback writes newline-terminated secret to fd; verification accepts signature validity excluding trust model.
- **Study notes:** Verification identity may be subkey fingerprint and is remapped to primary via lookup when needed.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/mechanism_gpgme_only.go`
- **Purpose:** Ephemeral gpgme mechanism setup for trusted-public-key-only verification contexts.
- **Important symbols/config:** `newEphemeralGPGSigningMechanism`, `importKeysFromBytes`.
- **Dependencies:** temp dir management + gpgme key import results.
- **Integration role:** Used by `signedBy` policy and untrusted signature info paths requiring transient keyrings.
- **Risks:** Imported identities depend on gpgme import result entries where `Result == nil`; malformed/partial import behavior can reduce key set silently.
- **Study notes:** Careful deferred cleanup with `removeDir` flag avoids leaking temp keyring dirs on errors.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/mechanism_openpgp.go`
- **Purpose:** Build-tagged fallback backend using deprecated Go openpgp; verification-only.
- **Important symbols/config:** `openpgpSigningMechanism`, `SupportsSigning` returns `SigningNotSupportedError`, keyring loading from `GNUPGHOME`/`~/.gnupg/pubring.gpg`.
- **Dependencies:** `x/crypto/openpgp`, homedir helper.
- **Integration role:** Activated with `containers_image_openpgp`; keeps legacy environments functional without gpgme.
- **Risks:** Deprecated crypto implementation; trust and parsing behavior may diverge from gpgme; runtime signature expiry uses `time.Now()`.
- **Study notes:** Identity normalization uppercases fingerprints for compatibility with gpgme paths.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/mechanism_sequoia.go`
- **Purpose:** Build-tagged ephemeral verification mechanism using Sequoia.
- **Important symbols/config:** `sequoiaEphemeralSigningMechanism`, `newEphemeralGPGSigningMechanism`, signing methods intentionally return `SigningNotSupportedError`.
- **Dependencies:** `internal/sequoia` init + ephemeral mechanism.
- **Integration role:** Used when `containers_image_sequoia` is enabled for verification flows.
- **Risks:** No signing support through this legacy mechanism API; caller misuse returns explicit errors.
- **Study notes:** Intended direction is separate signer API (`simplesequoia.NewSigner`) rather than extending legacy mechanism interface.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/pki_cert.go`
- **Purpose:** Validate non-Fulcio PKI certificate chains and subject constraints for sigstore policy.
- **Important symbols/config:** `pkiTrustRoot`, `verifyPKI`, optional `subjectEmail` and `subjectHostname`, optional trusted intermediate pool.
- **Dependencies:** `x509`, `sigstore/cryptoutils`, shared `parseLeafCertFromPEM`.
- **Integration role:** Used by `prSigstoreSigned` when `pki` policy source is configured.
- **Risks:** Hostname/email checks are optional by config; weak config can over-trust CA-issued code-signing certs.
- **Study notes:** Untrusted intermediate chain is accepted in addition to configured intermediates, but chain still must root in configured roots.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/policy_config.go`
- **Purpose:** Strict policy parsing and constructor API for policy requirements/reference matchers.
- **Important symbols/config:** `DefaultPolicy`, `NewPolicyFromFile/Bytes`, `InvalidPolicyFormatError`, many `NewPR*` and `NewPRM*` constructors, strict `UnmarshalJSON` implementations.
- **Dependencies:** strict JSON helpers `internal.ParanoidUnmarshal*`, transport scope validation, Docker reference parsing.
- **Integration role:** Entry point for loading `/etc/containers/policy.json` style config into runtime policy objects.
- **Risks:** Large, complex parser surface; many “internal inconsistency” paths indicate reliance on constructor invariants; some unsupported key types accepted by schema but rejected at eval-time.
- **Study notes:** Strong anti-typo stance: unknown/duplicate fields are rejected; defaults `signedIdentity` to `matchRepoDigestOrExact` when omitted.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/policy_config_sigstore.go`
- **Purpose:** Option-based builder + strict JSON parsing for `sigstoreSigned`, Fulcio, and PKI policy blocks.
- **Important symbols/config:** `PRSigstoreSignedWith*` option set, `newPRSigstoreSigned`, `newPRSigstoreSignedFulcio`, `newPRSigstoreSignedPKI`.
- **Dependencies:** shared strict JSON utilities and policy reference matcher construction.
- **Integration role:** Encodes invariants (exactly one trust source, Rekor constraints with Fulcio, subject requirements) before policy evaluation.
- **Risks:** Field-name inconsistency in some error messages (`rekorPublickey...` casing) can confuse users; many combinations to test.
- **Study notes:** Constructor-option design cleanly centralizes validation logic and minimizes invalid internal states.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/policy_eval.go`
- **Purpose:** Top-level runtime policy evaluation API for signatures and run-allow decisions.
- **Important symbols/config:** `PolicyContext`, lifecycle state machine (`pcReady`, `pcInUse`, etc.), `GetSignaturesWithAcceptedAuthor`, `IsRunningImageAllowed`, `RequireSignatureVerification`.
- **Dependencies:** `unparsedimage` wrapper, transport identity scoping, requirement interface methods.
- **Integration role:** Orchestrator selecting applicable requirements by transport/scope and applying requirement semantics.
- **Risks:** Context is stateful and not re-entrant (`pcInUse` guard); misuse across goroutines could fail state transitions.
- **Study notes:** Requirement list is logical AND for run allowance; accepted signatures API is separate and weaker than run authorization.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/policy_eval_baselayer.go`
- **Purpose:** Stub evaluator for `signedBaseLayer`.
- **Important symbols/config:** `isRunningImageAllowed` hard-fails; `isSignatureAuthorAccepted` returns `sarUnknown`.
- **Dependencies:** only logging + shared requirement interfaces.
- **Integration role:** Placeholder; policy type exists in config/types but runtime behavior is unimplemented.
- **Risks:** Policies using `signedBaseLayer` will always reject; potential surprise if accepted at parse time.
- **Study notes:** Comment suggests this might better fail during parsing rather than at evaluation time.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/policy_eval_signedby.go`
- **Purpose:** Runtime evaluator for `signedBy` (currently GPG keyring mode).
- **Important symbols/config:** `prSignedBy.isSignatureAuthorAccepted`, `newEphemeralGPGSigningMechanism`, `verifyAndExtractSignature`, `isRunningImageAllowed`.
- **Dependencies:** manifest digest matching, `PolicyReferenceMatch`, `multierr` summary formatting.
- **Integration role:** Main classic container-signature verification path for policy-based image admission.
- **Risks:** Non-GPG key types are explicitly unimplemented at eval time; per-signature reinitialization of mechanism/keys may be costly.
- **Study notes:** Trust requires both signer key acceptance and signature payload checks (identity + manifest digest).

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/policy_eval_sigstore.go`
- **Purpose:** Runtime evaluator for `sigstoreSigned` policies (public key, Fulcio+Rekor, or PKI modes).
- **Important symbols/config:** `loadBytesFromConfigSources`, `prepareTrustRoot` variants, `isSignatureAccepted`, `isRunningImageAllowed`.
- **Dependencies:** sigstore cryptoutils, Rekor SET verification, Fulcio/PKI cert verification helpers, sigstore payload verifier.
- **Integration role:** Implements modern sigstore admission checks and attachment filtering by MIME type.
- **Risks:** `isSignatureAuthorAccepted` unimplemented (returns rejected), so author-query API is incomplete for sigstore; trust root loaded on each verification call (perf); nuanced Rekor/key matching error aggregation.
- **Study notes:** For Fulcio, Rekor proof is mandatory by config; for plain public keys, Rekor is optional and narrows accepted keys when configured.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/policy_eval_simple.go`
- **Purpose:** Evaluators for trivial requirements: allow-all and reject-all.
- **Important symbols/config:** `prInsecureAcceptAnything`, `prReject` method implementations.
- **Dependencies:** transport name helper for messages.
- **Integration role:** Baseline policy behavior and explicit policy intent markers.
- **Risks:** `insecureAcceptAnything` allows running without signature verification; easy misconfiguration footgun.
- **Study notes:** `insecureAcceptAnything` returns `sarUnknown` for signature-author checks by design (does not imply verified signatures).

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/policy_reference_match.go`
- **Purpose:** Concrete matching logic for `PolicyReferenceMatch` strategies.
- **Important symbols/config:** `prmMatchExact`, `prmMatchRepoDigestOrExact`, `prmMatchRepository`, `prmExactReference`, `prmExactRepository`, `prmRemapIdentity`.
- **Dependencies:** Docker reference parsing/normalization and image reference identity access.
- **Integration role:** Used by `signedBy` and `sigstoreSigned` checks to bind signatures to expected image identity semantics.
- **Risks:** Parsing failures collapse to non-match silently (boolean false), which can hide root causes; remap logic depends on prefix validity and parsing rewrites.
- **Study notes:** Digest-aware matcher relies on separate manifest-digest validation path, not solely on reference string comparison.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/policy_types.go`
- **Purpose:** In-memory policy model and private concrete types backing public interfaces.
- **Important symbols/config:** `Policy`, `PolicyTransportScopes`, `PolicyRequirements`, requirement type IDs (`prType*`), matcher type IDs (`prmType*`), sigstore config structs.
- **Dependencies:** Consumed by parser (`policy_config*.go`) and evaluator (`policy_eval*.go`).
- **Integration role:** Schema backbone for policy JSON and programmatic constructors.
- **Risks:** API marked unstable; comments describe constraints but enforcement spans multiple files, increasing drift risk.
- **Study notes:** Clear separation between public interfaces and private implementations prevents external custom requirement implementations.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/simple.go`
- **Purpose:** Atomic signature payload format definition, strict marshal/unmarshal, signing, and verification extraction pipeline.
- **Important symbols/config:** `Signature`, `untrustedSignature`, `signatureType`, `newUntrustedSignature`, `verifyAndExtractSignature`, `GetUntrustedSignatureInformationWithoutVerifying`.
- **Dependencies:** strict JSON helpers, digest parsing, `SigningMechanism`, version stamping (`creator`), ephemeral mechanism for untrusted extraction.
- **Integration role:** Core shared primitive behind Docker-manifest signature sign/verify and policy evaluators.
- **Risks:** `GetUntrustedSignatureInformationWithoutVerifying` may be misused by callers despite warnings; verification depends on mechanism identity semantics and optional primary-key lookup.
- **Study notes:** Validation is layered: cryptographic verification first, then strict JSON parse, then policy callbacks for digest/reference acceptance.

