# Research: sources/virtualization-containers/moby/daemon/internal/runconfig/fixtures/windows/container_config_1_24.json

Source group: `group-032491-f86c786b8f32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/runconfig/fixtures/windows/container_config_1_24.json`

### Purpose
Static fixture representing a Docker Engine container create/run configuration for **Windows** in an API-`1.24`-era shape. It is most likely used by `runconfig` tests to verify parsing/normalization/compat behavior of JSON input into daemon config structs.

### Important Symbols / Configuration
- Top-level container config fields: `Cmd`, `Entrypoint`, `Env`, `Image`, `Labels`, `Volumes`, `ExposedPorts`, stdio flags (`Attach*`, `OpenStdin`, `StdinOnce`, `Tty`).
- `HostConfig` coverage is broad and intentional:
  - Resource controls: `CpuShares`, `CpusetCpus`, `Memory`, `PidsLimit`, blkio fields, IO max fields.
  - Security/runtime toggles: `Privileged`, `ReadonlyRootfs`, `OomKillDisable`, `SecurityOpt`, `UsernsMode`, `CapAdd`, `CapDrop`.
  - Networking: `NetworkMode`, `Dns`, `Links`, `PortBindings`.
  - Storage/mounts: `Binds`, `VolumesFrom`, `VolumeDriver`, `ShmSize`.
  - Restart/logging: `RestartPolicy`, `LogConfig`.
- `NetworkingConfig.EndpointsConfig` present but empty, useful for schema completeness tests.
- Includes nulls/empty strings/zeros extensively, which is useful for default-handling and backward-compat tests.

### Dependencies
- Depends on Docker/Moby JSON-to-struct decoding for container config objects (`Config`, `HostConfig`, `NetworkingConfig` domains).
- Depends on runconfig validation behavior for Windows-specific and cross-platform fields.
- Implicit dependency on API version compatibility expectations around `1.24` field set.

### Integration Role
- Acts as a regression/fixture input in daemon `runconfig` internals.
- Ensures handling of mixed realistic values (ports, binds, labels) plus edge defaults (`null`, `0`, empty collections).
- Helps detect breakage when struct fields, validation rules, or defaulting logic change.

### Risks / Edge Cases
- Contains Linux-leaning fields (`CapAdd/CapDrop`, some cgroup/blkio knobs) in a Windows fixture; behavior may differ by platform and could mask or expose validation drift.
- Very small `Memory` (`4194304`) and explicit CPU pinning (`CpusetCpus: "0,1"`) may be invalid in some environments if reused outside controlled tests.
- Uses deprecated/legacy concepts (`Links`, API-1.24 schema shape), so modern code paths may diverge.
- Empty/`null` dual usage is sensitive: decoder/defaulting changes can alter expected test outcomes.

### Study Notes
- Compare this fixture against neighboring Linux and newer-version fixtures to see which fields are version- or platform-gated.
- Track how tests assert on `null` vs omitted fields; that often reveals daemon defaulting contracts.
- Follow call chain from fixture load to validation to understand where compatibility normalization happens (decode vs validate vs host-specific adjustment).

