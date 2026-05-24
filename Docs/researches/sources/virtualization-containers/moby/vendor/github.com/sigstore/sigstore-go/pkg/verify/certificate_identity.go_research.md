# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/verify/certificate_identity.go

Source group: `group-033963-fe39ed706186`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/verify/certificate.go`
- **Purpose:** Verifies a Fulcio leaf certificate against trusted Fulcio CAs at a specific observer timestamp.
- **Important symbols/config:** `VerifyLeafCertificate(observerTimestamp, leafCert, trustedMaterial)`; iterates `trustedMaterial.FulcioCertificateAuthorities()` and returns on first successful chain.
- **Dependencies:** `crypto/x509`, `time`, `root.TrustedMaterial`.
- **Integration role:** Called by higher-level verifier flow to anchor cert validation to trusted roots and timestamp context.
- **Risks/study notes:** Error is intentionally coarse (`"leaf certificate verification failed"`), so root-cause detail from individual CA attempts is lost.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/verify/certificate_identity.go`
- **Purpose:** Defines certificate identity matching (SAN, issuer, Fulcio extensions) and policy matching across multiple candidate identities.
- **Important symbols/config:**
  - Matchers: `SubjectAlternativeNameMatcher`, `IssuerMatcher` with exact and regex modes.
  - Constructors enforce minimum criteria: `NewCertificateIdentity`, `NewShortCertificateIdentity`.
  - Verification types: `CertificateIdentity.Verify`, `CertificateIdentities.Verify`.
  - Error taxonomy: `ErrValueMismatch`, `ErrValueRegexMismatch`, `ErrNoMatchingCertificateIdentity` (`Unwrap() []error`).
- **Dependencies:** `regexp`, `encoding/json`, `fulcio/certificate` summary/extensions helpers.
- **Integration role:** Used as post-crypto policy enforcement in verifier (`WithCertificateIdentity` flow).
- **Risks/study notes:**
  - Regex fields are value `regexp.Regexp` (not pointer); empty regex checks rely on `Regexp.String() == ""`.
  - `CertificateIdentities.Verify` returns `&ci` from range variable (copy semantics); safe for read use, but not original slice element pointer.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/verify/errors.go`
- **Purpose:** Wraps verification failures in a typed error.
- **Important symbols/config:** `ErrVerification`, `NewVerificationError`, `Unwrap`, `Error`/`String`.
- **Dependencies:** `fmt`.
- **Integration role:** Generic error wrapper for caller-facing verification context.
- **Risks/study notes:** Wrapper is simple and preserves root error via `Unwrap`; no structured metadata beyond string context.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/verify/interface.go`
- **Purpose:** Declares core verification interfaces (`SignedEntity`, `VerificationContent`, `SignatureContent`, etc.) and a base stub implementation.
- **Important symbols/config:**
  - `SignedEntity` aggregates capabilities: timestamps, tlog entries, signature, version, etc.
  - `VerificationContent` abstraction supports cert-based and key-based verification paths.
  - `BaseSignedEntity` returns `errNotImplemented` for extensibility/testing.
- **Dependencies:** `x509`, `time`, `in-toto`, `dsse`, `root`, `tlog`.
- **Integration role:** Contract layer between bundle formats/entities and verification engine.
- **Risks/study notes:** Callers embedding `BaseSignedEntity` must override required methods or verification will fail with `not implemented`.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/verify/sct.go`
- **Purpose:** Verifies certificate-embedded SCTs against trusted CT logs with threshold semantics.
- **Important symbols/config:**
  - `VerifySignedCertificateTimestamp(chains, threshold, trustedMaterial)`.
  - Extracts SCTs via `x509util.ParseSCTsFromCertificate`.
  - Enforces CT log key validity windows (`ValidityPeriodStart/End`).
- **Dependencies:** `certificate-transparency-go` (`ct`, `ctutil`, CT x509 parsers), trusted root CT logs.
- **Integration role:** Optional verifier stage when `WithSignedCertificateTimestamps(...)` is enabled.
- **Risks/study notes:**
  - Counts successful `(SCT, chain)` verifications; thresholds may be met via multiplicity across chains, not strictly unique SCTs.
  - Unknown CT log IDs are skipped (not fatal), so coverage depends on trust root completeness.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/verify/signature.go`
- **Purpose:** Implements signature verification for DSSE envelopes and message signatures, with artifact/artifact-digest modes and backward-compat verifier behavior.
- **Important symbols/config:**
  - Entry points: `VerifySignature`, `VerifySignatureWithArtifacts`, `VerifySignatureWithArtifactDigests`.
  - DSSE rule: `ErrDSSEInvalidSignatureCount` enforces exactly one DSSE signature.
  - Compatibility path: `compatVerifier`, `compatSignatureVerifier` for older ECDSA P384/P521 SHA-256 behavior.
  - DoS guards: `maxAllowedSubjects=1024`, `maxAllowedSubjectDigests=32`, `limitSubjects`.
  - Digest selection: `getHashFunctions`, `algStringToHashFunc`, `multihasher`.
- **Dependencies:** Sigstore signature libs, DSSE libs, in-toto statement model, x509/crypto primitives.
- **Integration role:** Cryptographic signature check core used by `Verifier.Verify`.
- **Risks/study notes:**
  - Compatibility fallback logs to stderr on retry; may produce noisy CLI output.
  - Message-signature digest-only path explicitly rejects ED25519 (must provide full artifact).
  - Unsupported subject digest algs are skipped during hash-function selection; can reduce matchability and lead to “no supported digest algorithms” failures.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/verify/signed_entity.go`
- **Purpose:** Main orchestration layer: verifier configuration, policy model, end-to-end verification pipeline, and verification result model.
- **Important symbols/config:**
  - Core types: `Verifier`, `VerifierConfig`, `VerificationResult`, `PolicyConfig`, `PolicyBuilder`.
  - Config options: `WithSignedTimestamps`, `WithObserverTimestamps`, `WithTransparencyLog`, `WithIntegratedTimestamps`, `WithSignedCertificateTimestamps`, `WithCurrentTime`, `WithNoObserverTimestamps`.
  - Policy options: `WithArtifact(s)`, `WithArtifactDigest(s)`, `WithoutArtifactUnsafe`, `WithCertificateIdentity`, `WithoutIdentitiesUnsafe`, `WithKey`.
  - `VerifierConfig.Validate()` enforces timestamp-strategy invariants.
- **Dependencies:** Helpers in this package (`VerifyTlogEntry`, `VerifySignedTimestamp*`, `VerifyLeafCertificate`, `VerifySignedCertificateTimestamp`, signature helpers), Fulcio certificate summary, protobuf JSON.
- **Integration role:** Entry point for consumers: takes `SignedEntity + policy`, verifies transparency/timestamps/cert/signature, then applies identity/artifact policy.
- **Risks/study notes:**
  - `WithCurrentTime()` trusts local clock; weak for short-lived cert workflows if observer evidence is expected.
  - `PolicyBuilder` always includes `artifactPolicy`; passing `nil` artifact option would be unsafe for callers.
  - Legacy bundle versions (`0.1`-`0.3`) enable signature-compat fallback, expanding acceptance surface by design.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/verify/tlog.go`
- **Purpose:** Verifies Rekor transparency log entries, inclusion promise/proof, signature/key consistency, and optional integrated-time trust.
- **Important symbols/config:**
  - `VerifyTlogEntry(entity, trustedMaterial, logThreshold, trustIntegratedTime)`.
  - DoS/abuse guards: `maxAllowedTlogEntries=32`, duplicate entry rejection by `(LogKeyID, LogIndex)`.
  - Rekor v1 vs v2 path split via `hasRekorV1STH`.
- **Dependencies:** `sigstore-go/pkg/tlog`, trusted Rekor log metadata/keys, signature verifier loader.
- **Integration role:** Called before observer timestamp establishment; supplies verified integrated timestamps when enabled.
- **Risks/study notes:**
  - Entries with unknown trust-root log key are skipped, reducing effective count toward threshold.
  - Only inclusion-promise path contributes timestamps; inclusion-proof-only entries are intentionally not treated as signed time evidence.
  - v1/v2 checkpoint detection uses heuristic regex on checkpoint origin line.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/verify/tsa.go`
- **Purpose:** Verifies RFC3161 signed timestamps from trusted TSAs and applies uniqueness/threshold logic.
- **Important symbols/config:**
  - `VerifySignedTimestamp`, `VerifySignedTimestampWithThreshold`.
  - DoS guard: `maxAllowedTimestamps=32`.
  - Duplicate TSA prevention: `isDuplicateTSA` by TSA URI.
  - Per-token verifier: `verifySignedTimestamp` iterates `trustedMaterial.TimestampingAuthorities()`.
- **Dependencies:** `root.TrustedMaterial`, entity signature content.
- **Integration role:** Feeds observer timestamp set used for cert-time validation and threshold policies in `Verifier`.
- **Risks/study notes:**
  - Individual timestamp failures are accumulated and can be surfaced on threshold miss (`errors.Join(...)`), helpful for diagnostics.
  - Duplicate detection is URI-based; correctness depends on stable/unique URI identity for TSA authorities.

