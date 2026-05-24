# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/docker-image-spec/specs-go/v1/image.go

Source group: `group-027742-3ae79859585e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/moby/docker-image-spec/specs-go/v1/image.go`

### Purpose
Defines Docker-specific image config types layered on top of OCI image-spec Go structs, mainly to represent Docker metadata (`HEALTHCHECK`, `ONBUILD`, shell behavior) while remaining OCI-compatible.

### Important symbols / configuration
- `const DockerOCIImageMediaType = "application/vnd.docker.container.image.v1+json"`
  - Docker image JSON media type identifier.
- `type DockerOCIImage struct`
  - Embeds `ocispec.Image`.
  - Replaces/shadows OCI `Config` with `Config DockerOCIImageConfig`.
- `type DockerOCIImageConfig struct`
  - Embeds `ocispec.ImageConfig` + Docker extension fields.
- `type DockerOCIImageConfigExt struct`
  - `Healthcheck *HealthcheckConfig`
  - `OnBuild []string`
  - `Shell []string`
- `type HealthcheckConfig struct`
  - `Test []string` supports inheritance/disable/exec/shell forms (`{}`, `{"NONE"}`, `{"CMD", ...}`, `{"CMD-SHELL", ...}`).
  - Timing fields: `Interval`, `Timeout`, `StartPeriod`, `StartInterval` (`time.Duration`, nanoseconds in JSON).
  - `Retries int`.
  - Zero values generally mean “inherit”.

### Dependencies
- Standard library: `time` (`time.Duration`).
- OCI spec types: `github.com/opencontainers/image-spec/specs-go/v1` imported as `ocispec`.

### Integration role
- Acts as a compatibility bridge in container tooling (here under Buildah vendor tree) where OCI image structures need Docker-specific config fields.
- Likely consumed during image metadata parse/serialize paths, especially when Docker media type manifests/configs are handled.

### Risks / gotchas
- Field shadowing (`DockerOCIImage.Config` vs embedded `ocispec.Image.Config`) can cause confusion in marshaling and code access.
- `omitempty` + zero-value semantics: zero durations/retries mean “inherit,” so explicit “0” cannot represent “set to zero” distinctly.
- `time.Duration` JSON is numeric nanoseconds; callers expecting strings (e.g., `"30s"`) would break.
- `Healthcheck.Test` semantics are sentinel-based; malformed values may pass type checks but be semantically invalid downstream.

### Study notes
- Compare with OCI `Image`/`ImageConfig` definitions to understand exactly what is extended vs replaced.
- Trace where this package is used in Buildah/vendor call sites to confirm marshal/unmarshal behavior for Docker media type paths.
- Validate how zero/default handling is interpreted by runtime/build components consuming these structs.

