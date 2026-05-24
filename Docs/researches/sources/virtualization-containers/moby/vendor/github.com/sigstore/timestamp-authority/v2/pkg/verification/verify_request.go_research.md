# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/timestamp-authority/v2/pkg/verification/verify_request.go

Source group: `group-033970-ac57f611e827`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/timestamp-authority/v2/pkg/verification/verify.go`

- **Purpose**: End-to-end verification for RFC3161 timestamp responses (TSR): parse response, validate PKCS7 signature and cert chain, enforce TSA certificate constraints, and verify artifact digest match.
- **Important symbols/configuration**:
  - `VerifyOpts`: policy knobs for verification (`OID`, `TSACertificate`, `Intermediates`, `Roots`, `Nonce`, `CommonName`).
  - `EKUOID`: OID `2.5.29.37` (Extended Key Usage), used to ensure EKU extension is marked critical on TSA leaf cert.
  - `VerifyTimestampResponse(...)`: main entry point.
  - `verifyTSRWithChain(...)`: chain validation + signer extraction.
  - `verifyLeafAndIntermediatesTimestampingEKU(...)`: EKU chaining enforcement (leaf strict, intermediates permissive if include timestamping/any).
- **Dependencies**:
  - `github.com/digitorus/timestamp`: parses RFC3161 response objects.
  - `github.com/digitorus/pkcs7`: validates PKCS7 signature/cert usage.
  - Go stdlib crypto/x509, ASN.1, hashing, big-int handling.
- **Integration role**:
  - Acts as the trust gate for vendored Sigstore TSA verification logic in Moby’s dependency tree.
  - Enforces both cryptographic integrity (signature/digest) and policy-level constraints (nonce, OID, CN, EKU rules).
- **Risks / edge cases**:
  - Explicitly **does not** do CRL/OCSP revocation checks.
  - `verifyHashedMessages` consumes `artifact io.Reader`; callers must provide a fresh/resettable reader if reused.
  - Empty or nil root/intermediate inputs are filtered, but trust correctness depends on caller-supplied root set quality.
  - Nonce/OID/CN checks are optional; security posture weakens if caller omits them.
  - Error text in nonce check may be semantically confusing (`incoming` vs expected TSR/request nonce).
- **Study notes**:
  - Cert validation path is split: PKCS7 chain verification first, then additional RFC3161-oriented policy checks.
  - EKU policy is intentionally stricter for leaf than intermediates; worth comparing with your org PKI expectations.
  - `verifyESSCertID` matches issuer+serial against provided TSA cert; useful when TSR omits certs or caller pins TSA identity.

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/timestamp-authority/v2/pkg/verification/verify_request.go`

- **Purpose**: Pre-validates incoming timestamp requests for allowed hash algorithms and digest length consistency before TSA processing.
- **Important symbols/configuration**:
  - Exported errors: `ErrWeakHashAlg`, `ErrUnsupportedHashAlg`, `ErrInconsistentDigestLength`.
  - `VerifyRequest(ts *timestamp.Request)`: accepts only `SHA-256`, `SHA-384`, `SHA-512`; rejects `SHA-1` as weak.
- **Dependencies**:
  - `crypto` hash identifiers.
  - `github.com/digitorus/timestamp` request type.
  - `github.com/pkg/errors` for sentinel error values.
- **Integration role**:
  - Serves as an input-hardening layer for RFC3161 request handling in the vendored timestamp-authority package.
  - Prevents weak hash usage and malformed request digests from entering signing/issuing flow.
- **Risks / edge cases**:
  - Policy is fixed to three SHA-2 algorithms; future algorithm agility (e.g., SHA-3) would require code change.
  - Relies on `timestamp.Request` fields being correctly parsed upstream.
- **Study notes**:
  - Error wrapping for digest length is structured (`%w`) so callers can both match sentinel error and inspect size details.
  - Security stance is explicit: underlying library may support SHA-1, but this layer intentionally disallows it.

