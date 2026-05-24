# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/signature/signature.go

Source group: `group-037498-030e601732d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/signature/signature.go`

- **Purpose**
  - Defines the internal signature abstraction (`Signature`) and the stable blob envelope used for persistence and later parsing.
  - Handles backward compatibility with legacy simple-signing blobs (raw OpenPGP bytes) while supporting newer typed formats.

- **Important symbols / configuration**
  - `type FormatID string` with constants:
    - `SimpleSigningFormat = "simple-signing"`
    - `SigstoreFormat = "sigstore-json"`
  - `type Signature interface`:
    - `FormatID() FormatID`
    - `blobChunk() ([]byte, error)` (internal serialized payload)
  - `Blob(sig Signature)`:
    - For `SimpleSigningFormat`, returns raw chunk (legacy compatibility).
    - For others, prefixes: `0x00 + format + "\n" + chunk`.
  - `FromBlob(blob []byte)`:
    - Detects legacy OpenPGP packet-leading bytes and maps to `SimpleSigningFromBlob`.
    - Detects new framed format via leading `0x00`, ASCII format tag, newline separator.
    - Routes to `SimpleSigningFromBlob` or `sigstoreFromBlobChunk`.
  - `UnsupportedFormatError(sig Signature)`:
    - Distinguishes known-but-unsupported vs unknown format IDs.

- **Dependencies**
  - Standard library only: `bytes`, `errors`, `fmt`.
  - Relies on constructors/parsers implemented in sibling files (`SimpleSigningFromBlob`, `sigstoreFromBlobChunk`).

- **Integration role**
  - Central dispatch/codec layer for all signature kinds in this package.
  - Provides long-term storage format boundary used by higher-level image/signature workflows.

- **Risks**
  - Format evolution risk: `FormatID` constants and `FromBlob` switch must stay synchronized.
  - Legacy byte-prefix heuristic may reject uncommon but valid historical encodings not covered.
  - Strict ASCII validation on format tag prevents malformed input but can break if future tags violate this assumption.

- **Study notes**
  - The `0x00` prefix is an explicit framing guard to disambiguate from arbitrary text/binary.
  - `blobChunk()` is intentionally internal; callers should persist via `Blob()` only.

---

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/signature/sigstore.go`

- **Purpose**
  - Implements the `Sigstore` signature type and its JSON-based chunk serialization for persistent storage.

- **Important symbols / configuration**
  - Constants mirror cosign OCI conventions:
    - `SigstoreSignatureMIMEType`
    - `SigstoreSignatureAnnotationKey`
    - `SigstoreSETAnnotationKey`
    - `SigstoreCertificateAnnotationKey`
    - `SigstoreIntermediateCertificateChainAnnotationKey`
  - `type Sigstore` stores:
    - `untrustedMIMEType string`
    - `untrustedPayload []byte`
    - `untrustedAnnotations map[string]string`
  - `SigstoreFromComponents(...)` clones all incoming mutable data.
  - `sigstoreFromBlobChunk(...)` unmarshals JSON into private struct and reconstructs `Sigstore`.
  - `FormatID()` returns `SigstoreFormat`.
  - `blobChunk()` marshals JSON representation.
  - Getter methods return clones (`bytes.Clone`, `maps.Clone`) for immutability safety.

- **Dependencies**
  - Standard library: `bytes`, `encoding/json`, `maps`.
  - Coupled to `signature.go` through `SigstoreFormat` and `sigstoreFromBlobChunk` dispatch.

- **Integration role**
  - Provides the concrete non-legacy signature implementation for typed/framed blobs.
  - Preserves unknown annotations for forward compatibility with sigstore/cosign field changes.

- **Risks**
  - Data is explicitly “untrusted”; consumers must validate cryptographically elsewhere.
  - JSON shape changes in external ecosystems may still break decode if incompatible.
  - Annotation keys are constants but not enforced structurally; misuse is possible by callers.

- **Study notes**
  - Design intentionally avoids rigid field modeling to survive upstream annotation churn.
  - Clone-on-input/output pattern prevents accidental mutation leaks across package boundaries.

---

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/signature/simple.go`

- **Purpose**
  - Implements `SimpleSigning`, the legacy simple-signing/OpenPGP signature container.

- **Important symbols / configuration**
  - `type SimpleSigning` with `untrustedSignature []byte`.
  - `SimpleSigningFromBlob(blobChunk []byte)` clones raw bytes into struct.
  - `FormatID()` returns `SimpleSigningFormat`.
  - `blobChunk()` returns cloned raw signature bytes.
  - `UntrustedSignature()` exposes cloned signature bytes.

- **Dependencies**
  - Standard library: `bytes`.
  - Coupled to `signature.go` for format ID and parse/serialize routing.

- **Integration role**
  - Backward-compatible representation used both for raw legacy blobs and framed blobs tagged `simple-signing`.

- **Risks**
  - No inline validation/parsing of OpenPGP structure; malformed data passes through as opaque bytes.
  - Trust boundary is external: verification logic must not assume integrity from this type alone.

- **Study notes**
  - Very thin wrapper by design; package-level blob framing/parsing is handled in `signature.go`.
  - Clone semantics match `Sigstore` style to reduce mutation bugs.

