# Research: sources/virtualization-containers/podman/pkg/inspect/inspect.go

Source group: `group-034718-cac71d56ab5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/inspect/inspect.go`

### Purpose
Defines the core data structures used to represent Podman image inspect output (`ImageData`) and image root filesystem metadata (`RootFS`), including JSON field mappings for API/CLI serialization.

### Important symbols / configuration
- `type ImageData struct`
  - Main inspect payload for images.
  - Uses Docker-compatible JSON keys like `Id`, `RepoTags`, `Os`, `Healthcheck`.
  - Mixes runtime metadata (`GraphDriver`, `RootFS`, `Size`) with OCI image config/history (`Config`, `History`, `Architecture`, `Author`).
  - Many pointer fields (`*time.Time`, `*v1.ImageConfig`, `*define.DriverData`, `*RootFS`, `*manifest.Schema2HealthConfig`) indicate optional/missing data handling.
- `type RootFS struct`
  - Minimal rootfs representation: storage type + ordered layer digests.

### Dependencies
- `github.com/opencontainers/go-digest`: strong typed digest values for image/layer identity.
- `github.com/opencontainers/image-spec/specs-go/v1`: OCI image config and history models.
- `go.podman.io/image/v5/manifest`: schema2 healthcheck struct.
- `go.podman.io/podman/v6/libpod/define`: graph driver data structure.
- Standard `time` package for creation timestamp.

### Integration role
- Acts as a boundary/DTO package for inspect responses.
- Bridges Podman internals (`define.DriverData`) and OCI/distribution concepts (`digest`, `v1.ImageConfig`, manifest healthcheck) into a single externally serialized object.

### Risks / caveats
- JSON contract sensitivity: field names/casing are compatibility-critical.
- Pointer-heavy fields require nil-safe consumers.
- `Healthcheck` uses `omitempty`; absence vs explicit empty config may matter to callers.
- `ManifestType` is plain string (not enum), so validation likely happens elsewhere.
- `Size` and `VirtualSize` coexist; callers may misinterpret semantics if undocumented upstream.

### Study notes
- Compare this struct with Docker `image inspect` output for parity expectations.
- Trace where `ImageData` is populated to understand authoritative source of each field (storage, manifest, config blob, runtime driver).
- Verify how `NamesHistory`, `Annotations`, and `RepoDigests` are filled across local vs remote images.

