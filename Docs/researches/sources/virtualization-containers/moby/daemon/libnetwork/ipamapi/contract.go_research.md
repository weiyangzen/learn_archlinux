# Research: sources/virtualization-containers/moby/daemon/libnetwork/ipamapi/contract.go

Source group: `group-032575-d930ff7a29ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/ipamapi/contract.go`

**Purpose**
Defines the core IPAM contract for Moby/libnetwork: driver registration, driver runtime interface, request/response data models, capability flags, and canonical IPAM error values.

**Important symbols / configuration**
- `PluginEndpointType = "IpamDriver"`: plugin system endpoint type for IPAM drivers.
- `RequestAddressType = "RequestAddressType"`: option key/type marker used during address requests.
- `Registerer` interface:
  - `RegisterIpamDriver(...)`
  - `RegisterIpamDriverWithCapabilities(...)`
- `Ipam` interface (required plugin behavior):
  - address space defaults, pool allocate/release, address allocate/release, built-in marker.
- `PoolStatuser` extends `Ipam` with `PoolStatus(poolID)` returning `network.SubnetStatus`.
- `PoolRequest`:
  - Inputs for allocation policy (`AddressSpace`, optional `Pool`, optional `SubPool`, `Options`, `Exclude`, `V6`).
  - `Exclude` must be sorted.
- `AllocatedPool`:
  - Opaque `PoolID`, concrete `Pool` (`netip.Prefix`), and reserved-address metadata (`Meta`).
- `Capability`:
  - `RequiresMACAddress`
  - `RequiresRequestReplay` (replay pool/address requests on daemon restart).
- Well-known errors (`ErrInvalidPool`, `ErrNoAvailableIPs`, `ErrPoolOverlap`, etc.) typed via `types.*Errorf` for consistent API semantics.

**Dependencies**
- Stdlib: `net`, `net/netip`.
- Internal Moby:
  - `github.com/moby/moby/api/types/network` for subnet status payload type.
  - `github.com/moby/moby/v2/daemon/libnetwork/types` for typed error constructors.

**Integration role**
This is the boundary contract between libnetwork core and both built-in/remote IPAM implementations. Other components should rely on these interfaces and error values rather than driver-specific behavior.

**Risks / sharp edges**
- `PoolID` and `AddressSpace` are opaque; callers must not parse/assume structure.
- `SubPool` without `Pool` is invalid by contract comment; implementations must enforce.
- `Exclude` sorting requirement is easy to violate if callers build lists dynamically.
- Capability mismatch (especially replay/MAC requirements) can break restart recovery or endpoint provisioning.
- Mixed use of `net.IP` and `netip.Prefix` requires careful conversion consistency.

**Study notes**
- Distinguish static allocation (`Pool` specified) vs dynamic allocation (`Pool` omitted, optionally family via `V6`).
- Error taxonomy matters for upstream behavior (invalid parameter vs unavailable vs forbidden).
- `PoolStatuser` is optional extension, useful for observability/status surfaces.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/ipamapi/labels.go`

**Purpose**
Defines reserved label namespace constants for libnetwork IPAM-related metadata keys.

**Important symbols / configuration**
- `Prefix = "com.docker.network"`: base reserved namespace.
- `AllocSerialPrefix = Prefix + ".ipam.serial"`: key namespace for allocation ordering mode (serial/first-available semantics per comment).

**Dependencies**
- No imports; pure constants module.

**Integration role**
Provides canonical label keys to avoid string duplication and drift across libnetwork/IPAM codepaths.

**Risks / sharp edges**
- Changing these constants would break compatibility with existing labels/state.
- Misspelled ad-hoc keys elsewhere would silently bypass intended behavior; central constants reduce this risk.

**Study notes**
- Treat these as stable protocol-level identifiers, not local implementation details.
- Search usages of `AllocSerialPrefix` to understand where allocation-order behavior is toggled/enforced.

