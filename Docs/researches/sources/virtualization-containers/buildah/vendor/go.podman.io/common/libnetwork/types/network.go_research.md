# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/types/network.go

Source group: `group-027904-75cd9b956aba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/types/const.go`

- Purpose: Central constant catalog for libnetwork type/driver names, IPAM driver keys, default network defaults, option keys, and valid mode lists.
- Important symbols/config:
  - Drivers: `BridgeNetworkDriver`, `MacVLANNetworkDriver`, `IPVLANNetworkDriver`, `DefaultNetworkDriver`.
  - IPAM: `HostLocalIPAMDriver`, `DHCPIPAMDriver`, `NoneIPAMDriver`, key `Driver`.
  - Defaults: `DefaultNetworkName="podman"`, `DefaultSubnet="10.88.0.0/16"`.
  - Option keys: `VLANOption`, `MTUOption`, `ModeOption`, `IsolateOption`, `MetricOption`, `NoDefaultRoute`, `BclimOption`, `VRFOption`.
  - Backend enum-like type: `NetworkBackend` with `Netavark`.
  - Validation helper sets: `ValidBridgeModes`, `ValidMacVLANModes`, `ValidIPVLANModes`.
- Dependencies: No imports; pure declarations.
- Integration role: Shared vocabulary across create/update/validation paths so CLI/API/backend agree on exact strings.
- Risks:
  - Exported `Valid*` slices are mutable at runtime by consumers.
  - Constant string drift between this package and backend implementations would silently break behavior.
  - Minor doc inconsistency: `IPVLANNetworkDriver` comment repeats “macvlan”.
- Study notes: Treat this file as the source of truth for accepted driver/mode/option tokens.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/types/define.go`

- Purpose: Shared error values, name/hex regex helpers, and interface-name length limit.
- Important symbols/config:
  - Sentinel errors: `ErrNoSuchNetwork`, `ErrInvalidArg`, `ErrNetworkExists`, `ErrNotRootlessNetns`.
  - Name validation: `NameRegex = ^[a-zA-Z0-9][a-zA-Z0-9_.-]*$`, wrapped error `ErrInvalidName`.
  - Backward-compat alias: deprecated `RegexError = ErrInvalidName`.
  - Hex checker: `NotHexRegex = [^0-9a-fA-F]`.
  - `MaxInterfaceNameLength = 15`.
- Dependencies: `errors`, `fmt`, and delayed regex compilation from `go.podman.io/storage/pkg/regexp`.
- Integration role: Canonical validation/error contract used by network CRUD and caller-facing diagnostics.
- Risks:
  - “Must NOT be changed” regex implies compatibility coupling with stored names and external callers.
  - Delayed regex compilation means failures occur when first used, not at package init.
- Study notes: Error wrapping with `%w` allows callers to `errors.Is(..., ErrInvalidArg)` while preserving message context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/types/network.go`

- Purpose: Core libnetwork API surface (`ContainerNetwork` interface) plus all network/container data models exchanged between frontend/backend.
- Important symbols/config:
  - Main interface: `NetworkCreate/Update/Remove/List/Inspect`, `Setup/Teardown`, rootless helpers, `Drivers`, `DefaultNetworkName`, `NetworkInfo`.
  - Primary models: `Network`, `NetworkOptions`, `PerNetworkOptions`, `PortMapping`, `StatusBlock`, `NetInterface`, `NetAddress`, `Subnet`, `Route`, `LeaseRange`.
  - Serialization helpers:
    - `IPNet` wraps `net.IPNet` with text marshal/unmarshal and `ParseCIDR` normalization (IPv4 collapsed to 4-byte form).
    - `HardwareAddr` supports JSON string and byte-array decode for backward compatibility.
  - Compatibility type: deprecated `OCICNIPortMapping`.
  - Rootless metadata: `RootlessNetnsInfo` with legacy field name `DnsForwardIps` preserved for compatibility.
- Dependencies: `encoding/json`, `net`, `time` from stdlib; interoperates with types like `NetworkBackend` and constants from sibling files.
- Integration role: This is the contract boundary between Podman/buildah network orchestration and backend engines (notably netavark), including request/response schema and operational lifecycle hooks.
- Risks:
  - Many structs rely on consumer-side validation; comments define rules that types do not enforce (ports/protocols/uniqueness/non-empty lists).
  - Widespread mutable slices/maps can lead to accidental shared-state mutation if reused across layers.
  - Backward-compat parsing paths (e.g., `HardwareAddr.UnmarshalJSON`) increase input-shape complexity.
- Study notes:
  - Read this file as a schema + interface spec, not implementation.
  - Pay attention to comment-level invariants; actual enforcement likely lives in callers/backends.

