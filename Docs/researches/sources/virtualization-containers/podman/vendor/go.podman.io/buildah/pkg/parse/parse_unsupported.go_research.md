# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/parse/parse_unsupported.go

Source group: `group-035588-7924b63bc408`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/parse/parse.go`

- **Purpose**: Central CLI parsing/validation layer for Buildah-facing options (build flags, auth/system context, namespace/idmap, platform, secrets/ssh, SBOM, confidential workload, ignore files, devices syntax). It normalizes user input into `define.*` structs and rejects invalid flag combinations early.
- **Important symbols/configuration**:
  - Constants: `SeccompDefaultPath`, `SeccompOverridePath`, mount type constants (`bind`, `tmpfs`, `cache`), `BuildahCacheDir`.
  - Core entrypoints: `CommonBuildOptionsFromFlagSet`, `SystemContextFromFlagSet`, `PullPolicyFromFlagSet`, `PlatformsFromOptions`, `IDMappingOptionsFromFlagSet`, `NamespaceOptionsFromFlagSet`.
  - Parsers/validators: `GetAdditionalBuildContext`, `GetBuildOutput`, `GetConfidentialWorkloadOptions`, `SBOMScanOptionsFromFlagSet`, `Secrets`, `SSH`, `ContainerIgnoreFile`, `Device`, `Platform`, `AuthConfig`.
  - Security parsing: `parseSecurityOpts` (`label`, `apparmor`, `seccomp`, `mask`, `unmask`, `no-new-privileges`) and seccomp path fallback logic.
- **Dependencies**:
  - Internal Buildah packages: `define`, `internal/parsevolume`, `internal/sbom`, `internal/tmpdir`, `pkg/sshagent`.
  - Podman/common/image libs: `go.podman.io/common/pkg/config|parse|auth`, `go.podman.io/image/v5/types|reference`, `storage` idmap/unshare utilities.
  - External libs: `cobra/pflag`, `docker/go-units`, `containerd/platforms`, `opencontainers runtime-spec`, SELinux, ignore parser (`openshift/imagebuilder`), secure path join.
- **Integration role**: Acts as the adapter between CLI flags and runtime/build engine configs. Downstream code can consume typed options without re-validating every string flag; this file is effectively a policy gate for allowed combinations.
- **Risks/edge cases**:
  - Complex flag conflict rules (`--dns=none`, `--pull*`, `--platform` vs `--os/--arch/--variant`, userns host+idmap) are easy regression points.
  - Some parsing is permissive/heuristic (e.g., secret type auto-detection via env lookup; `Device` accepts several shorthand forms).
  - Interactive credential input (`AuthConfig`) can block in non-TTY automation if username/password omitted.
  - Security option parsing includes glob expansion for `unmask`; behavior depends on host filesystem state.
- **Study notes**:
  - Follow data flow from `*FromFlagSet` functions into `define.CommonBuildOptions`, `types.SystemContext`, `define.IDMappingOptions`, `define.NamespaceOptions`.
  - Compare `Platform()`/`PlatformsFromOptions()` behavior with callers expecting single vs multi-platform semantics.
  - Track deprecated APIs (`GetBuildOutput`, `ContainerIgnoreFile`, `PlatformFromOptions`) before relying on them in new code.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/parse/parse_unix.go`

- **Purpose**: Unix-specific expansion of `--device` into concrete container device entries, including symlink resolution and directory fan-out.
- **Important symbols/configuration**:
  - `DeviceFromPath(device string) (define.ContainerDevices, error)`.
  - Uses base parser `Device()` from `parse.go` for `src:dst:mode`.
  - If `src` is a directory, enumerates all device nodes and remaps each under `dst`.
- **Dependencies**:
  - `github.com/moby/sys/devices` for device discovery and metadata.
  - `opencontainers/cgroups/devices/config` for permissions type.
  - `os`/`filepath` for symlink and stat handling.
- **Integration role**: Bridges user device syntax to OCI/cgroup-ready device objects (`define.BuildahDevice`) consumed by runtime setup.
- **Risks/edge cases**:
  - Symlink targets are followed; path resolution outcome can differ from caller expectations.
  - Directory source may expand to many devices, increasing privilege surface.
  - Permission string validity depends on `Device()` checks; invalid modes fail early.
- **Study notes**:
  - Inspect downstream consumer of `define.ContainerDevices` to confirm how `Source`/`Destination` fields are enforced.
  - Verify behavior when `dst` is non-directory-like but `src` is directory (path-join still occurs).

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/parse/parse_unsupported.go`

- **Purpose**: Non-Linux/non-Darwin fallback implementation guarded by build tags.
- **Important symbols/configuration**:
  - `DeviceFromPath` always returns `"devices not supported"`.
  - `getDefaultProcessLimits()` returns empty list.
- **Dependencies**: Minimal (`errors`, `define`).
- **Integration role**: Keeps package buildable on unsupported platforms while explicitly disabling device mapping features.
- **Risks/edge cases**:
  - Feature parity gaps across platforms are compile-time, not runtime negotiated; callers must handle returned errors.
- **Study notes**:
  - Check call sites for graceful degradation when `DeviceFromPath` is unsupported.

