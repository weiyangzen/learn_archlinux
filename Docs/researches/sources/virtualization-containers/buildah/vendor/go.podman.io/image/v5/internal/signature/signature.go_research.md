# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/signature/signature.go

Source group: `group-027967-de9a3e7093d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/signature/signature.go`
- **Purpose**: Defines the core internal signature abstraction and the on-disk/on-wire framing for multiple signature formats.
- **Important symbols/configuration**:
  - `type FormatID string`: logical format discriminator.
  - `const SimpleSigningFormat`, `SigstoreFormat`: currently recognized formats.
  - `type Signature interface`: requires `FormatID()` and internal `blobChunk()`.
  - `Blob(sig Signature)`: serializes signatures; special-cases `simple-signing` for backward compatibility.
  - `FromBlob(blob []byte)`: deserializes either legacy OpenPGP-like simple-signing blobs or new framed blobs (`0x00 + format + '\n' + chunk`).
  - `UnsupportedFormatError(sig Signature)`: canonical unsupported-format error text.
- **Dependencies**: `bytes` (framing split / equality), `errors`, `fmt`.
- **Integration role**: Central adapter used by format-specific types (`SimpleSigning`, `Sigstore`) to provide one storage API with compatibility for historical container signature data.
- **Risks**:
  - Legacy auto-detection by first byte is heuristic; malformed or unusual data could be misclassified.
  - Format name validation is ASCII-printable only; strict but intentional.
  - `Blob()` compatibility path means simple-signing is structurally different from newer framed formats, adding parsing complexity.
- **Study notes**:
  - The `0x00` prefix is a deliberate disambiguator from text/legacy binary.
  - Adding a new format requires updating constants and `FromBlob` switch (and likely unsupported-format handling comments hint this).

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/signature/sigstore.go`
- **Purpose**: Implements the `Sigstore` signature type and its persistent JSON chunk representation.
- **Important symbols/configuration**:
  - Sigstore-related constants mirror cosign OCI conventions:
    - `SigstoreSignatureMIMEType`
    - `SigstoreSignatureAnnotationKey`
    - `SigstoreSETAnnotationKey`
    - `SigstoreCertificateAnnotationKey`
    - `SigstoreIntermediateCertificateChainAnnotationKey`
  - `type Sigstore`: stores `untrustedMIMEType`, `untrustedPayload`, `untrustedAnnotations`.
  - `SigstoreFromComponents(...)`: constructor with defensive cloning.
  - `sigstoreFromBlobChunk(...)`: JSON decode to internal object.
  - `blobChunk()`: JSON encode using private/public bridge struct `sigstoreJSONRepresentation`.
  - Accessors return cloned data (`bytes.Clone`, `maps.Clone`).
- **Dependencies**: `encoding/json`, `bytes`, Go `maps` package.
- **Integration role**: Format-specific implementation behind `Signature` interface; consumed through generic `Blob`/`FromBlob` framing in `signature.go`.
- **Risks**:
  - Fields are explicitly “untrusted”; callers must validate MIME/payload/annotations before trust decisions.
  - JSON schema is loosely typed for forward compatibility; unknown annotation semantics can propagate unless filtered.
  - Relies on Go version with `maps.Clone`.
- **Study notes**:
  - Design intentionally preserves unknown annotations to survive upstream cosign field evolution.
  - This type is storage/interchange oriented, not verification logic.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/signature/simple.go`
- **Purpose**: Implements legacy “simple signing” signature as opaque bytes.
- **Important symbols/configuration**:
  - `type SimpleSigning` with `untrustedSignature []byte`.
  - `SimpleSigningFromBlob(blobChunk []byte)`: constructor cloning input.
  - `FormatID()`: returns `SimpleSigningFormat`.
  - `blobChunk()`: returns cloned raw signature bytes.
  - `UntrustedSignature()`: safe accessor clone.
- **Dependencies**: `bytes` only.
- **Integration role**: Minimal legacy-format backend for the shared signature framework; parsed directly from historical OpenPGP-like blobs or framed format.
- **Risks**:
  - Opaque byte storage means correctness/security depends entirely on downstream verification code.
  - Same “untrusted” boundary concern: data copying protects mutability, not authenticity.
- **Study notes**:
  - Kept intentionally thin to preserve backward compatibility and avoid transforming legacy signature payloads.

