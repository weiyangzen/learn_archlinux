# Research: sources/virtualization-containers/podman/pkg/machine/libkrun/stubber.go

Source group: `group-034745-b1172be56198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/machine/libkrun/stubber.go`

**Purpose**
- Darwin/arm64-only provider stubber for Podman machine using `libkrun`/`krunkit`.
- Implements provider lifecycle hooks (create, start/stop, state, networking integration) by composing shared Apple VM helpers and a `vfkit`-style VM config object.

**Important symbols and configuration**
- Build constraint: `//go:build darwin && arm64` (only compiled on Apple Silicon macOS).
- Constants:
- `krunkitBinary = "krunkit"`: executable used to launch VM.
- `localhostURI = "http://localhost"`: base for per-VM API endpoint.
- `LibKrunStubber` embeds `vmconfigs.AppleHVConfig`.
- `CreateVM(...)`:
- Initializes `mc.LibKrunHypervisor` and `KRun`.
- Creates EFI bootloader path: `.../efi-bl-<vmName>`.
- Creates VM with CPU/memory from `mc.Resources`.
- Allocates random localhost port and sets endpoint.
- Converts mounts to VirtIOFS and injects systemd/ignition units via `apple.GenerateSystemDFilesForVirtiofsMounts`.
- Resizes disk via `apple.ResizeDisk`.
- `StartVM(...)` validates bootloader, then calls `apple.StartGenericAppleVM(...)`.
- `State(...)` and `StopVM(...)` delegate directly to `mc.LibKrunHypervisor.KRun`.
- Provider traits:
- `MountType() -> VirtIOFS`
- `VMType() -> define.LibKrun`
- `UserModeNetworkEnabled() -> true`
- `UseProviderNetworkSetup() -> false`
- `RequireExclusiveActive() -> true`

**Dependencies**
- External:
- `github.com/crc-org/vfkit/pkg/config` for bootloader/VM definitions.
- `github.com/containers/gvisor-tap-vsock/pkg/types` for gvproxy command type.
- Internal Podman machine packages:
- `apple` helpers (networking, VM start, provider attrs, disk/mount ignition helpers).
- `vmconfigs`, `define`, `ignition`, `machine`, `utils`.

**Integration role**
- Acts as the `libkrun` backend adapter inside Podman machine provider framework.
- Reuses generic Apple networking/start logic rather than provider-specific networking.
- Keeps many hooks as no-op for unsupported/not-needed behaviors (`Exists`, `MountVolumesToVM`, `PostStartNetworking`, `StopHostNetworking`, `UpdateSSHPort`, `GetRosetta`, cleanup methods).

**Risks / edge cases**
- Heavy reliance on shared Apple helpers means behavior changes there affect libkrun backend.
- Endpoint uses random local port; possible runtime conflict/race despite random selection.
- Multiple lifecycle methods are no-op; if future features assume real cleanup or mount orchestration, drift/regressions are possible.
- `State`/`StopVM` assume `mc.LibKrunHypervisor.KRun` is initialized; misordered calls could panic elsewhere if config is incomplete.

**Study notes**
- Compare with AppleHV/VFKit stubbers to identify what is intentionally shared vs provider-specific.
- Trace `apple.StartGenericAppleVM` and `KRun.State()/Stop()` for process control and failure semantics.
- Validate how ignition units from `GenerateSystemDFilesForVirtiofsMounts` are consumed in first boot and whether mount updates require reprovisioning.

