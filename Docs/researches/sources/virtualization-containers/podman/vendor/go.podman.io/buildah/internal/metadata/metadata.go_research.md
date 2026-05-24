# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/metadata/metadata.go

Source group: `group-035568-0542db59c13e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/metadata/metadata.go`

### Purpose
`Build(...)` assembles a metadata map for an image that was either newly committed or reused from cache. It conditionally includes digest/descriptor fields only when basic validity checks pass.

### Important symbols and configuration
- `Build(imageConfigDigest digest.Digest, descriptor v1.Descriptor) (map[string]any, error)`
  - Returns `map[string]any` plus `error` (currently always `nil`).
- Metadata keys come from `go.podman.io/buildah/docker`:
  - `docker.ExporterImageConfigDigestKey`
  - `docker.ExporterImageDescriptorKey`
  - `docker.ExporterImageDigestKey`
- Validation rules:
  - Config digest included only if `imageConfigDigest.Validate() == nil`.
  - Full descriptor included only if:
    - `descriptor.MediaType != ""`
    - `descriptor.Digest.Validate() == nil`
    - `descriptor.Size > 0`
  - Image digest key included if `descriptor.Digest.Validate() == nil`.

### Dependencies
- `github.com/opencontainers/go-digest`: digest type + `Validate()`.
- `github.com/opencontainers/image-spec/specs-go/v1`: OCI `Descriptor`.
- Internal Buildah `docker` package for canonical exporter metadata key names.

### Integration role
This acts as a small normalization/guard layer before exporter metadata is emitted/consumed elsewhere. It ensures downstream code gets only syntactically valid digest data and avoids attaching incomplete descriptors.

### Risks / edge cases
- Function signature includes `error` but never returns non-`nil`; callers may assume richer error behavior that does not exist.
- Partial metadata is possible (e.g., digest present without descriptor), so consumers must handle missing keys safely.
- `descriptor.Size > 0` rejects zero-sized descriptors; if a workflow legitimately expects zero-size artifacts, descriptor metadata will be omitted.
- Uses `map[string]any`, so type assertions are deferred to downstream consumers.

### Study notes
- The logic intentionally distinguishes between:
  - “valid digest only” vs
  - “valid full descriptor”.
- Key naming is centralized in `docker` constants, reducing string drift across exporter/importer paths.
- Good follow-up: inspect consumers of these three keys to confirm assumptions about optional presence and value types.

