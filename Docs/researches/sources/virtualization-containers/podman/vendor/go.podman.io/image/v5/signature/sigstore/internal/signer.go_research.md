# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/internal/signer.go

Source group: `group-035726-f5f24ad2d832`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/internal/signer.go`

**Purpose**
- Implements `signer.SignerImplementation` for creating sigstore-format image signatures in Podman’s vendored `go.podman.io/image` stack.
- Builds a payload from manifest digest + image reference, signs it, optionally uploads to Rekor, and emits a `signature.Signature` with sigstore annotations.

**Important symbols / configuration**
- `type Option func(*SigstoreSigner) error`
  - Initialization pattern: signer is configured via option closures across subpackages.
- `type SigstoreSigner`
  - `PrivateKey sigstoreSignature.Signer`: required signer backend.
  - `SigningKeyOrCert []byte`: paired with `PrivateKey`, used for Rekor upload input.
  - `FulcioGeneratedCertificate`, `FulcioGeneratedCertificateChain []byte`: optional Fulcio metadata included as annotations.
  - `RekorUploader func(...) ([]byte, error)`: optional Rekor integration hook.
- `SignImageManifest(ctx, m, dockerReference)`
  - Rejects name-only refs (must include tag or digest).
  - Computes `manifest.Digest(m)`.
  - Creates payload via `internal.NewUntrustedSigstorePayload(...)`, JSON-encodes, signs with `PrivateKey.SignMessage`.
  - Base64-encodes signature and assembles annotation map.
  - Optionally adds Fulcio cert/chain and Rekor SET annotation.
  - Returns `signature.SigstoreFromComponents(...)`.
- `ProgressMessage()` and `Close()` are minimal interface glue.

**Dependencies**
- External sigstore signer API: `github.com/sigstore/sigstore/pkg/signature`.
- Podman/image internal packages:
  - `docker/reference` for ref validation.
  - `manifest` for digest calculation.
  - `signature` for annotation keys and signature object construction.
  - `signature/internal` for payload structure creation.

**Integration role**
- Acts as the final signer assembly point after key/cert/Rekor setup done elsewhere via `Option`s.
- Produces signature artifacts in the exact annotation-based format expected by downstream sigstore verification flows in this codebase.

**Risks / edge cases**
- Hard failure if `PrivateKey` is nil indicates configuration-time validation is expected elsewhere.
- Rekor upload is all-or-nothing when enabled: upload error aborts signing result.
- Fulcio cert/chain bytes are inserted as raw string annotations; malformed or unexpected encoding could break consumers.
- Comment notes cosign policy ignores reference semantics; this code includes full reference to mitigate rollback visibility concerns, but verifier behavior still depends on external policy logic.

**Study notes**
- Trace where `Option` functions are defined to map all signer construction paths.
- Inspect `internal.NewUntrustedSigstorePayload` schema and corresponding verifier code for trust boundaries.
- Check Rekor uploader implementations for timeout/retry behavior and whether offline signing mode is handled at higher layers.

