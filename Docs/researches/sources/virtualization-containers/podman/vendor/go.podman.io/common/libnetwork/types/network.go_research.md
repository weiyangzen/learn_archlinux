# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/types/network.go

Source group: `group-035610-7cb471421772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/types/const.go`

- **Purpose:** Central string constants for libnetwork driver names, IPAM modes, default network/subnet, option keys, and allowed mode value sets.
- **Important symbols/configuration:** `BridgeNetworkDriver`, `MacVLANNetworkDriver`, `IPVLANNetworkDriver`; IPAM constants (`HostLocalIPAMDriver`, `DHCPIPAMDriver`, `NoneIPAMDriver`); defaults (`DefaultNetworkName="podman"`, `DefaultSubnet="10.88.0.0/16"`); option keys (`vlan`, `mtu`, `mode`, `metric`, `no_default_route`, etc.); backend type `NetworkBackend` with `Netavark`.
- **Validation data:** `ValidBridgeModes`, `ValidMacVLANModes`, `ValidIPVLANModes` are exported allow-lists used by higher-level validation logic.
- **Integration role:** Acts as cross-package contract values so CLI/config parsing, network creation, and backend implementations use consistent driver/mode/option identifiers.
- **Risks:** Exported slices are mutable (`var`), so accidental runtime modification is possible; stringly-typed option keys are typo-prone; `DefaultSubnet` can conflict with host LAN/VPN environments; comment typo on `IPVLANNetworkDriver` (copied macvlan text) can mislead readers.
- **Study notes:** Track where `Valid*Modes` and `DefaultSubnet` are consumed to understand validation and collision handling paths.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/types/define.go`

- **Purpose:** Defines shared sentinel errors, naming/hex regex helpers, and interface name length constraint for network-related APIs.
- **Important symbols/configuration:** `ErrNoSuchNetwork`, `ErrInvalidArg`, `ErrNetworkExists`, `ErrNotRootlessNetns`; `NameRegex` (`^[a-zA-Z0-9][a-zA-Z0-9_.-]*$`), `ErrInvalidName` wrapping `ErrInvalidArg`; deprecated alias `RegexError`; `NotHexRegex`; `MaxInterfaceNameLength=15`.
- **Dependencies:** Standard `errors`, `fmt`, plus `go.podman.io/storage/pkg/regexp` with delayed regex construction.
- **Integration role:** Provides canonical validation/error vocabulary so callers can classify failures predictably (including deprecated compatibility surface).
- **Risks:** “Must NOT be changed” regex indicates compatibility sensitivity; changing it could break persisted names/API expectations. Wrapped errors require `errors.Is` usage by callers to avoid brittle string checks.
- **Study notes:** Verify call sites use `errors.Is(err, ErrInvalidArg/ErrInvalidName)` and enforce `MaxInterfaceNameLength` before backend operations.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/types/network.go`

- **Purpose:** Core libnetwork API contract and data model for creating, inspecting, configuring, and tearing down container networking.
- **Important symbols/configuration:** `ContainerNetwork` interface (lifecycle methods, rootless helpers, driver discovery, backend info); `Network` struct (driver, subnets/routes, DNS flags/servers, labels/options/IPAM options); runtime option structs (`NetworkOptions`, `PerNetworkOptions`, `PortMapping`, setup/teardown wrappers).
- **Data-model highlights:** Custom `IPNet` adds text marshal/unmarshal and `ParseCIDR` normalizes IPv4 to 4-byte form; `HardwareAddr` supports JSON string and legacy byte-array input for backward compatibility; route modeling via `RouteType` (`unicast`, `blackhole`, `unreachable`, `prohibit`).
- **Dependencies:** Standard `net`, `encoding/json`, `time`; relies on constants/errors/types defined in sibling files for driver names, option keys, and backend identity.
- **Integration role:** Shared wire/schema layer between Podman frontend logic and backend implementations (notably netavark), plus JSON API persistence/transport compatibility.
- **Risks:** Many fields are convention-driven (“required in backend”, unique network names in list) but not fully enforced by types; port mapping/protocol validity depends on external validation; backward-compat parsing in `HardwareAddr.UnmarshalJSON` may accept broader input than desired; rootless behavior correctness depends on implementation of `RunInRootlessNetns`/`RootlessNetnsInfo`.
- **Study notes:** Follow validators for `NetworkCreate`, `PortMapping`, and per-network uniqueness; inspect backend implementations for how route types, DNS options, and rootless metadata are actually honored.

