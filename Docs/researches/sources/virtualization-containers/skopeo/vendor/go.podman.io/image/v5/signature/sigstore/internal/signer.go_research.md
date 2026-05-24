# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/internal/signer.go

Source group: `group-037534-7ab8c12e8a32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/internal/signer.go`

**Purpose**
- Implements a sigstore-backed signer (`SigstoreSigner`) for container image manifests.
- Produces a `signature.Signature` object containing:
  - JSON payload (digest + image reference)
  - Base64 signature annotation
  - Optional Fulcio cert/chain annotations
  - Optional Rekor SET annotation

**Important symbols / configuration**
- `type Option func(*SigstoreSigner) error`
  - Constructor/config pattern is external; this file assumes options populated required fields.
- `type SigstoreSigner struct`
  - `PrivateKey sigstoreSignature.Signer`: required for signing.
  - `SigningKeyOrCert []byte`: paired with `PrivateKey`, used for Rekor upload.
  - `FulcioGeneratedCertificate`, `FulcioGeneratedCertificateChain`: optional cert metadata.
  - `RekorUploader func(...) ([]byte, error)`: optional transparency-log upload hook.
- `ProgressMessage()`: fixed user-facing progress text.
- `SignImageManifest(...)`:
  - Guards: fails if no private key; rejects name-only references (must include tag or digest).
  - Computes manifest digest via `manifest.Digest`.
  - Builds payload via `internal.NewUntrustedSigstorePayload(manifestDigest, dockerReference.String())`.
  - Signs payload bytes using `PrivateKey.SignMessage`.
  - Optionally uploads to Rekor and attaches SET.
  - Returns `signature.SigstoreFromComponents(...)`.
- `Close()`: no-op (returns `nil`).

**Dependencies**
- External sigstore signing API: `github.com/sigstore/sigstore/pkg/signature`.
- Podman/image internals:
  - Docker reference parsing/validation (`docker/reference`)
  - Manifest digesting (`manifest`)
  - Signature object/annotation constants (`internal/signature`, `signature/internal`).

**Integration role**
- Acts as signer implementation for a broader signing framework (comment references `signer.SignerImplementation`).
- Bridges key material + optional Fulcio/Rekor outputs into image-signature annotations expected by sigstore/cosign-compatible workflows.
- Vendor location indicates this is consumed as pinned third-party code within the repo.

**Risks / edge cases**
- `Option` wiring is outside this file; misconfiguration is only caught late (`PrivateKey == nil` runtime error).
- Tag/digest enforcement may reject workflows using bare repository names.
- Payload includes full reference string; comments note cosign policy ignores tag for decisions, which may limit rollback detection semantics.
- Certificates/SET are inserted as raw `string([]byte)`; assumes upstream bytes are already proper textual forms.
- `Close()` is inert; if underlying signer later requires cleanup, resource lifecycle could be missed.

**Study notes**
- Verify where options are applied and where `SigningKeyOrCert` invariants are enforced.
- Trace `internal.NewUntrustedSigstorePayload` schema to confirm compatibility with verifier expectations.
- Check how `signature.SigstoreFromComponents` serializes payload+annotations and what consumers require for validation.
- Review Rekor uploader implementations for retry/error semantics and trust assumptions.

