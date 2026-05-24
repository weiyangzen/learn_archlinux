# Research: sources/virtualization-containers/podman/pkg/machine/applehv/machine.go

Source group: `group-034733-f60f23347a91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/machine/applehv/config.go`
**Purpose**
- Defines AppleHV-specific constants shared in this package.

**Important symbols / configuration**
- `localhostURI = "http://localhost"`: base used to build local control endpoint URLs.
- `ignitionSocketName = "ignition.sock"`: socket naming constant (declared here; not used in provided snippets).

**Dependencies**
- No imports; pure constant definition file.
- Guarded by `//go:build darwin`, so only compiled on macOS.

**Integration role**
- Provides stable string constants consumed by VM setup/start paths (e.g., endpoint assembly in `CreateVM`).

**Risks**
- Hardcoded localhost scheme/host can constrain flexibility (no remote endpoint support).
- Unused constants can drift from actual runtime naming if references move elsewhere.

**Study notes**
- Trace all package references of `ignitionSocketName` and `localhostURI` to verify they remain authoritative and in sync with runtime components.

---

### `sources/virtualization-containers/podman/pkg/machine/applehv/machine.go`
**Purpose**
- Implements a small operational subset of AppleHV backend lifecycle methods: remove, state, stop.

**Important symbols / behavior**
- `Remove(...)`: returns no-op cleanup (`[]string{}`, closure returning `nil`).
- `State(...)`: delegates to `mc.AppleHypervisor.Vfkit.State()`.
- `StopVM(...)`: delegates to `mc.AppleHypervisor.Vfkit.Stop(false, true)`.

**Dependencies**
- `define.Status` for VM state typing.
- `vmconfigs.MachineConfig` and nested `AppleHypervisor.Vfkit` helper.

**Integration role**
- Acts as backend adapter layer exposing provider-agnostic machine interface while deferring actual VM control to vfkit helper methods.

**Risks**
- `Remove` is intentionally stubbed; if higher layers expect real artifact cleanup, stale resources may persist.
- Assumes `mc.AppleHypervisor`/`Vfkit` initialized; nil safety depends on callers.

**Study notes**
- Confirm where real machine/artifact cleanup is performed for AppleHV, since `Remove` here is no-op.
- Review vfkit helper semantics for `Stop(false, true)` to understand shutdown guarantees.

---

### `sources/virtualization-containers/podman/pkg/machine/applehv/stubber.go`
**Purpose**
- Core Apple Hypervisor backend “stubber” implementation for machine create/start/network/metadata behaviors on macOS.

**Important symbols / configuration**
- `AppleHVStubber` embeds `vmconfigs.AppleHVConfig`.
- `vfkitCommand = "vfkit"`: executable name passed into start routine.
- Capability flags:
  - `UserModeNetworkEnabled() -> true`
  - `UseProviderNetworkSetup() -> false`
  - `RequireExclusiveActive() -> true`
  - `MountType() -> vmconfigs.VirtIOFS`
  - `VMType() -> define.AppleHvVirt`
- `CreateVM(...)`:
  - Initializes `mc.AppleHypervisor` and vfkit helper.
  - Creates EFI bootloader path under machine data dir.
  - Builds vfkit VM config from CPU/memory.
  - Allocates random local port and sets `Vfkit.Endpoint = http://localhost:<port>`.
  - Converts mounts to virtiofs and injects systemd units via ignition builder.
  - Reads global config (`config.Default()`), applies Rosetta policy (forces `false` on non-`arm64`).
  - Resizes disk via `apple.ResizeDisk`.
- `StartVM(...)`:
  - Validates bootloader exists.
  - Re-reads global config and reconciles Rosetta setting on `arm64`.
  - Starts generic Apple VM via `apple.StartGenericAppleVM(...)`.
- Networking:
  - `StartNetworking` delegates to `apple.StartGenericNetworking`.
  - `StopHostNetworking`/`PostStartNetworking` are no-ops.
- Provider attrs:
  - `SetProviderAttrs` obtains live state then delegates to `apple.SetProviderAttrs`.
- Several methods are intentionally no-op/stubbed (`Exists`, `MountVolumesToVM`, `RemoveAndCleanMachines`, `UpdateSSHPort`, `PrepareIgnition`).

**Dependencies**
- External:
  - `github.com/crc-org/vfkit/pkg/config` (VM/bootloader config objects).
  - `github.com/containers/gvisor-tap-vsock/pkg/types` (gvproxy command type).
- Podman internals:
  - `machine`, `machine/apple`, `machine/apple/vfkit`, `machine/define`, `machine/ignition`, `machine/vmconfigs`.
  - `go.podman.io/common/pkg/config` (global machine settings).
  - `go.podman.io/podman/v6/utils` (random port allocation).
- `runtime` and `strconv` from stdlib.

**Integration role**
- Bridges generic machine orchestration to Apple-specific implementation and vfkit runtime.
- Central point where machine config, mount/ignition generation, networking startup, Rosetta behavior, and VM startup are wired together.

**Risks**
- Extensive no-op methods may hide missing lifecycle behaviors if assumptions in upper layers change.
- Random port selection can race with other processes between allocation and bind/use.
- Rosetta is read from global config in both create/start; runtime toggles may mutate machine behavior unexpectedly.
- Direct dereference chains (`mc.AppleHypervisor.Vfkit...`) depend on prior initialization order.
- Endpoint is fixed to localhost HTTP; transport security/auth assumptions rely on local-only exposure.

**Study notes**
- Verify interface contracts for stubbed methods to ensure no required side effects are omitted.
- Compare Rosetta handling between persisted machine config and global config precedence.
- Trace `apple.StartGenericAppleVM` and `apple.StartGenericNetworking` for process lifecycle/cleanup responsibilities.
- Inspect how/where ignition socket naming (`ignition.sock`) is consumed across Apple backend paths.

