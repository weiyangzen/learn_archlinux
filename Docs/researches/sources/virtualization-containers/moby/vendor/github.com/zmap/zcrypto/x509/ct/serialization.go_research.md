# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/ct/serialization.go

Source group: `group-034072-ba337fe7c1ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/ct/serialization.go`

- **Purpose**
  - Implements binary serialization/deserialization helpers for Certificate Transparency (CT) structures used here, mainly `DigitallySigned` and `SignedCertificateTimestamp` (SCT).
  - Scoped subset copied from `certificate-transparency-go` to avoid importing full CT dependency graph.

- **Important symbols / configuration**
  - Length-prefix constants: `CertificateLengthBytes`, `PreCertificateLengthBytes`, `ExtensionsLengthBytes`, `CertificateChainLengthBytes`, `SignatureLengthBytes`.
  - Core helpers:
    - `writeUint`, `readUint`: big-endian fixed-width integer encoding/decoding.
    - `writeVarBytes`, `readVarBytes`: length-prefixed byte array encode/decode.
  - SCT/signature API:
    - `UnmarshalDigitallySigned`, `MarshalDigitallySigned`, internal `marshalDigitallySignedHere`.
    - `DeserializeSCT` dispatches by `SCTVersion`; currently supports only `V1` via `deserializeSCTV1`.

- **Dependencies**
  - Standard library only: `encoding/binary`, `errors`, `fmt`, `io`.
  - Type dependencies from sibling file: `DigitallySigned`, `SignedCertificateTimestamp`, `HashAlgorithm`, `SignatureAlgorithm`, `V1`, `ErrNotEnoughBuffer`.

- **Integration role**
  - Binary parser/encoder boundary for CT data in vendored `zcrypto/x509/ct`.
  - Feeds parsed SCT fields (`LogID`, `Timestamp`, `Extensions`, `Signature`) into higher-level x509/certificate processing.

- **Risks / caveats**
  - `readVarBytes` allocates `make([]byte, l)` directly from untrusted length field; large lengths can cause memory pressure/DoS.
  - `DeserializeSCT` rejects unknown versions; strict behavior may break forward compatibility with future SCT versions.
  - `marshalDigitallySignedHere` casts `sigLen` to `uint16` without explicit overflow check; signatures >65535 bytes would truncate length prefix.
  - Error paths are clear but mostly generic; limited context for upstream observability.

- **Study notes**
  - Confirm all call sites bound input size before `DeserializeSCT`.
  - Check whether signature size is constrained by upstream protocol validation before marshaling.
  - Verify expected handling policy for unknown SCT versions in consuming code.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/x509/ct/types.go`

- **Purpose**
  - Defines CT data model and JSON/base64 conversion logic for hashes, signatures, and SCTs.
  - Provides enum/string mappings and a few preallocated error values.

- **Important symbols / configuration**
  - Types: `CTExtensions`, `SHA256Hash`, `DigitallySigned`, `Version`, `SignedCertificateTimestamp`.
  - Enum constants:
    - `HashAlgorithm`: `None`, `MD5`, `SHA1`, `SHA224`, `SHA256`, `SHA384`, `SHA512`.
    - `SignatureAlgorithm`: `Anonymous`, `RSA`, `DSA`, `ECDSA`.
    - CT version: `V1`.
  - Conversion methods:
    - `SHA256Hash`: `FromBase64String`, `Base64String`, JSON marshal/unmarshal.
    - `DigitallySigned`: `FromBase64String`, `Base64String`, JSON marshal/unmarshal.
  - SCT JSON behavior:
    - `SignedCertificateTimestamp.MarshalJSON` converts `Timestamp` from ms to sec.
    - Caps overflow using `kMaxTimestamp = 253402300799`, resets to `0` if exceeded.
  - Errors:
    - `ErrInvalidVersion`, `ErrNotEnoughBuffer` via `sctError`.

- **Dependencies**
  - Standard library: `bytes`, `crypto/sha256`, `encoding/base64`, `encoding/json`, `fmt`.
  - Uses serialization functions from sibling file: `UnmarshalDigitallySigned`, `MarshalDigitallySigned`.

- **Integration role**
  - Canonical in-package CT type definitions consumed by parser/serializer code and JSON-facing layers.
  - Bridges wire format and API/JSON representations, especially for SCT/log-id/signature transport.

- **Risks / caveats**
  - Hash/signature algorithm enums include weak/legacy values (`MD5`, `SHA1`, `DSA`); policy enforcement must happen elsewhere.
  - Timestamp comment notes ms storage but sec JSON output; unit mismatch can cause misuse if callers assume one unit everywhere.
  - Overflow handling silently zeroes timestamp in JSON, which can hide bad data unless callers validate.
  - `ErrInvalidVersion` exists but is not used in provided serializer path.

- **Study notes**
  - Audit downstream callers for timestamp unit assumptions (ms in struct vs sec in JSON).
  - Check whether cryptographic policy filters disallowed algorithms after decode.
  - Verify whether `ErrInvalidVersion` is dead code or used in other vendored files.

