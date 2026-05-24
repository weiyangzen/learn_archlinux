# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/zsyscall_windows.go

Source group: `group-032911-2bcdcbddf2a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/doc.go`
- Purpose: Package marker only (`package hns`), no package docs despite filename.
- Important symbols/configuration: None.
- Dependencies: None.
- Integration role: Keeps Go package structure valid for directory-level docs/extensions.
- Risks: No behavioral risk; missing package comment may reduce generated-doc clarity.
- Study notes: Treat as placeholder.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/hns.go`
- Purpose: Core package-level glue for HNS syscall binding and domain-specific not-found errors.
- Important symbols/configuration:
  - `//go:generate ... mkwinsyscall ... hns.go` generates Windows syscall wrapper.
  - `//sys _hnsCall(...) = vmcompute.HNSCall?` declares binding target.
  - `EndpointNotFoundError`, `NetworkNotFoundError`.
- Dependencies: `fmt`; generated code depends on `vmcompute.dll` entrypoint.
- Integration role: Provides common error types used by endpoint/network lookup helpers and declares syscall contract consumed by `hnsfuncs.go`.
- Risks:
  - Error matching is string-based elsewhere; these typed errors are not consistently used for all “not found” paths.
- Study notes: Read alongside `zsyscall_windows.go` to understand full call chain from Go to `HNSCall`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/hnsaccelnet.go`
- Purpose: Wrapper for HNS `/accelnet/` API to manage NNV management MAC exclusion list.
- Important symbols/configuration:
  - `HNSNnvManagementMacAddress`, `HNSNnvManagementMacList`.
  - `HNSNnvManagementMacRequest(method, path, request)`.
  - CRUD-style helpers: `Set`, `GetNnvManagementMacAddressList`, `DeleteNnvManagementMacAddressList`.
  - Build tag: `//go:build windows`.
- Dependencies: `encoding/json`, `github.com/sirupsen/logrus`, internal `hnsCall`.
- Integration role: Specialized extension path on top of generic HNS call transport.
- Risks:
  - Path composition uses `"/accelnet/"+path`; callers must avoid malformed path fragments.
  - Logging prints MAC list in debug (potential sensitive infra metadata).
- Study notes: Compare request/response shape with HNS API expectations; method names imply full list replacement semantics on `Set`.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/hnsendpoint.go`
- Purpose: Endpoint model and operations (query/create/update/delete, policy application, attach/detach to container/host/VM, stats).
- Important symbols/configuration:
  - `EndpointState` enum with lifecycle states and `String()`.
  - `HNSEndpoint` struct: network identity, IP/MAC, DNS, policy raw JSON, state, namespace, shared containers.
  - `SystemType` enum: `Container`, `VirtualMachine`, `Host`.
  - Attach request/response structs and `EndpointStats`.
  - APIs: `HNSEndpointRequest`, `HNSListEndpointRequest`, `GetHNSEndpointByID/Name`, `IsAttached`, `Create/Delete/Update`, `ApplyACLPolicy`, `ApplyProxyPolicy`, attach/detach methods.
- Dependencies: `encoding/json`, `net`, `strings`, `logrus`, internal types (`ACLPolicy`, `ProxyPolicy`, `Namespace`) and `hnsCall`.
- Integration role: Main high-level endpoint control surface used by higher networking layers.
- Risks:
  - `EndpointState.String()` indexes fixed array by enum value; unexpected value can panic.
  - `IsAttached` uses case-insensitive substring search over raw JSON text; can produce false positives.
  - `Apply*Policy` appends policies then updates; repeated calls can duplicate policy entries.
  - Typo `EndpointResquestResponse` is harmless but signals API roughness.
- Study notes: Track semantic differences between `Update()` (`POST /endpoints/{id}`) and attach/detach subpaths; both rely on HNS-side validation.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/hnsfuncs.go`
- Purpose: Shared transport layer for HNS calls, including syscall invocation, response parsing, success/error normalization.
- Important symbols/configuration:
  - `hnsCallRawResponse`: invokes `_hnsCall`, wraps errors via `hcserror.New`, decodes top-level `hnsResponse`.
  - `hnsCall`: validates `Success`, unmarshals `Output` into caller-provided object.
- Dependencies: `encoding/json`, `fmt`, `github.com/Microsoft/hcsshim/internal/hcserror`, `github.com/Microsoft/hcsshim/internal/interop`, `logrus`.
- Integration role: Central plumbing used by nearly every file in this package.
- Risks:
  - Errors from HNS are returned as formatted strings (`hns failed with error : ...`), limiting structured handling.
  - Debug logging includes raw request and network response payloads.
- Study notes: `interop.ConvertAndFreeCoTaskMemString` is key for memory ownership from Windows API.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/hnsglobals.go`
- Purpose: Fetch global HNS version and expose version constants used for feature gating.
- Important symbols/configuration:
  - `HNSGlobals`, `HNSVersion`.
  - `HNSVersion1803 = {Major:7, Minor:2}`.
  - `GetHNSGlobals()` -> `GET /globals/version`.
- Dependencies: internal `hnsCall`.
- Integration role: Supplies version info used by `hnssupport.go` capability detection.
- Risks:
  - Hardcoded version threshold may age as APIs evolve.
- Study notes: Version probing failure is treated non-fatally in feature detection layer.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/hnsnetwork.go`
- Purpose: Network model and lifecycle operations; endpoint creation helpers scoped to network.
- Important symbols/configuration:
  - `Subnet`, `MacPool`, `HNSNetwork`.
  - Package-local `hnsResponse` envelope type (`Success`, `Error`, `Output`).
  - APIs: `HNSNetworkRequest`, `HNSListNetworkRequest`, `GetHNSNetworkByID/Name`, `Create/Delete`, `NewEndpoint`, `CreateEndpoint`, `CreateRemoteEndpoint`.
  - Validation: subnet with `AddressPrefix` requires `GatewayAddress` on create.
- Dependencies: `encoding/json`, `errors`, `net`, `logrus`, internal `hnsCall`.
- Integration role: Primary HNS network abstraction and source of endpoint-network association.
- Risks:
  - Network name lookup is linear scan over full list.
  - `NewEndpoint` uses `string(macAddress)` (raw bytes string), which may not match canonical MAC text format expected by APIs/users.
- Study notes: `hnsResponse` type here is consumed by `hnsfuncs.go`; package-level sharing is implicit.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/hnspolicy.go`
- Purpose: Policy schema definitions for NAT/ACL/VLAN/VSID/route/proxy and related enums.
- Important symbols/configuration:
  - `PolicyType` constants (`NAT`, `ACL`, `ROUTE`, `PROXY`, etc.).
  - Policy structs: `NatPolicy`, `QosPolicy`, `IsolationPolicy`, `VlanPolicy`, `VsidPolicy`, `PaPolicy`, `OutboundNatPolicy`, `ProxyPolicy`, `ACLPolicy`, base `Policy`.
  - ACL enums: `ActionType`, `DirectionType`, `RuleType`.
- Dependencies: None beyond package scope.
- Integration role: Shared payload contracts serialized into `json.RawMessage` across endpoint/network/policy-list operations.
- Risks:
  - Mixed JSON tagging (some fields untagged) can cause inconsistent casing/serialization.
  - `OutboundNatPolicy` embeds `Policy` while others use explicit `Type`; requires careful construction consistency.
- Study notes: Map these structs to actual HNS policy JSON to confirm optional/required fields in your target Windows version.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/hnspolicylist.go`
- Purpose: CRUD and helper builders for HNS policy lists, including load balancer and route policies.
- Important symbols/configuration:
  - Policy structs: `RoutePolicy`, `LBPolicy`, `ELBPolicy`.
  - `PolicyList` with `EndpointReferences` and raw `Policies`.
  - APIs: `HNSPolicyListRequest`, `HNSListPolicyListRequest`, `PolicyListRequest`, `GetPolicyListByID`, `Create/Delete`, `AddEndpoint/RemoveEndpoint`, `AddLoadBalancer`, `AddRoute`.
- Dependencies: `encoding/json`, `logrus`, internal `hnsCall`, endpoint types.
- Integration role: Binds policy objects to sets of endpoints via HNS policylists.
- Risks:
  - `AddEndpoint`/`RemoveEndpoint` delete then recreate list; operation is non-atomic and can race/fail mid-update.
  - Duplicate API wrappers (`HNSPolicyListRequest` vs `PolicyListRequest`) increase maintenance noise.
  - No de-duplication for endpoint references.
- Study notes: Endpoint reference format is path-like (`/endpoints/{id}`), not raw ID; callers must preserve this convention.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/hnssupport.go`
- Purpose: Capability detection layer for HNS features, currently ACL-focused.
- Important symbols/configuration:
  - `HNSSupportedFeatures` and nested `HNSAclFeatures`.
  - `GetHNSSupportedFeatures()` reads globals and gates features at `HNSVersion1803`.
  - `isHNSFeatureSupported(current, min)`.
- Dependencies: `logrus`, `GetHNSGlobals()`.
- Integration role: Centralized feature flags for callers that need version-aware behavior.
- Risks:
  - On version-fetch failure, silently returns all-false (by design), which may hide transient failures as “unsupported.”
  - Field name `AclNoHostRulePriority` maps to JSON tag `AclHostRulePriority` (name/tag mismatch can confuse consumers).
- Study notes: Feature matrix is static; extend with new version constants as platform evolves.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/namespace.go`
- Purpose: Manage HNS namespaces and endpoint membership via namespace resources.
- Important symbols/configuration:
  - Request/resource structs: `namespaceRequest`, `namespaceEndpointRequest`, `NamespaceResource`, `namespaceResourceRequest`.
  - `Namespace` struct with `ResourceList`, `CompartmentId`.
  - Core helper `issueNamespaceRequest(id, method, subpath, request)`.
  - APIs: `CreateNamespace`, `RemoveNamespace`, `GetNamespaceEndpoints`, `AddNamespaceEndpoint`, `RemoveNamespaceEndpoint`.
- Dependencies: `encoding/json`, `fmt`, `os`, `path`, `strings`, internal `hnsCall`.
- Integration role: Bridges endpoint lifecycle with namespace isolation/compartment logic.
- Risks:
  - Not-found handling relies on substring `"Element not found."` in error text; brittle to message changes/localization.
  - `path.Join` may normalize slashes in ways that depend on input cleanliness.
- Study notes: Resource operations use subpaths `addresource`/`removeresource`; endpoint IDs are wrapped in `{"Id": ...}` payload.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hns/zsyscall_windows.go`
- Purpose: Generated Windows syscall bridge implementing `_hnsCall` via `vmcompute.dll!HNSCall`.
- Important symbols/configuration:
  - Generated notice; do not edit manually.
  - DLL/proc loaders: `modvmcompute`, `procHNSCall`.
  - `_hnsCall` converts Go strings to UTF-16 pointers; `__hnsCall` invokes `syscall.SyscallN`.
  - HRESULT-to-errno conversion logic.
- Dependencies: `syscall`, `unsafe`, `golang.org/x/sys/windows`.
- Integration role: Lowest-level boundary from Go package methods to Windows HNS API.
- Risks:
  - Runtime failure if `vmcompute.dll`/`HNSCall` unavailable.
  - Error mapping compresses some HRESULT space into `syscall.Errno`, potentially losing detail.
- Study notes: Regenerate via `go generate` when syscall signature changes in `hns.go`.

