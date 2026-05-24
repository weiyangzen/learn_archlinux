# Research: sources/virtualization-containers/moby/daemon/internal/runconfig/fixtures/unix/container_config_1_24.json

Source group: `group-032490-f42b1148ad11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/internal/runconfig/fixtures/unix/container_config_1_24.json`

### Purpose
Static Unix fixture representing a Docker/Moby container create/run configuration shaped like API v1.24 input. It is likely used by `daemon/internal/runconfig` tests to validate parsing, normalization, and backward-compatible handling of mixed `Config` + `HostConfig` + networking fields.

### Important symbols / configuration surface
- Top-level container config:
  - Process/IO: `Entrypoint: ["bash"]`, `Cmd: ["date"]`, `Attach*`, `OpenStdin`, `StdinOnce`, `Tty`.
  - Image/runtime identity: `Image: "ubuntu"`, `User`, `WorkingDir`, `Hostname`, `Domainname`.
  - Metadata: `Labels` (`com.example.*`), `MacAddress`.
  - Volumes/ports declarations: `Volumes: {"/tmp":{}}`, `ExposedPorts: {"22/tcp":{}}`.
- Embedded `HostConfig`:
  - Mounting/linkage: `Binds`, `VolumesFrom`, `Links`.
  - Network publication: `NetworkMode: "bridge"`, `PortBindings` mapping `22/tcp -> 11022`.
  - Resource controls: `CpuShares`, `CpusetCpus`, `Memory`, block IO placeholders, `PidsLimit`, `KernelMemory`.
  - Security/isolation toggles: `CapAdd`, `CapDrop`, `Privileged`, `ReadonlyRootfs`, `SecurityOpt`, namespaces.
  - Lifecycle/logging: `AutoRemove`, `RestartPolicy`, `LogConfig`.
- `NetworkingConfig.EndpointsConfig` present but empty, important for schema completeness across API versions.

### Dependencies
- JSON schema expectations in Moby runconfig codepaths for API 1.24-era structs.
- Test harnesses that load fixtures from `fixtures/unix/`.
- Implicit dependency on Docker’s split config model (`Config`, `HostConfig`, `NetworkingConfig`) and string-encoded port keys (`"22/tcp"`).

### Integration role
Acts as a compatibility/regression fixture to ensure daemon-side runconfig logic handles:
- Legacy/default-valued fields (`0`, `""`, `null`, `[]`, `{}`) consistently.
- Coexistence of container settings and host runtime settings in one request payload.
- Network/port/volume combinations and capability/security flags during decode/validation.

### Risks / edge cases captured
- Distinguishing `null` vs empty collections (`ExtraHosts`, `Ulimits`, `EndpointsConfig`).
- Potentially conflicting or security-sensitive options (`CapAdd NET_ADMIN`, dropped `MKNOD`, bind mount `/tmp:/tmp`).
- Low memory limit (`4194304`) and cpuset constraints (`0,1`) may trigger platform-specific validation behavior.
- Deprecated/legacy fields may behave differently across daemon versions; fixture helps catch drift.

### Study notes
- Good reference for API v1.24 payload shape and default-like sentinel values.
- Useful to compare against newer fixtures to track field evolution/removals.
- When analyzing failures, inspect whether issue is decode-time (JSON->struct) or post-parse normalization/validation.

