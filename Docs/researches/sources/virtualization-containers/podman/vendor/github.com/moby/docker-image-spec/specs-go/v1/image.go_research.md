# Research: sources/virtualization-containers/podman/vendor/github.com/moby/docker-image-spec/specs-go/v1/image.go

Source group: `group-035330-a1728aafa364`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/docker-image-spec/specs-go/v1/image.go`

### Purpose
Defines Docker-specific image metadata types layered on top of OCI image spec types, so Docker semantics (especially health checks, `ONBUILD`, shell behavior) can be represented while retaining OCI compatibility.

### Important symbols and configuration
- `const DockerOCIImageMediaType = "application/vnd.docker.container.image.v1+json"`
  - Declares Docker’s image JSON media type variant.
- `type DockerOCIImage struct`
  - Embeds `ocispec.Image`.
  - Shadows OCI `Config` with `DockerOCIImageConfig` (`json:"config,omitempty"`), enabling Docker extensions in config payload.
- `type DockerOCIImageConfig struct`
  - Embeds `ocispec.ImageConfig`.
  - Adds `DockerOCIImageConfigExt`.
- `type DockerOCIImageConfigExt struct`
  - `Healthcheck *HealthcheckConfig`
  - `OnBuild []string`
  - `Shell []string`
- `type HealthcheckConfig struct`
  - `Test []string` with documented modes: inherit (`{}`), disable (`{"NONE"}`), exec (`{"CMD", ...}`), shell (`{"CMD-SHELL", ...}`).
  - Timing fields: `Interval`, `Timeout`, `StartPeriod`, `StartInterval` (`time.Duration`, nanoseconds in JSON).
  - `Retries int`.
  - Zero values generally mean “inherit”.

### Dependencies
- Standard library: `time` (`time.Duration`).
- External: `github.com/opencontainers/image-spec/specs-go/v1` as `ocispec`.

### Integration role
- Acts as a compatibility bridge in image tooling (here vendored under Podman tree) where Docker image config fields must coexist with OCI base schema.
- Embedding + config shadowing allows consumers to parse/common-handle OCI fields while preserving Docker-specific behavior-critical metadata.

### Risks / edge cases
- `time.Duration` serialized as integer nanoseconds can be misinterpreted by components expecting other units/strings.
- “Zero means inherit” semantics can be confused with explicit disable/default, especially for retries/intervals.
- `Test` command encoding is mode-sensitive (`CMD` vs `CMD-SHELL`); malformed arrays can silently change runtime behavior.
- Shadowed `Config` field may cause subtle confusion in code paths assuming plain `ocispec.Image.Config`.

### Study notes
- Key pattern: composition via embedding + selective shadowing for extension without forking full OCI model.
- Focus on how healthcheck inheritance is encoded (empty vs `"NONE"` vs explicit command).
- When tracing runtime behavior, follow consumers that deserialize this type and map to engine healthcheck execution logic.

