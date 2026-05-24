# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/manifest/docker_schema2_list.go

Source group: `group-035681-4cafdea9b313`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/manifest/common.go`
- **Purpose:** Guardrail for manifest parsing: `ValidateUnambiguousManifestFormat` rejects payloads that contain “essential” fields from multiple known manifest families.
- **Important symbols/config:** `AllowedManifestFields` bitmask and constants (`AllowedFieldConfig`, `AllowedFieldFSLayers`, `AllowedFieldHistory`, `AllowedFieldLayers`, `AllowedFieldManifests`).
- **Dependencies:** `encoding/json`, `fmt`.
- **Integration role:** Called after format/version checks to detect ambiguous JSON before format-specific decoding.
- **Risks:** Manual field checks can drift when new manifest formats/fields are introduced; function intentionally assumes caller already did strict format validation.
- **Study notes:** Track all call sites to confirm they perform “magic number/version” checks first.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/manifest/docker_schema2.go`
- **Purpose:** Defines Docker schema2 descriptor model.
- **Important symbols/config:** `Schema2Descriptor` (`MediaType`, `Size`, `Digest`, optional `URLs`).
- **Dependencies:** `github.com/opencontainers/go-digest`.
- **Integration role:** Embedded by schema2 manifest-list descriptors and used in cross-format conversion paths.
- **Risks:** Struct-only file; correctness depends on upstream validation elsewhere.
- **Study notes:** Follow where `Size`/`Digest` are validated before use.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/manifest/docker_schema2_list.go`
- **Purpose:** Docker schema2 manifest list representation plus operations (query, edit, choose instance, serialize, convert).
- **Important symbols/config:** `Schema2PlatformSpec`, `Schema2ManifestDescriptor`, `Schema2ListPublic`, `Schema2List`; key methods `EditInstances`, `ChooseInstance`, `ConvertToMIMEType`, `Schema2ListPublicFromManifest`.
- **Dependencies:** `encoding/json`, `fmt`, `slices`, OCI spec types, internal platform matcher, compression types, system context.
- **Integration role:** One concrete `List` implementation used by `ListFromBlob`; bridges Docker list ↔ OCI index.
- **Risks:** `UpdateInstances` assumes positional alignment with `list.Manifests`; add path requires non-nil platform; compression handling is fixed to gzip for schema2 list reads.
- **Study notes:** Compare behavior with OCI index implementation for parity (annotations/compression semantics differ).

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/manifest/errors.go`
- **Purpose:** Specialized error type for image-only operations invoked on OCI artifacts/non-image payloads.
- **Important symbols/config:** `NonImageArtifactError`, `NewNonImageArtifactError`, duplicate constant `dockerV2Schema2ConfigMediaType` (explicit FIXME).
- **Dependencies:** `fmt`, OCI manifest type.
- **Integration role:** Enables typed error handling (`errors.As`) by higher layers.
- **Risks:** Duplicate media-type constant can diverge from canonical constant; artifact discrimination is intentionally limited and noted as incomplete.
- **Study notes:** Locate all `NewNonImageArtifactError` producers/consumers to assess user-facing behavior.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/manifest/list.go`
- **Purpose:** Defines common manifest-list interfaces and edit/update DTOs; dispatches parsing by MIME type.
- **Important symbols/config:** `ListPublic`, `List`, `ListUpdate`, `ListEdit`, `ListOp*`, `ListFromBlob`, `ListPublicFromBlob`.
- **Dependencies:** `fmt`, digest, OCI platform types, compression types, system context.
- **Integration role:** Core abstraction boundary for schema2 list and OCI index implementations.
- **Risks:** `NormalizedMIMEType` fallback can map unknown media types to schema1 signed, affecting routing; `ListEdit` supports rich metadata but each backend applies subsets differently.
- **Study notes:** Validate invariants around `DeleteIndex` ordering and update completeness in callers.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/manifest/manifest.go`
- **Purpose:** Shared manifest utilities: media-type constants, MIME guessing/normalization, digest handling, compression compatibility/reuse logic.
- **Important symbols/config:** MIME constants, `GuessMIMEType`, `Digest`/`DigestWithAlgorithm`, `NormalizedMIMEType`, `MIMETypeSupportsCompressionAlgorithm`, `CandidateCompressionMatchesReuseConditions`.
- **Dependencies:** `encoding/json`, `slices`, `libtrust`, OCI types, compression types, digest library.
- **Integration role:** Used across parsing, verification, conversion, and layer-reuse decisions.
- **Risks:** MIME detection is heuristic (especially schemaVersion 2 without explicit `mediaType`); unknown server MIME types normalize to schema1-signed by design; compression support matrix is intentionally narrow.
- **Study notes:** Review downstream assumptions that treat `GuessMIMEType` as authoritative versus best-effort.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/manifest/oci_index.go`
- **Purpose:** OCI index implementation of `List` with instance selection, edit operations, conversion to/from schema2 list, and deep cloning.
- **Important symbols/config:** `OCI1IndexPublic`, `OCI1Index`, `OCI1InstanceAnnotationCompressionZSTD`, `chooseInstance`, `editInstances`, `OCI1IndexPublicFromManifest`.
- **Dependencies:** `bytes`, `encoding/json`, `fmt`, `maps`, `math`, `runtime`, `slices`, OCI spec types, internal platform matcher, compression types, system context.
- **Integration role:** Primary OCI multi-arch/index path; interoperates with Docker schema2 list via conversion helpers.
- **Risks:** Annotation/compression synchronization is partial (`FIXME` notes stale zstd annotation scenarios); sorting prefers non-zstd first unless selection logic opts otherwise; platform-less entries fallback in conversion uses runtime OS/arch.
- **Study notes:** Check callers of `ChooseInstanceByCompression` for expected zstd/gzip preference semantics and confirm annotation write policy with `cannotModifyManifest`.



