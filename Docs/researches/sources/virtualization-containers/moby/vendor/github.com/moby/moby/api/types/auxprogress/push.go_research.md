# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/auxprogress/push.go

Source group: `group-033729-3d3de01d6c32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/auxprogress/push.go`

### Purpose
Defines two auxiliary push-status payload types in `package auxprogress` for API progress/error signaling during image push operations.

### Important symbols / configuration
- `ManifestPushedInsteadOfIndex`
  - `manifestPushedInsteadOfIndex` (`bool`, documented “Always true”): discriminator-like marker.
  - `originalIndex` (`ocispec.Descriptor`): descriptor for the intended multi-platform index.
  - `selectedManifest` (`ocispec.Descriptor`): descriptor for the manifest actually pushed.
- `ContentMissing`
  - `contentMissing` (`bool`, documented “Always true”): discriminator-like marker.
  - `desc` (`ocispec.Descriptor`): root descriptor that push attempted to upload but could not due to missing content.
- JSON field tags are explicit and part of wire compatibility.

### Dependencies
- `github.com/opencontainers/image-spec/specs-go/v1` as `ocispec`
  - Uses `ocispec.Descriptor` for OCI object references in API payloads.

### Integration role
- Acts as typed payloads likely emitted as “aux progress” metadata in push response streams.
- Provides machine-readable context for clients to distinguish:
  - partial push fallback (`index` → single `manifest`),
  - hard failure due to missing content.

### Risks / caveats
- Wire-format stability risk: changing struct field names/tags/types would break client parsing.
- “Always true” booleans rely on producer discipline; consumers should not assume validity without checking object shape.
- Descriptor integrity/meaning depends on upstream OCI semantics; invalid descriptors reduce troubleshooting value.

### Study notes
- Follow-up reading should locate where these structs are serialized and attached to push progress events.
- Check client-side handling to confirm these booleans are used as discriminators versus type-based decoding.
- Because this file is under `vendor/`, changes should be treated as upstream-synced surface, not ad hoc local API design.

