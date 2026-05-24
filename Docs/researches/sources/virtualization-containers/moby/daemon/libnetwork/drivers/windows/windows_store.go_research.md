# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/windows_store.go

Source group: `group-032544-521c775f5086`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/labels.go`
- **Purpose:** Central registry of Windows libnetwork option/metadata label keys used across network and endpoint creation/parsing.
- **Important symbols/config:** Constants like `NetworkName`, `HNSID`, `VLAN`, `VSID`, `DisableDNS`, `EnableOutboundNat`, `OutboundNatExceptions`, `QosPolicies`.
- **Dependencies:** None (pure constants), but consumed by `windows.go` option parsing paths.
- **Integration role:** Defines the contract between generic libnetwork options (`map[string]string` / `map[string]any`) and Windows driver behavior.
- **Risks:** String-key API is fragile; typos or renamed keys silently break behavior. No compile-time validation of label usage.
- **Study notes:** Track where each label is read (`parseNetworkOptions`, `parseEndpointOptions`) vs only declared.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/port_mapping.go`
- **Purpose:** Host-port allocation/deallocation logic for Windows endpoint NAT mappings.
- **Important symbols/config:** `AllocatePorts`, `allocatePort`, `ReleasePorts`, `maxAllocatePortAttempts=10`.
- **Dependencies:** `portallocator.OSAllocator`, `types.PortBinding`, `containerd/log`.
- **Integration role:** Used from endpoint creation/deletion (notably for `l2bridge`/`l2tunnel`) to reserve host ports before HNS policy submission.
- **Risks:**  
  - Retry loop uses `for i := range maxAllocatePortAttempts` (Go 1.22+ integer range); older toolchains fail.  
  - Cleanup best-effort only; partial release errors are logged, not fatal.  
  - Assumes HostIP should normalize to `0.0.0.0` for allocator keying.
- **Study notes:** Distinguishes explicit host-port requests (`HostPort!=0`, no retries) from ephemeral allocation (`HostPort==0`, retries).

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/windows.go`
- **Purpose:** Main Windows libnetwork driver shim that translates Docker/libnetwork operations into HNS/HCS network and endpoint API calls.
- **Important symbols/config:**  
  - Core types: `networkConfiguration`, `endpointOption`, `EndpointConnectivity`, `hnsEndpoint`, `hnsNetwork`, `driver`.  
  - Driver registries: `builtinLocalDrivers`, `unadoptableNetworkTypes`, `IsBuiltinLocalDriver`, `IsAdoptableNetworkType`.  
  - Key flows: `CreateNetwork/DeleteNetwork`, `CreateEndpoint/DeleteEndpoint`, `Join/Leave`, `ConvertPortBindings`, `ParsePortBindingPolicies`.
- **Dependencies:** `github.com/Microsoft/hcsshim`, libnetwork `driverapi/netlabel/types/datastore/portallocator`, OTel tracing.
- **Integration role:** Implements built-in Windows network drivers (`transparent`, `l2bridge`, `l2tunnel`, `nat`, etc.), handles option parsing, HNS object lifecycle, endpoint operational metadata, and port policy conversion.
- **Risks:**  
  - `parseEndpointOptions` and `ParseEndpointConnectivity` may return `nil`; `CreateEndpoint` dereferences `epOption`/`epConnectivity` unguarded (possible panic if caller passes `nil` options).  
  - IPAM behavior is IPv4-only; IPv6 always rejected.  
  - `errNotFound` matching relies on string equality from HNS error text.  
  - Some behaviors are type-specific and implicit (`nat` enables internal DNS unless disabled).
- **Study notes:** Adoption/startup semantics matter: HNS is source of truth; Docker store is synchronized/adopted rather than authoritative on Windows.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/windows_store.go`
- **Purpose:** Persistence layer for Windows driver network/endpoint state using libnetwork datastore KV objects.
- **Important symbols/config:** `initStore`, `populateNetworks`, `populateEndpoints`, `storeUpdate`, `storeDelete`; KV methods (`Key`, `Value`, `SetValue`, `Index`, `Exists`, `New`, `CopyTo`) on `networkConfiguration` and `hnsEndpoint`.
- **Dependencies:** `datastore`, `encoding/json`, `types`, `containerd/log`.
- **Integration role:** Restores in-memory driver topology at startup and persists runtime mutations for recovery.
- **Risks:**  
  - JSON (un)marshal uses many unchecked map type assertions (`.(string)`, `.(float64)`), vulnerable to panic/schema drift.  
  - `networkConfiguration.MarshalJSON` omits several struct fields (`RDID`, `MacPools`, `DisableGatewayDNS`, `EnableOutboundNat`, `OutboundNatExceptions`), causing state loss after restart.  
  - `hnsEndpoint.MarshalJSON` assumes `ep.addr` non-nil before `ep.addr.IP` access.
- **Study notes:** Compare serialized fields with runtime config fields to identify persistence gaps and backward-compat requirements.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/windows_test.go`
- **Purpose:** Basic integration-style tests for creating/deleting Windows networks and endpoints with a temp datastore.
- **Important symbols/config:** `testNetwork`, `TestNAT`, `TestTransparent`, mock `testEndpoint` implementing `driverapi.InterfaceInfo/JoinInfo` behavior.
- **Dependencies:** libnetwork `driverapi/netlabel/types`, `storeutils.NewTempStore`, `gotest.tools/assert`.
- **Integration role:** Exercises driver init + create/delete network/endpoint path with minimal fake interface object.
- **Risks:**  
  - Both top-level tests are skipped (`t.Skip`), so CI provides no active regression coverage.  
  - Uses real driver paths that may require Windows/HNS environment; brittle for portable CI.
- **Study notes:** Useful as API-shape reference for expected `epOptions`/IPAM input, but not currently validating runtime correctness due to skip status.

