# Research: sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/v1/types/types.go

Source group: `group-035273-aaf9aef8ead1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/v1/types/types.go`

**Purpose**
- Defines canonical container image/media MIME types for OCI and Docker within `go-containerregistry`.
- Provides lightweight classification helpers on `MediaType` to drive manifest/layer/config handling logic.

**Important symbols / configuration**
- `type MediaType string`: central enum-like type.
- OCI constants:
  - Manifest/index/config/layer variants, including zstd and non-distributable layer forms.
- Docker constants:
  - Schema1/schema2 manifests, manifest list, layer/config/plugin/foreign variants.
- Vendor prefixes:
  - `OCIVendorPrefix = "vnd.oci"`, `DockerVendorPrefix = "vnd.docker"`.
- Behavior helpers:
  - `IsDistributable()`: returns `false` only for `DockerForeignLayer`, `OCIRestrictedLayer`, `OCIUncompressedRestrictedLayer`.
  - `IsImage()`: true for `OCIManifestSchema1`, `DockerManifestSchema2`.
  - `IsIndex()`: true for `OCIImageIndex`, `DockerManifestList`.
  - `IsConfig()`: true for `OCIConfigJSON`, `DockerConfigJSON`.
  - `IsSchema1()`: true for Docker schema1 variants.
  - `IsLayer()`: true for known Docker/OCI layer media types.

**Dependencies**
- No external imports; pure type/constants/method logic.
- Spec linkage is implicit via media-type strings and OCI non-distributable-layer rule comment.

**Integration role**
- Acts as a shared compatibility contract across registry/image code paths:
  - Manifest parsing/dispatch.
  - Layer treatment (distribution decisions, layer-specific flows).
  - OCI vs Docker format branching.
- In vendored Podman context, this file is foundational metadata for higher-level pull/push/inspect operations that rely on media type detection.

**Risks / caveats**
- Classification is closed-list and exact-match:
  - Unknown/new media types fall through as `false` for most predicates.
  - `IsDistributable()` defaults to `true` for unknown types, which could be overly permissive if a new restricted type appears.
- Legacy schema handling remains present; callers must deliberately decide policy for schema1 acceptance.
- String constants must stay aligned with OCI/Docker specs; drift can cause subtle interop failures.

**Study notes**
- Verify call sites that depend on `IsImage` vs `IsIndex` to ensure no assumptions about exhaustive coverage.
- Track spec evolution (new compression/media types) and update constant/predicate sets accordingly.
- When debugging registry interop, check raw mediaType values first; helper methods rely on exact string equality.

