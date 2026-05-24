# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/docker-image-spec/specs-go/v1/image.go

Source group: `group-037337-a03254fa9178`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/moby/docker-image-spec/specs-go/v1/image.go`

### Purpose
Defines Docker-specific extensions around OCI image metadata types. It embeds OCI spec structs and adds fields needed for Docker image config compatibility (notably `Healthcheck`, `OnBuild`, `Shell`).

### Important symbols / configuration
- `DockerOCIImageMediaType`
  - Constant: `application/vnd.docker.container.image.v1+json`.
  - Signals Docker-flavored OCI image JSON media type.
- `DockerOCIImage`
  - Embeds `ocispec.Image`.
  - Shadows `ocispec.Image.Config` with Docker-aware `Config DockerOCIImageConfig`.
- `DockerOCIImageConfig`
  - Embeds `ocispec.ImageConfig`.
  - Adds `DockerOCIImageConfigExt`.
- `DockerOCIImageConfigExt`
  - `Healthcheck *HealthcheckConfig`
  - `OnBuild []string`
  - `Shell []string`
- `HealthcheckConfig`
  - `Test []string` supports inherit/disable/exec/shell forms (`{}`, `{"NONE"}`, `{"CMD"...}`, `{"CMD-SHELL"...}`).
  - Timing fields as `time.Duration` in nanoseconds: `Interval`, `Timeout`, `StartPeriod`, `StartInterval`.
  - `Retries int`.
  - Zero-values generally mean “inherit”.

### Dependencies
- Standard library: `time` for duration fields.
- External:
  - `github.com/opencontainers/image-spec/specs-go/v1` as `ocispec`.
- Struct embedding ties this file tightly to OCI type definitions and JSON schema behavior.

### Integration role
- Vendor bridge type layer: lets Docker-oriented components read/write image metadata while still reusing OCI base structs.
- Likely used during image inspect/manifest/config serialization paths where Docker-specific config keys must be preserved.

### Risks / edge cases
- Config shadowing (`DockerOCIImage.Config` vs embedded `ocispec.Image.Config`) can confuse consumers if they expect only OCI fields.
- `time.Duration` JSON encoding as integer nanoseconds may cause interoperability bugs if downstream expects different duration formats.
- Zero-value inheritance semantics require callers to distinguish “unset/inherit” from explicit values.
- `Healthcheck.Test` sentinel command forms (`NONE`, `CMD`, `CMD-SHELL`) are protocol-sensitive; invalid values may silently propagate.

### Study notes
- Track where this media type constant is matched/registered to understand dispatch behavior.
- Verify encode/decode compatibility with both Docker and OCI tooling, especially around duration and omitted fields.
- Compare with upstream OCI `ImageConfig` to map exactly what is Docker-only in this extension.

