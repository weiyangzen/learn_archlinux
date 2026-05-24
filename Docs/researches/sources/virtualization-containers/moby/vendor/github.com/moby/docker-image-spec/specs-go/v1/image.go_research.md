# Research: sources/virtualization-containers/moby/vendor/github.com/moby/docker-image-spec/specs-go/v1/image.go

Source group: `group-033716-6cc86a214b1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/docker-image-spec/specs-go/v1/image.go`

### Purpose
Defines Docker-specific image metadata types on top of OCI image-spec structs. It keeps OCI compatibility while adding Docker-only config fields (notably healthcheck/onbuild/shell) used in image config JSON.

### Important symbols and configuration
- `DockerOCIImageMediaType`  
  - Constant: `application/vnd.docker.container.image.v1+json`  
  - Identifies Docker’s OCI-compatible image JSON media type.
- `DockerOCIImage`  
  - Embeds `ocispec.Image` and **shadows** `Config` with `DockerOCIImageConfig`.
- `DockerOCIImageConfig`  
  - Embeds `ocispec.ImageConfig` plus `DockerOCIImageConfigExt`.
- `DockerOCIImageConfigExt`  
  - `Healthcheck *HealthcheckConfig`
  - `OnBuild []string`
  - `Shell []string`
- `HealthcheckConfig`  
  - `Test []string` with special semantics:
    - empty `{}` => inherit
    - `{"NONE"}` => disable
    - `{"CMD", ...}` => exec form
    - `{"CMD-SHELL", ...}` => shell form
  - timing fields (`Interval`, `Timeout`, `StartPeriod`, `StartInterval`) are `time.Duration` serialized as integer nanoseconds.
  - `Retries int`; zero means inherit.
- JSON tags are mostly `json:",omitempty"` (field-name inference from Go identifiers).

### Dependencies
- Standard library: `time`
- External: `github.com/opencontainers/image-spec/specs-go/v1` as `ocispec`
- This file is a thin extension layer over OCI types, so behavior/compatibility depends on `ocispec` struct layouts and JSON semantics.

### Integration role
- Acts as adapter types for codepaths that must read/write Docker-flavored image configs while still leveraging OCI base structures.
- Useful in builders, registries, and runtime metadata handling where Docker image config fields are expected.
- Vendored location indicates upstream dependency lock-in for Moby’s internal compatibility surface.

### Risks / sharp edges
- **Field shadowing** (`DockerOCIImage.Config` vs embedded `ocispec.Image.Config`) can confuse maintainers and serializers if not handled intentionally.
- `time.Duration` JSON as nanoseconds can be surprising for non-Go consumers expecting human-readable durations.
- `omitempty` + zero-value inheritance semantics are subtle; accidental zero values can change meaning (inherit vs explicit set).
- `HealthcheckConfig.Test` has sentinel string protocol (`NONE`, `CMD`, `CMD-SHELL`) that is stringly-typed and easy to misuse.

### Study notes
- Compare with OCI `Image`/`ImageConfig` definitions to understand exactly what Docker adds vs inherits.
- Trace where `DockerOCIImageMediaType` is consumed to map content-negotiation and manifest handling.
- Audit serialization/deserialization callsites for assumptions around `Config` shadowing and healthcheck defaults.

