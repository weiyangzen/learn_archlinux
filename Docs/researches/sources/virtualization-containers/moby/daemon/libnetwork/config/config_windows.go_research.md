# Research: sources/virtualization-containers/moby/daemon/libnetwork/config/config_windows.go

Source group: `group-032516-708507ce40c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/config/config.go`

**Purpose**
- Defines the core libnetwork controller configuration model (`Config`) and functional option pattern (`Option`, `New`, `Option*` setters).
- Centralizes runtime knobs for networking defaults, plugin integration, control-plane MTU, firewall mode, rootless mode, and userland proxy.

**Important symbols / configuration**
- `Config` fields:
  - Storage/runtime paths: `DataDir`, `ExecRoot`, `DatastoreBucket`.
  - Network defaults: `DefaultNetwork`, `DefaultDriver`, `DefaultAddressPool`.
  - Cluster/plugin integration: `ClusterProvider`, `PluginGetter`.
  - Runtime behavior: `NetworkControlPlaneMTU`, `FirewallBackend`, `Rootless`, `EnableUserlandProxy`, `UserlandProxyPath`.
  - State carry-over: `ActiveSandboxes`.
- Constants:
  - `warningThNetworkControlPlaneMTU = 1500`
  - `minimumNetworkControlPlaneMTU = 500`
- `New(opts ...Option)`:
  - Seeds `DatastoreBucket` with `datastore.DefaultBucket`.
  - Applies each non-nil option.
- `OptionNetworkControlPlaneMTU(exp int)`:
  - Warns when MTU < 1500.
  - Clamps only values below 500 up to 500.

**Dependencies**
- `containerd/log` for debug/warn logging.
- Internal moby packages: `cluster`, `datastore`, `ipamutils`, `plugingetter`.
- `strings.TrimSpace` sanitization for default network/driver inputs.

**Integration role**
- This is the assembly point used by daemon/libnetwork initialization to compose controller behavior from daemon flags/platform wiring.
- Platform split is abstracted through `OptionExecRoot` → `optionExecRoot` (implemented per OS file).

**Risks / edge cases**
- MTU policy is permissive: values 500–1499 are accepted with warning; may still cause control-plane fragility.
- `ActiveSandboxes map[string]any` is shared by reference; caller-side mutation could affect config unexpectedly.
- `context.TODO()` in logging indicates no request-scoped context propagation.
- `ExecRoot` semantics differ by OS; comments indicate Linux-only utility (`libnetwork-setkey`) despite wider references.

**Study notes**
- Follow call sites of `New(...)` to map which daemon CLI/config flags feed each option.
- Inspect downstream consumers of `NetworkControlPlaneMTU` and `FirewallBackend` to understand actual operational impact.
- Track where `ActiveSandboxes` is read/restored to assess lifecycle and concurrency expectations.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/config/config_linux.go`

**Purpose**
- Linux-specific extension of `config` package:
  - Adds `PlatformConfig.BridgeConfig`.
  - Implements Linux behavior for `optionExecRoot`.

**Important symbols / configuration**
- `PlatformConfig`:
  - `BridgeConfig bridge.Configuration` enables passing bridge driver settings through base `Config`.
- `OptionBridgeConfig(config bridge.Configuration)` sets `c.BridgeConfig`.
- `optionExecRoot(execRoot string)`:
  - Sets `c.ExecRoot`.
  - Calls `osl.SetBasePath(execRoot)` to align OSL socket/base path behavior.

**Dependencies**
- `daemon/libnetwork/drivers/bridge`
- `daemon/libnetwork/osl`

**Integration role**
- Injects Linux bridge-driver tuning into generic config pipeline.
- Couples controller exec root to OSL global/base path setup, affecting Linux networking namespace/link plumbing.

**Risks / edge cases**
- `osl.SetBasePath` implies global process-level side effect; ordering and multi-init behavior matter.
- `OptionBridgeConfig` copies struct by assignment; semantics depend on `bridge.Configuration` internals.

**Study notes**
- Review `osl.SetBasePath` implementation for thread-safety and reconfiguration behavior.
- Trace how `BridgeConfig` is consumed by bridge driver initialization for effective parameters.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/config/config_windows.go`

**Purpose**
- Non-unix/windows platform stub for config compatibility.

**Important symbols / configuration**
- `PlatformConfig struct{}`: no platform-specific fields on this target.
- `optionExecRoot(execRoot string)` returns no-op option.

**Dependencies**
- None beyond local package.

**Integration role**
- Satisfies shared API (`OptionExecRoot`) while intentionally disabling exec-root side effects on this platform.

**Risks / edge cases**
- Silent no-op may hide misconfiguration assumptions if callers expect `ExecRoot` to be meaningful cross-platform.
- Platform divergence increases chance of behavior drift vs Linux/FreeBSD expectations.

**Study notes**
- Verify whether any Windows codepath reads `Config.ExecRoot`; if so, confirm it tolerates unset/default state.
- Compare with FreeBSD implementation (not included here) to understand broader unix/non-unix contract.

