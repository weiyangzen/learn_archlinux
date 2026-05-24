# Research: sources/virtualization-containers/podman/pkg/machine/ignition/ignition_windows.go

Source group: `group-034744-394d79a006b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/machine/ignition/ignition.go`

- **Purpose**: Core builder for Podman machine Ignition config (v3.2.0), including users, storage files/dirs/links, systemd units, timezone link, and optional first-boot playbook execution.
- **Important symbols/configuration**:
  - `DynamicIgnition`: input state (`Name`, `Key`, `UID`, `VMType`, `Rootful`, `Swap`, etc.) plus resulting `Cfg`.
  - `GenerateIgnitionConfig()`: main assembly path for `Config{Ignition,Passwd,Storage,Systemd}`.
  - `getUsers()`: provisions requested user + root SSH keys; removes default `core` user when custom user chosen.
  - `getDirs()/getFiles()/getLinks()`: generate filesystem payload (`containers.conf`, `subuid/subgid`, marker file `/etc/podman-machine`, docker socket tmpfiles config, optional zram config, symlinks).
  - `GetPodmanDockerTmpConfig()`: maps `/run/docker.sock` -> podman socket (rootful/rootless aware).
  - `IgnitionBuilder`: mutator wrapper (`WithUnit`, `WithFile`, `Build`, `BuildWithIgnitionFile`, `AddPlaybook`).
  - `DefaultReadyUnitFile()`: base systemd unit template used by ready-unit generation.
- **Dependencies**:
  - Stdlib: `encoding/json`, `os`, `fmt`, `net/url`, `path`, `runtime`.
  - External: `logrus`, `define.VMType`, `systemd/parser`.
  - Schema types from local `ignition_schema.go`.
- **Integration role**:
  - Produces final ignition JSON written to `WritePath` for machine provisioning.
  - Encodes platform/provider semantics into guest bootstrap state (user identity, socket compat, service enablement, rosetta activation, timezone behavior).
  - Exposes extension hooks (`WithUnit`, `WithFile`, `AddPlaybook`) for higher-level machine workflows.
- **Risks / edge cases**:
  - `Node` requires `group`/`user` in schema but some file entries omit explicit user/group (`PodmanDockerTmpConfPath`, zram), relying on zero-value serialization behavior.
  - `BuildWithIgnitionFile` bypasses generated config validation/merging.
  - `AddPlaybook` assumes `ansible-playbook` exists in guest image.
  - Timezone resolution can return empty and silently fall back to UTC (logged only).
  - SubUID collision logic only adjusts starting offset; assumes simple overlap model.
- **Study notes**:
  - Pay attention to `path.Join` (not `filepath.Join`) for Linux guest symlink correctness even when host is Windows.
  - Rosetta unit is gated by `VMType==AppleHvVirt` and `runtime.GOARCH=="arm64"` (host build arch gate).
  - Data is embedded via `data:,` URL (`EncodeDataURLPtr`) rather than remote fetches.

## `sources/virtualization-containers/podman/pkg/machine/ignition/ignition_darwin.go`

- **Purpose**: Darwin-specific timezone detection for ignition timezone linking.
- **Important symbols/configuration**:
  - `getLocalTimeZone()`: reads `/etc/localtime` symlink, strips `/var/db/timezone/zoneinfo` prefix.
- **Dependencies**: `os.Readlink`, `strings.TrimPrefix`.
- **Integration role**: Called when `TimeZone=="local"` in `GenerateIgnitionConfig()`.
- **Risks / edge cases**:
  - Depends on expected macOS symlink layout; unusual setups may produce unexpected trimmed output.
- **Study notes**:
  - Returns error on unreadable symlink; upstream caller wraps as provisioning error unless `TZ` env is set.

## `sources/virtualization-containers/podman/pkg/machine/ignition/ignition_freebsd.go`

- **Purpose**: FreeBSD stub for local timezone detection.
- **Important symbols/configuration**:
  - `getLocalTimeZone()` always returns `""`, `nil`.
- **Dependencies**: none.
- **Integration role**: Forces UTC fallback path when `TimeZone=="local"` on FreeBSD builds.
- **Risks / edge cases**:
  - No host-local timezone propagation by design.
- **Study notes**:
  - Behavior mirrors Windows stub; keeps build portability without implementing OS-specific lookup.

## `sources/virtualization-containers/podman/pkg/machine/ignition/ignition_linux.go`

- **Purpose**: Linux-specific local timezone extraction.
- **Important symbols/configuration**:
  - `getLocalTimeZone()`: resolves `/etc/localtime` symlink, trims `TZDIR` (or `/usr/share/zoneinfo`) prefix.
  - Handles `os.ErrNotExist` by returning empty timezone (caller defaults to UTC).
- **Dependencies**: `filepath.EvalSymlinks`, `errors.Is`, env `TZDIR`, `strings.TrimPrefix`.
- **Integration role**: Supplies timezone identifier used to create `/etc/localtime` link in guest ignition.
- **Risks / edge cases**:
  - If resolved path is outside `TZDIR`, trim may not reduce path meaningfully.
  - Symlink resolution errors other than not-exist are fatal upstream.
- **Study notes**:
  - Explicitly aligns with glibc `TZDIR` behavior; useful when hosts use nonstandard zoneinfo roots.

## `sources/virtualization-containers/podman/pkg/machine/ignition/ignition_schema.go`

- **Purpose**: Local copy of Ignition v3.2 schema types to avoid importing full upstream API.
- **Important symbols/configuration**:
  - Root `Config` with `Ignition`, `Passwd`, `Storage`, `Systemd`.
  - Rich typed model for files, links, users/groups, units, resources, partitions, etc.
  - JSON tags with `omitempty` reflect final serialized shape.
- **Dependencies**: none (pure type definitions).
- **Integration role**:
  - Structural contract for `ignition.go` config construction and JSON marshaling.
  - Encodes required/optional fields and field names expected by Ignition consumer.
- **Risks / edge cases**:
  - Vendored schema drift risk if upstream Ignition changes and local copy is not updated.
  - Some fields are non-pointer/non-omitempty composites (e.g., nested structs), which may serialize zero-values unless carefully populated.
- **Study notes**:
  - Comment indicates generated origin; treat as schema artifact, not hand-edited business logic.

## `sources/virtualization-containers/podman/pkg/machine/ignition/ignition_windows.go`

- **Purpose**: Windows stub for local timezone detection.
- **Important symbols/configuration**:
  - `getLocalTimeZone()` returns `""`, `nil`.
- **Dependencies**: none.
- **Integration role**: Causes UTC fallback when `TimeZone=="local"` on Windows builds.
- **Risks / edge cases**:
  - No timezone propagation from Windows host.
- **Study notes**:
  - Keeps cross-platform compile path simple; behavior intentionally minimal.

## `sources/virtualization-containers/podman/pkg/machine/ignition/ready.go`

- **Purpose**: Generates provider-specific `ready.service` unit content to signal host when guest boot is complete.
- **Important symbols/configuration**:
  - `ReadyUnitOpts{Port}`: required for Hyper-V signaling.
  - `CreateReadyUnitFile(provider, opts)`: switches on `define.VMType` and injects provider-specific `Requires/After/ExecStart`.
  - Uses `DefaultReadyUnitFile()` baseline from `ignition.go`.
- **Dependencies**:
  - `define.VMType` enum.
  - `fmt`, `errors`.
  - Runtime commands in unit content rely on `/usr/bin/echo` and `socat`.
- **Integration role**:
  - Produces unit text consumed by ignition/systemd setup so host orchestration can detect readiness over virtio/vsock channel.
- **Risks / edge cases**:
  - Hyper-V path hard-fails without nonzero port.
  - WSL explicitly returns empty (no ignition path).
  - Any missing guest dependencies (`socat`, device nodes) can break readiness signaling.
- **Study notes**:
  - Distinct transports: QEMU uses virtio port write; AppleHV/LibKrun and Hyper-V use vsock connect with different device/ordering requirements.

