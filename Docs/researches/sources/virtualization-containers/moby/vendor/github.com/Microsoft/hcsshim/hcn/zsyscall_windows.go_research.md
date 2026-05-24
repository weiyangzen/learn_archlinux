# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/zsyscall_windows.go

Source group: `group-032904-36ae78147f7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/doc.go`
- **Purpose**: Package-level declaration: `hcn` is a Windows Host Compute Networking shim, bridging old HNS naming and newer HCN terminology.
- **Important symbols/config**: `package hcn` only; no runtime logic.
- **Dependencies**: None in file.
- **Integration role**: Entry point documentation for the vendored HCN layer used by Moby on Windows.
- **Risks**: Terminology drift (HNS vs HCN) can confuse maintenance/debugging.
- **Study notes**: Treat this as context; real behavior starts in `hcn.go` and object-specific files.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/hcn.go`
- **Purpose**: Core API surface definitions for HNS v1 and HCN v2 syscalls, shared types, query primitives, and feature-gating helpers.
- **Important symbols/config**:
  - `//sys` declarations for network/endpoint/namespace/loadbalancer/route lifecycle + query/modify calls.
  - Handle wrappers: `hcnNetwork`, `hcnEndpoint`, etc. (`syscall.Handle`).
  - `HostComputeQuery` + `defaultQuery()` defaults to schema `2.0`.
  - Feature guards: `V2ApiSupported`, `RemoteSubnetSupported`, etc., all backed by `GetCachedSupportedFeatures`.
  - `RequestType` enum (`Add/Remove/Update/Refresh`) used for modify flows.
- **Dependencies**: `go-winio/guid`, `encoding/json`, `syscall`, `GetCachedSupportedFeatures` from `hcnsupport.go`.
- **Integration role**: Central contract layer consumed by all resource-specific modules; also drives code generation into `zsyscall_windows.go`.
- **Risks**:
  - Feature checks depend on accurate global version probing.
  - Schema is hardcoded to v2 in defaults; compatibility requires explicit gates.
- **Study notes**: Read this first to understand the common idioms and the “open/modify/query/close” pattern used elsewhere.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/hcnendpoint.go`
- **Purpose**: Endpoint CRUD, listing/querying, policy application, and namespace attach/detach helpers.
- **Important symbols/config**:
  - Data types: `HostComputeEndpoint`, `IpConfig`, `EndpointFlags`, `ModifyEndpointSettingRequest`.
  - Public APIs: `ListEndpoints*`, `GetEndpointByID/Name`, `Create/Delete`, `ModifyEndpointSettings`, `ApplyPolicy`.
  - Validation: `Create()` rejects setting `HostComputeNamespace` directly (read-only).
- **Dependencies**: HCN syscalls from `hcn.go`, `interop.ConvertAndFreeCoTaskMemString`, `guid`, `logrus`, namespace helpers in `hcnnamespace.go`.
- **Integration role**: Connects networks and namespaces; primary unit for pod/container attachment and policy injection.
- **Risks**:
  - Iterative enumerate→open→query can be expensive at scale.
  - Partial failure cleanup relies on close calls succeeding.
  - Query filter key uses legacy strings; TODO notes schema/filter mismatch.
- **Study notes**: Endpoint modification is message-driven (`ResourceType` + `RequestType`), not field patching.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/hcnerrors.go`
- **Purpose**: Normalizes raw syscall/HCS failures into typed `HcnError` and higher-level not-found errors.
- **Important symbols/config**:
  - `checkForErrors(methodName, hr, resultBuffer)` is the common error gate for all HCN calls.
  - `ErrorCode` constants (`ERROR_NOT_FOUND`, `HCN_E_PORT_ALREADY_EXISTS`, `HCN_E_NOTIMPL`).
  - Helpers: `IsElementNotFoundError`, `IsPortAlreadyExistsError`, `IsNotImplemented`, `IsNotFoundError`.
  - Shim-usage errors: `NetworkNotFoundError`, `EndpointNotFoundError`, etc.
- **Dependencies**: `windows` error constants, `internal/hcserror`, `internal/hcs`, `internal/interop`, `logrus`.
- **Integration role**: Shared reliability layer across network/endpoint/namespace/loadbalancer/route modules.
- **Risks**:
  - `resultBuffer` non-empty is treated as error even if `hr == nil`; correct for this API but subtle.
  - Not-found detection spans both typed errors and wrapped HCS errors; easy to miss if callers bypass helpers.
- **Study notes**: Always route syscall outcomes through `checkForErrors` to preserve typed behavior.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/hcnglobals.go`
- **Purpose**: HNS global/version query and version-range definitions for feature gating.
- **Important symbols/config**:
  - `Version`, `VersionRange`, `VersionRanges`.
  - Large map of feature version windows (`V2ApiSupport`, `DSRVersion`, `TierAclPolicyVersion`, etc.).
  - `GetGlobals()` via v1 `_hnsCall("GET", "/globals/version", ...)`.
  - `hnsCall` response envelope: `Success/Error/Output`.
- **Dependencies**: Legacy HNS call path (`vmcompute!HNSCall`), `interop`, `hcserror`, `logrus`.
- **Integration role**: Feeds `hcnsupport.go` with authoritative version for computed capability flags.
- **Risks**:
  - Hardcoded version matrices can go stale with new Windows releases.
  - Uses HNS v1 endpoint for version; assumes this path remains available.
- **Study notes**: Feature support logic is data-driven here; update ranges when platform behavior changes.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/hcnloadbalancer.go`
- **Purpose**: Load balancer object model, CRUD/query, endpoint membership helpers, and convenience constructor.
- **Important symbols/config**:
  - `HostComputeLoadBalancer`, `LoadBalancerPortMapping`, flags/distribution enums.
  - Public APIs: `ListLoadBalancers*`, `GetLoadBalancerByID`, `Create/Update/Delete`, `AddEndpoint/RemoveEndpoint`, `AddLoadBalancer`.
  - `Update` path uses `hcnModifyLoadBalancer` (feature-gated elsewhere).
- **Dependencies**: HCN syscall layer, `guid`, `interop`, `logrus`.
- **Integration role**: Implements service VIP/NAT behavior for Windows container networking.
- **Risks**:
  - `AddEndpoint/RemoveEndpoint` perform delete+recreate, causing potential transient disruption and race windows.
  - Membership mutation is non-transactional.
- **Study notes**: Prefer `Update` when supported; delete/recreate semantics matter for production traffic.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/hcnnamespace.go`
- **Purpose**: Namespace (network compartment) lifecycle, resource membership, and guest sync with utility VM sandbox.
- **Important symbols/config**:
  - Types: `HostComputeNamespace`, `NamespaceResource`, `NamespaceType`, `ModifyNamespaceSettingRequest`.
  - Public APIs: `ListNamespaces*`, `GetNamespaceByID`, `GetNamespaceEndpointIds`, `GetNamespaceContainerIds`, `Create/Delete`, `Sync`, `AddNamespaceEndpoint`, `RemoveNamespaceEndpoint`.
  - `Sync()` only actively syncs for `NamespaceTypeGuest`.
- **Dependencies**: HCN syscall layer, `internal/cni` persisted config, `regstate`, `runhcs`, `interop`, `logrus`.
- **Integration role**: Glue between HCN namespace state and runtime shim process that holds guest namespace resources.
- **Risks**:
  - Sync path depends on registry and runhcs pipe availability.
  - Explicitly ignores missing shim pipe (and cleans config), which is pragmatic but can hide lifecycle issues.
- **Study notes**: This is the key file for host-vs-guest namespace semantics and post-attach reconciliation.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/hcnnetwork.go`
- **Purpose**: Network object definitions and lifecycle, network policy mutation, endpoint creation on networks.
- **Important symbols/config**:
  - Types: `HostComputeNetwork`, `Ipam`, `Subnet`, `Dns`, `NetworkType`, `NetworkFlags`.
  - Public APIs: `ListNetworks*`, `GetNetworkByID/Name`, `Create/Delete`, `ModifyNetworkSettings`, `AddPolicy/RemovePolicy`, `CreateEndpoint/CreateRemoteEndpoint`.
  - `Create()` validates subnet routes: requires gateway and default route if prefix set.
  - NAT default workaround: initializes `outputNetwork.Type = NAT` before unmarshal.
- **Dependencies**: HCN syscalls, `guid`, `interop`, `logrus`, endpoint types.
- **Integration role**: Primary network provisioning path used before endpoints, load balancers, and routes.
- **Risks**:
  - Validation may reject configs that rely on implicit defaults.
  - NAT omission workaround depends on legacy HNS JSON quirks.
- **Study notes**: The NAT prefill behavior is a critical compatibility detail when reading returned network objects.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/hcnpolicy.go`
- **Purpose**: Policy schema catalog for endpoint/network/subnet policy payloads.
- **Important symbols/config**:
  - Policy enums: `EndpointPolicyType`, `NetworkPolicyType`, `SubnetPolicyType`, `SetPolicyType`, `ProtocolType`.
  - Payload structs: ACL, NAT, SDN route, L4 proxy/WFP proxy, interface/provider constraints, VLAN/VSID, Tier ACL, etc.
  - Wrapper structs: `EndpointPolicy`, `NetworkPolicy`, `SubnetPolicy`.
- **Dependencies**: `encoding/json` only (for `json.RawMessage`).
- **Integration role**: Shared contract definitions used when building `Settings` blobs for modify/create operations across modules.
- **Risks**:
  - Several fields use minimal/empty JSON tags (`json:""` or defaults), so wire compatibility depends on HCN expectations.
  - Enum-string typos are runtime failures (no compile-time validation against platform).
- **Study notes**: Treat as protocol schema source-of-truth for constructing policy JSON.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/hcnroute.go`
- **Purpose**: SDN route lifecycle and endpoint membership operations.
- **Important symbols/config**:
  - `HostComputeRoute` with `Setting []SDNRoutePolicySetting`.
  - APIs: `ListRoutes*`, `GetRouteByID`, `Create/Delete`, `AddEndpoint/RemoveEndpoint`, `AddRoute`.
  - No native modify semantics; membership changes implemented as delete+create.
- **Dependencies**: HCN route syscalls, `guid`, `interop`, endpoint types, `logrus`.
- **Integration role**: Overlay/SDN routing controls tied to endpoint sets.
- **Risks**:
  - `RemoveEndpoint` slice logic can remove wrong element if target not found (`i` defaults to 0).
  - Delete+recreate introduces transient route loss/races.
- **Study notes**: Route mutation behavior is weaker than other resources; review call sites for concurrency safeguards.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/hcnsupport.go`
- **Purpose**: Computes and caches feature support booleans from detected HCN/HNS version.
- **Important symbols/config**:
  - `SupportedFeatures` struct mirrors all gated capabilities.
  - One-time cache via `sync.Once`: `GetCachedSupportedFeatures`.
  - `getSupportedFeatures` maps version ranges from `hcnglobals.go` to booleans.
  - Range logic: `isFeatureSupported` / `isFeatureInRange`.
- **Dependencies**: `GetGlobals`, version ranges from `hcnglobals.go`, `pkg/errors`, `logrus`, internal logger.
- **Integration role**: Single capability source used by `*Supported()` guards in `hcn.go` and likely higher-level networking paths.
- **Risks**:
  - Cached failure is sticky for process lifetime.
  - Assumes version query failure is permanent/expected on old builds.
- **Study notes**: Critical for graceful degradation across Windows SKUs/builds.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/hcn/zsyscall_windows.go`
- **Purpose**: Generated syscall bindings to `computenetwork.dll`, `vmcompute.dll`, and `iphlpapi.dll`.
- **Important symbols/config**:
  - Lazy DLL/proc loaders (`windows.NewLazySystemDLL`, `NewProc`).
  - Wrappers for all HCN/HNS calls, including UTF-16 string conversion helpers.
  - HRESULT-to-`syscall.Errno` conversion pattern (`if int32(r0) < 0 { ... }`).
- **Dependencies**: `golang.org/x/sys/windows`, `syscall`, `unsafe`.
- **Integration role**: Lowest-level ABI bridge backing all higher-level CRUD/query methods.
- **Risks**:
  - Regenerate required when syscall signatures change (`go generate` from `hcn.go` directive).
  - ABI mismatches or wrong string encoding break all higher layers.
- **Study notes**: Do not hand-edit; inspect generation inputs in `hcn.go` for authoritative syscall declarations.

