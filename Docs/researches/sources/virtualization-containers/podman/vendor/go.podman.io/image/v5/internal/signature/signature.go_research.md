# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/signature/signature.go

Source group: `group-035688-77c24a0237a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/signature/signature.go`
- **Purpose:** Defines the core signature abstraction and wire format framing for long-term storage (`Signature` interface, `Blob`, `FromBlob`), including backward compatibility with legacy simple-signing blobs.
- **Important symbols/config:**
  - `FormatID` with known values `SimpleSigningFormat` (`"simple-signing"`) and `SigstoreFormat` (`"sigstore-json"`).
  - `Signature` interface requires `FormatID()` and internal `blobChunk()`.
  - `Blob(sig)` encoding rule: simple-signing stored raw; other formats stored as `0x00 + format + "\n" + chunk`.
  - `FromBlob(blob)` decoding rule: auto-detects OpenPGP packet starts for legacy simple-signing; parses framed newer format; rejects malformed/non-ASCII format IDs.
  - `UnsupportedFormatError(sig)` distinguishes known-but-unsupported vs unknown format IDs.
- **Dependencies:** `bytes` (format parsing), `errors` (empty blob error), `fmt` (structured error text); depends on package-local constructors `SimpleSigningFromBlob` and `sigstoreFromBlobChunk`.
- **Integration role:** This is the package entrypoint for serialization/deserialization across signature implementations; other signature types plug in by implementing `Signature`.
- **Risks/edge cases:**
  - Format registry is manual; adding new `FormatID` requires updates in multiple switches (explicit FIXME notes this).
  - Legacy detection relies on selected OpenPGP starting bytes; unexpected valid encodings may be rejected.
  - `0x00` prefix framing is critical; any producer mismatch breaks interoperability.
- **Study notes:** Focus on compatibility contract in `Blob`/`FromBlob`; this file effectively defines persisted signature ABI for this internal package.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/signature/sigstore.go`
- **Purpose:** Implements the sigstore/cosign-backed signature type with a JSON persistence model designed for forward compatibility.
- **Important symbols/config:**
  - Constants mirror cosign OCI conventions: MIME type and annotation keys (`.../signature`, `.../bundle`, `.../certificate`, `.../chain`).
  - `Sigstore` stores only `untrustedMIMEType`, `untrustedPayload`, and full `untrustedAnnotations` map.
  - `sigstoreJSONRepresentation` is the exported-field surrogate used only for JSON marshal/unmarshal.
  - `SigstoreFromComponents` clones all inputs defensively.
  - `sigstoreFromBlobChunk` parses JSON and reconstructs via cloning constructor.
- **Dependencies:** `encoding/json` for storage encoding, `bytes.Clone` for payload copy safety, `maps.Clone` for annotation map copy safety.
- **Integration role:** Concrete `Signature` implementation selected by `FormatID() == SigstoreFormat`; consumed by shared framing in `signature.go`.
- **Risks/edge cases:**
  - Trust boundary is explicit (`Untrusted*`), but callers could still misuse fields without verification.
  - JSON schema changes are somewhat tolerated by preserving opaque annotations, but required fields/types still matter.
  - Marshal/unmarshal errors propagate directly; no schema-level validation here.
- **Study notes:** Key design choice is preserving unknown annotations for compatibility with evolving cosign metadata instead of rigid typed fields.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/signature/simple.go`
- **Purpose:** Implements legacy “simple signing” signature as an opaque byte blob wrapper.
- **Important symbols/config:**
  - `SimpleSigning` holds `untrustedSignature []byte`.
  - `SimpleSigningFromBlob` constructs from raw bytes with cloning.
  - `FormatID()` returns `SimpleSigningFormat`.
  - `blobChunk()` and `UntrustedSignature()` both return cloned bytes.
- **Dependencies:** `bytes.Clone` only.
- **Integration role:** Backward-compatible signature type used by `signature.go` for both legacy auto-detected blobs and explicit `simple-signing` format.
- **Risks/edge cases:**
  - No structural validation of signature bytes in this type; malformed data is preserved as-is.
  - Security semantics depend on downstream verification logic outside this file.
- **Study notes:** This file is intentionally minimal; its main concern is immutability/copy safety rather than parsing logic.

