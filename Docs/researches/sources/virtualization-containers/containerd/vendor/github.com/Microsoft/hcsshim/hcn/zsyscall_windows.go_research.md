# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/zsyscall_windows.go

Source group: `group-028657-e0629bacaf32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/doc.go`
- **Purpose:** Package-level doc for `hcn`; defines scope as Windows Host Compute Networking shim (HCN, formerly HNS pre-RS5).
- **Important symbols/configuration:** Only package declaration; no runtime logic.
- **Dependencies:** None.
- **Integration role:** Entry-point documentation for the vendor package used by Windows container networking paths.
- **Risks:** None in code; risk is conceptual confusion between HNS v1 and HCN v2 naming.
- **Study notes:** Treat this as context for the rest of the package, not behavior.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/hcn.go`
- **Purpose:** Core API surface and shared types/constants for HCN/HNS; declares all Windows syscall bindings consumed elsewhere.
- **Important symbols/configuration:** `//sys` declarations for network/endpoint/namespace/load balancer/route CRUD; `HostComputeQuery`; `RequestType`; feature-gate helpers like `V2ApiSupported`, `DSRSupported`, etc.; default schema query is `{Major:2, Minor:0}`.
- **Dependencies:** `syscall`, JSON, `go-winio/guid`; `GetCachedSupportedFeatures()` from `hcnsupport.go`.
- **Integration role:** Central contract layer that all resource-specific files call into.
- **Risks:** Feature checks rely on cached global capability detection; if host capability probing fails, many higher-level ops may be blocked; hardcoded schema defaults may miss future schema evolution.
- **Study notes:** Track this file first to understand handle types (`hcnNetwork`, etc.) and feature-gating idioms.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/hcnendpoint.go`
- **Purpose:** Endpoint model plus CRUD/list/query/modify and namespace attach/detach helpers.
- **Important symbols/configuration:** `HostComputeEndpoint`, `ModifyEndpointSettingRequest`, `EndpointFlagsRemoteEndpoint`, `ApplyPolicy`, `NamespaceAttach/Detach`.
- **Dependencies:** HCN syscalls, `interop.ConvertAndFreeCoTaskMemString`, GUID parsing, `logrus`, namespace helpers in `hcnnamespace.go`.
- **Integration role:** Used to create pod/container NIC endpoints, apply endpoint policies (ACL/NAT/etc.), and bind endpoints into namespaces.
- **Risks:** Open/query/close sequences are manual and repeated; failures mid-flow could leave handles open in edge cases; `GetEndpointByID/Name` takes first match only.
- **Study notes:** Query path is enumerate GUIDs then open each endpoint; this is potentially expensive and important for scale behavior analysis.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/hcnerrors.go`
- **Purpose:** Error normalization layer for HCN/HNS calls and shim-level not-found/invalid-ID errors.
- **Important symbols/configuration:** `checkForErrors`, `HcnError`, `ErrorCode`, `IsElementNotFoundError`, `IsNotFoundError`, resource-specific `*NotFoundError` types.
- **Dependencies:** `windows` error constants, internal `hcserror`, `hcs`, `interop`, `logrus`.
- **Integration role:** Common error path used by all CRUD wrappers; converts HRESULT/result-buffer content into structured Go errors.
- **Risks:** Any non-empty result buffer is treated as error even if `hr==nil`; depends on HCN response conventions; mixed typed/value error handling needs care.
- **Study notes:** `IsNotFoundError` manually checks each concrete type due to Go `errors.As` interface-loop caveat.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/hcnglobals.go`
- **Purpose:** Global version query and version-range feature matrices for HNS/HCN capabilities.
- **Important symbols/configuration:** `Version`, `VersionRange(s)`, many feature version ranges (`DSRVersion`, `L4ProxyPolicyVersion`, etc.); `hnsCall("GET", "/globals/version", ...)`.
- **Dependencies:** Legacy HNS v1 path via `_hnsCall`, JSON, `interop`, `hcserror`, `logrus`.
- **Integration role:** Source of truth for host capability gating consumed in `hcnsupport.go` and support-check helpers.
- **Risks:** Version tables are static and can drift from platform behavior; HNS call parsing assumes specific response schema (`Success/Error/Output`).
- **Study notes:** This bridges old HNS API and newer HCN feature detection; important for backward-compatibility logic.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/hcnloadbalancer.go`
- **Purpose:** Load balancer model with CRUD, query helpers, update path, and endpoint membership convenience methods.
- **Important symbols/configuration:** `HostComputeLoadBalancer`, `LoadBalancerPortMapping`, `LoadBalancerFlags` (DSR/IPv6), `LoadBalancerPortMappingFlags`, `Update`, `AddLoadBalancer`.
- **Dependencies:** HCN load-balancer syscalls, GUID parsing, JSON, `interop`, `logrus`.
- **Integration role:** Implements Windows software LB setup for service/NodePort-style flows in higher networking layers.
- **Risks:** `AddEndpoint`/`RemoveEndpoint` delete and recreate LB instead of in-place modify; this can cause transient disruption/race windows.
- **Study notes:** There are both `Update` (modify syscall) and delete-recreate helpers; callers must choose semantics carefully.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/hcnnamespace.go`
- **Purpose:** Namespace (network compartment) model plus CRUD, endpoint/container association, and guest namespace sync with shim/registry state.
- **Important symbols/configuration:** `HostComputeNamespace`, `NamespaceType*`, `ModifyNamespaceSettingRequest`, `Sync()`, `AddNamespaceEndpoint`, `RemoveNamespaceEndpoint`.
- **Dependencies:** HCN namespace syscalls, `icni` persisted namespace config, `regstate`, `runhcs`, `syscall`, `os`, `logrus`.
- **Integration role:** Connects networking namespace state to sandbox/container lifecycle, especially guest UVM sync.
- **Risks:** `Sync` silently ignores some missing-state conditions by design; pipe-not-found path removes persisted config; behavior is intentionally best-effort and may hide transient failures.
- **Study notes:** `Sync` only acts for `NamespaceTypeGuest`; host namespaces rely on implicit sync during endpoint add.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/hcnnetwork.go`
- **Purpose:** Network model and lifecycle management, including validation, policy mutation, and endpoint creation on a network.
- **Important symbols/configuration:** `HostComputeNetwork`, `NetworkType` constants, `NetworkFlags`, `ModifyNetworkSettingRequest`, policy add/remove, `CreateRemoteEndpoint`.
- **Dependencies:** HCN network syscalls, GUID parsing, JSON, `interop`, `logrus`.
- **Integration role:** Primary object for creating virtual networks (NAT/Transparent/Overlay/etc.) and attaching endpoints.
- **Risks:** `Create` enforces default-gateway route checks and can reject partially specified IPAM; NAT type is defaulted pre-unmarshal because API may omit it, which can mask malformed outputs.
- **Study notes:** Same enumerate-by-ID-then-open pattern as other resources; useful to profile for large network counts.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/hcnpolicy.go`
- **Purpose:** Type catalog for endpoint/network/subnet policy enums and policy payload structs.
- **Important symbols/configuration:** `EndpointPolicyType`, `NetworkPolicyType`, `SubnetPolicyType`, ACL/L4Proxy/NAT/VXLAN/SetPolicy/TierAcl payload types.
- **Dependencies:** JSON only.
- **Integration role:** Shared schema definitions used when marshaling policy settings into `Modify*SettingRequest` calls.
- **Risks:** Mostly compile-time schema; risk is mismatch with platform-accepted JSON fields/enum strings across Windows versions.
- **Study notes:** Keep side-by-side with feature gates in `hcnglobals.go`/`hcnsupport.go` to avoid applying unsupported policy types.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/hcnroute.go`
- **Purpose:** SDN route object lifecycle, list/query helpers, and endpoint membership operations.
- **Important symbols/configuration:** `HostComputeRoute`, `AddRoute`, `AddEndpoint`, `RemoveEndpoint`, internal CRUD helpers.
- **Dependencies:** HCN route syscalls, GUID parsing, JSON, `interop`, `logrus`.
- **Integration role:** Programs route objects associated with endpoints for SDN/overlay scenarios.
- **Risks:** No true modify flow exposed for endpoint membership; helper methods perform delete-recreate, introducing disruption/race risk; `RemoveEndpoint` index handling assumes endpoint exists.
- **Study notes:** `Delete` tolerates missing route by checking existence first; this yields idempotent-ish behavior.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/hcnsupport.go`
- **Purpose:** Computes and caches host-supported HCN features from global version info.
- **Important symbols/configuration:** `SupportedFeatures`, `GetCachedSupportedFeatures` (`sync.Once`), `getSupportedFeatures`, `isFeatureSupported`, `isFeatureInRange`.
- **Dependencies:** `sync`, `pkg/errors`, `logrus`, internal logger, `GetGlobals()` and version ranges from `hcnglobals.go`.
- **Integration role:** Backing layer for all `*Supported()` guards in `hcn.go`; prevents repeated expensive capability checks.
- **Risks:** Cache is process-lifetime and never refreshed; if environment changes post-start, feature view can become stale.
- **Study notes:** Failure is expected on older builds; code intentionally logs and returns all-false features in deprecated path.

## `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/hcn/zsyscall_windows.go`
- **Purpose:** Generated low-level Windows syscall wrappers for HCN/HNS procedures in `computenetwork.dll`, `vmcompute.dll`, `iphlpapi.dll`.
- **Important symbols/configuration:** `procHcn*` lazy bindings; wrappers converting Go strings to UTF-16; HRESULT-to-`syscall.Errno` normalization.
- **Dependencies:** `golang.org/x/sys/windows`, `syscall`, `unsafe`; generated from `mkwinsyscall`.
- **Integration role:** Execution substrate beneath all higher-level CRUD helpers in this package.
- **Risks:** Generated file should not be edited manually; `.Find()` and syscall conventions are Windows-version sensitive; errors depend on HRESULT bit-masking logic.
- **Study notes:** If adding/removing API calls, update `//sys` lines in `hcn.go` then regenerate; this file is authoritative for call signatures.

