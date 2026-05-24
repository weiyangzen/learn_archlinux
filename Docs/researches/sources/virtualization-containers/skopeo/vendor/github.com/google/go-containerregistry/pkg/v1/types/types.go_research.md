# Research: sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/v1/types/types.go

Source group: `group-037311-6fe9c9b7bd83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/v1/types/types.go`

### Purpose
Defines canonical container image media-type constants (OCI + Docker) and helper predicates on `MediaType` to classify artifacts (manifest/index/config/layer), schema version, and layer distributability.

### Important symbols / configuration
- `type MediaType string`
  - Strongly-typed wrapper over MIME strings used across registry/image code.
- Constants:
  - OCI: `OCIImageIndex`, `OCIManifestSchema1`, `OCIConfigJSON`, layer variants including zstd and nondistributable forms.
  - Docker: `DockerManifestSchema1`, `DockerManifestSchema2`, `DockerManifestList`, layer/config/plugin/foreign layer variants.
  - Vendor prefixes: `OCIVendorPrefix`, `DockerVendorPrefix`.
- Methods on `MediaType`:
  - `IsDistributable()` -> false for foreign/nondistributable layer types.
  - `IsImage()` -> true for OCI manifest and Docker schema2 manifest.
  - `IsIndex()` -> true for OCI index and Docker manifest list.
  - `IsConfig()` -> true for OCI/Docker config JSON types.
  - `IsSchema1()` -> true for Docker schema1 (+ signed).
  - `IsLayer()` -> true for known Docker/OCI layer types.

### Dependencies
- No imports; pure type/constants/switch logic.
- Spec linkage is by string values (OCI and Docker media-type contracts), not by runtime dependency.

### Integration role
- Acts as a shared vocabulary and classifier utility for higher-level manifest parsing, validation, dispatch, and transport/publishing policy decisions.
- `IsDistributable()` likely gates push/copy behavior for restricted layers.

### Risks / edge cases
- Closed-world matching: unknown or newly introduced media types default to `false` for most classifiers (except distributable defaults to `true`).
- `IsDistributable()` default `true` may be optimistic for future restricted formats unless constants/matching are updated.
- Misclassification risk if upstream spec strings evolve and vendored copy lags.

### Study notes
- This file encodes protocol-level compatibility assumptions; changes here ripple into manifest handling behavior.
- For audits, compare these constants/methods against current OCI image-spec and Docker distribution media types to detect drift.

