# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/util/interfaces.go

Source group: `group-035604-71a6f894bd33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/util/bridge.go`

- **Purpose**: Prepares a bridge network object before creation: validates/assigns bridge interface name, selects subnets, and normalizes IPAM driver behavior.
- **Important symbols/config**:
  - `CreateBridge(...)`
  - `network.NetworkInterface` validation via `types.NameRegex`
  - `checkBridgeConflict` gate against existing bridge names
  - IPAM behavior keyed by `network.IPAMOptions[types.Driver]`
  - Auto-subnet allocation via `GetFreeIPv4NetworkSubnet` / `GetFreeIPv6NetworkSubnet`
  - Dual-stack logic driven by `network.IPv6Enabled`
- **Dependencies**:
  - Internal util helpers (`GetBridgeInterfaceNames`, `GetFreeDeviceName`, subnet allocators)
  - `types` (`Network`, driver constants, name regex/errors)
  - `libnetwork/util` (`IsIPv4`, `IsIPv6`)
  - `config.SubnetPool`
- **Integration role**: Central preflight step likely used by bridge network create flows; mutates the passed `*types.Network`.
- **Risks**:
  - Assumes `network.IPAMOptions` map is initialized; nil map would panic on assignment.
  - If IPv6 is enabled, behavior auto-adds missing family subnets; callers must expect mutation.
  - Conflict check only runs when `checkBridgeConflict` is true.
- **Study notes**:
  - Trace all call sites to confirm where `usedNetworks` and `subnetPools` are sourced and whether `IPAMOptions` is always non-nil.
  - Check how this interacts with explicit user-provided subnets and non-host-local IPAM drivers.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/util/interface.go`

- **Purpose**: Defines a shared abstraction (`NetUtil`) for network backends to enable utility code reuse.
- **Important symbols/config**:
  - `type NetUtil interface`
  - Methods: `ForEach`, `Len`, `DefaultInterfaceName`, `Network(nameOrID)`
- **Dependencies**:
  - `types.Network`
- **Integration role**: Contract layer used broadly by util functions to avoid backend-specific coupling.
- **Risks**:
  - Interface does not expose mutation; utilities relying on snapshots may race with external state changes if implementations are not synchronized.
- **Study notes**:
  - Inspect concrete implementations to understand ordering guarantees for `ForEach` and lookup semantics for `Network(nameOrID)`.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/util/interfaces.go`

- **Purpose**: Reads live host interface/subnet state from OS networking APIs.
- **Important symbols/config**:
  - `getLiveNetworkSubnets()`
  - `GetLiveNetworkNames()`
- **Dependencies**:
  - Go `net` package (`InterfaceAddrs`, `Interfaces`, `ParseCIDR`)
- **Integration role**: Feeds conflict-avoidance logic (name/subnet allocation) with actual host state.
- **Risks**:
  - Any malformed address string from `InterfaceAddrs` causes hard error.
  - Runtime/environment dependent; behavior differs across host/network namespace.
- **Study notes**:
  - Verify whether callers should tolerate transient host query failures (currently propagated directly).

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/util/ip.go`

- **Purpose**: Low-level IP/subnet arithmetic and overlap checks; random ULA IPv6 subnet generation.
- **Important symbols/config**:
  - `NextSubnet` + recursive `incByte` increment logic
  - `NetworkIntersectsWithNetworks` / `networkIntersect`
  - `getRandomIPv6Subnet` (`/64`, first byte `0xfd`)
- **Dependencies**:
  - `net`, `crypto/rand`
- **Integration role**: Core primitive for subnet scanning and collision detection used by allocator/validator paths.
- **Risks**:
  - `NextSubnet` uses `IP: subnet.IP` (shared slice); potential aliasing/mutation side effects.
  - Error text in `getRandomIPv6Subnet` references RFC3879 while comment says RFC3879 but behavior is ULA-style (`fd` prefix), worth standards check.
- **Study notes**:
  - Confirm callers never reuse original `*net.IPNet` expecting immutability after `NextSubnet`.
  - Validate IPv6 RFC reference correctness in docs/comments.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/util/parse.go`

- **Purpose**: Parses/normalizes string options for MTU, VLAN, and isolate mode.
- **Important symbols/config**:
  - `ParseMTU`: empty => default `0`, rejects negative.
  - `ParseVlan`: empty => default `0`, enforces `0..4094`.
  - `ParseIsolate`: accepts `""` => `"false"`, `"strict"`, otherwise bool parse and canonicalize to `"true"/"false"`.
- **Dependencies**:
  - `strconv`, `fmt`
- **Integration role**: Input sanitization for network option maps/CLI options before applying backend logic.
- **Risks**:
  - Mixed return type strategy (`ParseIsolate` returns string mode, not bool) can confuse downstream consumers.
  - Boolean parser accepts Go truthy forms then normalizes; behavior intentionally constrained for Rust-side compatibility.
- **Study notes**:
  - Check all consumers of isolate option to ensure `"strict"` path is explicitly handled distinct from boolean strings.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/util/util.go`

- **Purpose**: Utility hub for name/subnet discovery, free resource selection, and Docker-option mapping.
- **Important symbols/config**:
  - Name helpers: `GetBridgeInterfaceNames`, `GetUsedNetworkNames`, `GetFreeDeviceName`
  - Subnet helpers: `GetUsedSubnets`, `GetFreeIPv4NetworkSubnet`, `GetFreeIPv6NetworkSubnet`
  - Option mapping: `MapDockerBridgeDriverOptions`
  - Hard iteration bounds: device search `<1,000,000`; IPv6 attempts `10000`
- **Dependencies**:
  - `NetUtil`, live interface helpers, IP helpers
  - `types`, `config.SubnetPool`, `logrus`, `slices`
- **Integration role**: Shared engine behind network creation defaults and compatibility adaptation.
- **Risks**:
  - `GetFreeDeviceName` linear `slices.Contains` lookup over growing list; could degrade with many networks.
  - Typo/error text: `"to many iterations"`.
  - `GetFreeIPv4NetworkSubnet` retains last `err` from `NextSubnet`; returned error semantics depend on loop path.
  - `MapDockerBridgeDriverOptions` mutates map while iterating (legal in Go for deletes, but still subtle).
- **Study notes**:
  - Candidate improvement: prebuild a set/map for name membership checks.
  - Review whether IPv4 pool stepping (`NextSubnet`) matches expected subnet-size progression for all pool sizes.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/util/validate.go`

- **Purpose**: Validates subnet/network setup input and per-network runtime options.
- **Important symbols/config**:
  - `ValidateSubnet`: structural subnet validation, conflict detection, gateway/lease-range containment, optional gateway auto-fill.
  - `ValidateSubnets`: duplicate/overlap checks within one network; sets `network.IPv6Enabled` if any IPv6 subnet exists.
  - `ValidateSetupOptions`: checks namespace path, container ID, network list, per-network opts.
  - `validatePerNetworkOpts`: requires interface name; validates static IPs for host-local IPAM.
- **Dependencies**:
  - `types`, internal overlap helper, external `libnetwork/util` (`NormalizeIP`, `FirstIPInSubnet`, `IsIPv6`)
- **Integration role**: Main guardrail layer before network creation/setup execution.
- **Risks**:
  - `ValidateSubnets` mutates `network.IPv6Enabled`; callers may not expect state change during validation.
  - `ValidateSetupOptions` trust boundary depends on `n.Network(net.Name)` semantics (name/ID ambiguity from interface contract).
  - Only host-local driver enforces static-IP-in-subnet here; other IPAM drivers rely on external validation.
- **Study notes**:
  - Confirm error messages are surfaced directly to users (many are user-facing quality-sensitive).
  - Check if `usedNetworks` should include in-progress edits to avoid TOCTOU overlap races.

