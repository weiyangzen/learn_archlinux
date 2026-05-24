# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/util/interfaces.go

Source group: `group-027898-b76349c7c65c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/util/bridge.go`
- **Purpose:** `CreateBridge` prepares a bridge network definition: validates/assigns bridge interface name, ensures IPAM defaults, and auto-allocates missing subnets.
- **Important symbols/config:** `CreateBridge`, `network.NetworkInterface`, `network.IPAMOptions[types.Driver]`, `types.HostLocalIPAMDriver`, `network.IPv6Enabled`, `checkBridgeConflict`.
- **Dependencies:** `NetUtil`, `GetBridgeInterfaceNames`, `GetFreeDeviceName`, `GetFreeIPv4NetworkSubnet`, `GetFreeIPv6NetworkSubnet`, `types.NameRegex`, `util.IsIPv4/IsIPv6`, `config.SubnetPool`.
- **Integration role:** Core bridge-create normalization step before persistence/runtime setup; enforces host-local IPAM behavior when IPAM is unset/host-local.
- **Risks:** relies on caller to initialize `network.IPAMOptions` (map write would panic if nil); conflict checking for existing bridge names is conditional (`checkBridgeConflict`); subnet collision safety depends on quality of `usedNetworks` input.
- **Study notes:** dual-stack logic is additive (fills missing family rather than replacing existing subnets).

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/util/create.go`
- **Purpose:** shared network-create preflight (`CommonNetworkCreate`) plus DNS-disable helper for `ipam=none`.
- **Important symbols/config:** initializes `Labels`, `Options`, `IPAMOptions`; validates `network.Name` against `types.NameRegex`; checks uniqueness via `n.Network(name)`; auto-name via `GetFreeDeviceName`; `ValidateInterfaceName`; `IpamNoneDisableDNS`.
- **Dependencies:** `NetUtil`, `types` errors/constants, `logrus`.
- **Integration role:** generic create-time sanitization for multiple network drivers, not bridge-only.
- **Risks:** uniqueness check is non-atomic (possible race if concurrent creators); bridge interface auto-fill only happens when driver is bridge and interface not preset.
- **Study notes:** this file provides the nil-map protections that `CreateBridge` later assumes.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/util/interface.go`
- **Purpose:** defines the `NetUtil` abstraction used by this helper package.
- **Important symbols/config:** `ForEach`, `Len`, `DefaultInterfaceName`, `Network(nameOrID)`.
- **Dependencies:** `types.Network`.
- **Integration role:** decouples utility logic from concrete backend/storage implementations.
- **Risks:** `ForEach(func(types.Network))` passes by value; callers must understand copy semantics.
- **Study notes:** this interface is the contract to trace when mapping helpers to actual network backends.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/util/interfaces.go`
- **Purpose:** reads live host interface/subnet state.
- **Important symbols/config:** `getLiveNetworkSubnets`, `GetLiveNetworkNames`.
- **Dependencies:** Go `net` package (`InterfaceAddrs`, `Interfaces`, `ParseCIDR`).
- **Integration role:** feeds collision avoidance logic (`GetFreeDeviceName`, `GetUsedSubnets`) with real system data.
- **Risks:** parse failure on any returned address aborts whole collection; runtime behavior depends on host network namespace visibility.
- **Study notes:** this is the bridge between stored config checks and actual host networking state.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/util/ip.go`
- **Purpose:** subnet arithmetic/intersection helpers and random ULA IPv6 subnet generation.
- **Important symbols/config:** `NextSubnet`, `incByte`, `NetworkIntersectsWithNetworks`, `networkIntersect`, `getRandomIPv6Subnet` (`/64`, first byte `0xfd`).
- **Dependencies:** `crypto/rand`, `net`.
- **Integration role:** used by free-subnet allocators and validation to detect overlaps and iterate candidate subnets.
- **Risks:** `NextSubnet` copies `*net.IPNet` shallowly (`IP` slice shared), so calling it may mutate the original subnet object unexpectedly.
- **Study notes:** intersection check is containment-based; for CIDR networks this is typically sufficient for overlap detection.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/util/parse.go`
- **Purpose:** parses/validates option strings for MTU, VLAN, and isolate mode.
- **Important symbols/config:** `ParseMTU`, `ParseVlan` (0..4094), `ParseIsolate` (`"" -> "false"`, `"strict"` passthrough, otherwise canonicalized bool string).
- **Dependencies:** `strconv`, `fmt`.
- **Integration role:** normalization layer for user/network option input before downstream consumption.
- **Risks:** returns `0,nil` for empty MTU/VLAN (caller must interpret as default, not literal 0 misconfiguration).
- **Study notes:** `ParseIsolate` intentionally aligns to Rust-side strict bool formatting (`true|false` only).

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/util/util.go`
- **Purpose:** core shared helpers for naming, used-subnet discovery, subnet allocation, and Docker-option mapping.
- **Important symbols/config:** `GetBridgeInterfaceNames`, `GetUsedNetworkNames`, `GetFreeDeviceName`, `GetUsedSubnets`, `GetFreeIPv4NetworkSubnet`, `GetFreeIPv6NetworkSubnet`, `MapDockerBridgeDriverOptions`.
- **Dependencies:** `NetUtil`, live interface helpers, IP helpers, `config.SubnetPool`, `types`, `logrus`, `slices`.
- **Integration role:** central utility surface used by create/bridge/validate flows for conflict avoidance and compatibility normalization.
- **Risks:** name search is linear with hard cap (`1..999999`); may be costly with many existing names due to repeated `slices.Contains`; error text typo indicates low-priority polish gap; IPv6 random search capped at 10k attempts.
- **Study notes:** Docker compatibility currently maps only MTU and bridge-name keys; additional Docker options would need explicit mapping here.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/util/validate.go`
- **Purpose:** validation for subnets, routes, setup options, per-network static IPs, and interface names.
- **Important symbols/config:** `ValidateSubnet`, `ValidateSubnets`, `ValidateRoute(s)`, `ValidateSetupOptions`, `validatePerNetworkOpts`, `ValidateInterfaceName`, `types.MaxInterfaceNameLength`, `types.HostLocalIPAMDriver`.
- **Dependencies:** Go `net`, `strings`, `unicode`; internal `networkIntersect`/`NetworkIntersectsWithNetworks`; `libnetwork/util` IP helpers (`NormalizeIP`, `FirstIPInSubnet`, `IsIPv6`).
- **Integration role:** safety gate before network apply/setup; ensures consistency between requested config and network definitions.
- **Risks:** mutates input (`Subnet`, `Gateway`, lease-range IPs normalized; `IPv6Enabled` auto-set), so callers must treat validation as canonicalization; static IP validation only enforced for host-local IPAM.
- **Study notes:** interface-name checks track Linux constraints (length + forbidden tokens), making this useful as a shared preflight for both config-time and setup-time paths.

