# Research: sources/virtualization-containers/podman/vendor/github.com/sigstore/protobuf-specs/gen/pb-go/common/v1/sigstore_common.pb.go

Source group: `group-035481-15b9a3293c01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/protobuf-specs/gen/pb-go/common/v1/sigstore_common.pb.go`

**Purpose**
- Generated Go protobuf bindings for `sigstore_common.proto` (Sigstore common v1 schema).
- Defines core cryptographic and identity data models used across Sigstore flows: hashes, signatures, keys, certs, SANs, OIDs, and time ranges.
- Provides runtime protobuf reflection/descriptor metadata (`File_sigstore_common_proto`) for serialization, JSON/proto mapping, and interop.

**Important symbols / configuration**
- Enums:
  - `HashAlgorithm`: allowed digest families (`SHA2_*`, `SHA3_*`, plus `UNSPECIFIED`).
  - `PublicKeyDetails`: curated key+signature algorithm combinations; includes active, deprecated, and experimental (`ML_DSA_65`, `ML_DSA_87`) entries.
  - `SubjectAlternativeNameType`: `EMAIL`, `URI`, `OTHER_NAME`, `UNSPECIFIED`.
- Core messages:
  - `HashOutput { algorithm, digest }`
  - `MessageSignature { message_digest, signature }` (digest is identification aid, not verification input per comment).
  - `PublicKey { raw_bytes, key_details, valid_for }`
  - `X509Certificate`, `X509CertificateChain`
  - `SubjectAlternativeName { type, oneof identity(regexp|value) }`
  - `TimeRange { start, optional end }` (closed interval semantics).
  - Supporting IDs/metadata: `LogId`, `PublicKeyIdentifier`, `ObjectIdentifier`, `ObjectIdentifierValuePair`, `DistinguishedName`, `RFC3161SignedTimestamp`.
- Generated runtime scaffolding:
  - Version guards via `protoimpl.EnforceVersion`.
  - Raw descriptor compression and `TypeBuilder` init.
  - Oneof wrapper registration (`SubjectAlternativeName` plus synthetic optional fields).

**Dependencies**
- Protobuf runtime: `google.golang.org/protobuf/{reflect/protoreflect,runtime/protoimpl}`.
- Well-known type: `google.golang.org/protobuf/types/known/timestamppb`.
- Side-effect import of Google API annotations package.
- Standard libs: `reflect`, `sync`, `unsafe` (for descriptor byte/string slicing/compression).

**Integration role**
- Vendor-pinned schema contract inside Podman’s vendored Sigstore stack.
- Upstream Sigstore components (signing, transparency log identity, cert-based verification) exchange these exact types; this file is the Go wire-format boundary and reflection source.
- Any app code should consume these types, not edit this file directly.

**Risks / caveats**
- **Do not edit manually**: regenerated from proto; local edits will be overwritten.
- Crypto-policy drift risk: deprecated `PublicKeyDetails` values still present for compatibility; callers must enforce acceptable algorithms explicitly.
- `UNSPECIFIED` enum defaults can silently appear if validation is weak.
- `MessageSignature.message_digest` can be misused for verification despite explicit warning.
- `unsafe` descriptor handling is generator/runtime-managed; avoid copying patterns into hand-written code.

**Study notes**
- Treat this file as an API surface map; behavior/policy lives in consuming verification/signing code.
- If researching compatibility issues, inspect:
  - enum additions/removals (especially `PublicKeyDetails`)
  - oneof usage (`SubjectAlternativeName.identity`)
  - optional-field presence semantics (`raw_bytes`, `valid_for`, `TimeRange.end`).
- For functional changes, modify upstream `.proto` and regenerate, then verify downstream validation logic matches new enum/message semantics.

