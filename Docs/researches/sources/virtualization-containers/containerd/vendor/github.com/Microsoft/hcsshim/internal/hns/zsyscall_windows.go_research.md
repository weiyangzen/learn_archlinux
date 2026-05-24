# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/zsyscall_windows.go

Source group: `group-028664-3cd03acfacad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/doc.go`
- **Purpose:** Package marker only (`package hns`); no package docs included here.
- **Important symbols/config:** None.
- **Dependencies:** None directly.
- **Integration role:** Keeps the `hns` package compilable as part of vendored `hcsshim`.
- **Risks:** Missing high-level package documentation increases onboarding cost.
- **Study notes:** Treat this as a placeholder; behavior is defined in sibling files.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/hns.go`
- **Purpose:** Core declarations for HNS syscall binding and package-level “not found” error types.
- **Important symbols/config:** `_hnsCall` syscall declaration; `EndpointNotFoundError`; `NetworkNotFoundError`; `go:generate` directive for `mkwinsyscall`.
- **Dependencies:** `fmt`; generated syscall shim (`zsyscall_windows.go`); Windows `vmcompute!HNSCall`.
- **Integration role:** Defines low-level entrypoint contract used by all higher-level request wrappers.
- **Risks:** Error matching elsewhere may rely on exact message text; generated syscall coupling means regeneration drift can break runtime calls.
- **Study notes:** Understand `_hnsCall` signature first; most package behavior funnels through it.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/hnsaccelnet.go`
- **Purpose:** Manage accelnet NNV management MAC exclusion list via HNS endpoints.
- **Important symbols/config:** `HNSNnvManagementMacAddress`, `HNSNnvManagementMacList`, `HNSNnvManagementMacRequest`, `Set/Get/Delete` helpers; path prefix `"/accelnet/"`.
- **Dependencies:** `encoding/json`, `logrus`, internal `hnsCall`.
- **Integration role:** Specialized API surface for VF reassignment exclusion workflows.
- **Risks:** API path/version assumptions are hardcoded; no explicit validation of MAC format.
- **Study notes:** Compare with caller expectations around idempotency for `Set`/`Delete`.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/hnsendpoint.go`
- **Purpose:** Model and lifecycle operations for HNS endpoints, including attach/detach across container/host/VM contexts.
- **Important symbols/config:** `EndpointState` enum; `HNSEndpoint`; `SystemType` (`Container`, `VirtualMachine`, `Host`); request/response structs; CRUD and policy application methods; stats (`/endpointstats/{id}`).
- **Dependencies:** `encoding/json`, `net`, `strings`, `logrus`, internal `hnsCall`, policy types from `hnspolicy.go`.
- **Integration role:** Central endpoint orchestration layer used by network creation and policy list workflows.
- **Risks:** `EndpointState.String()` indexes fixed array (unsafe for out-of-range values); `GetHNSEndpointByName` is O(n) list scan; attach check uses case-insensitive substring search on raw JSON-like blob (false positive risk).
- **Study notes:** Focus on how `Policies []json.RawMessage` is appended then `Update` posted; this is key to ACL/proxy behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/hnsfuncs.go`
- **Purpose:** Shared request pipeline: raw syscall response handling + structured HNS success/output decoding.
- **Important symbols/config:** `hnsCallRawResponse`; `hnsCall`; wraps errors with `hcserror.New` and `%w`; checks `hnsresponse.Success`.
- **Dependencies:** `encoding/json`, `fmt`, `github.com/Microsoft/hcsshim/internal/hcserror`, `.../interop`, `logrus`.
- **Integration role:** Single choke point for nearly all HNS API operations in this package.
- **Risks:** Error typing is flattened to formatted errors (harder machine matching); logs may include raw request/response payloads.
- **Study notes:** This is the best place to instrument retries/telemetry if needed package-wide.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/hnsglobals.go`
- **Purpose:** Query HNS global version info.
- **Important symbols/config:** `HNSGlobals`, `HNSVersion`, constant `HNSVersion1803={7,2}`, `GetHNSGlobals()`.
- **Dependencies:** internal `hnsCall`.
- **Integration role:** Version gate source for feature-detection logic (`hnssupport.go`).
- **Risks:** Single endpoint assumption (`/globals/version`); if unavailable callers fall back to defaults.
- **Study notes:** Version schema is minimal (major/minor only), no build/revision granularity.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/hnsnetwork.go`
- **Purpose:** Network object model and network-level CRUD/endpoint helpers.
- **Important symbols/config:** `Subnet`, `MacPool`, `HNSNetwork`, internal `hnsResponse` envelope type, `HNSNetworkRequest`, list/get-by-name, `Create/Delete`, endpoint creation helpers.
- **Dependencies:** `encoding/json`, `errors`, `net`, `logrus`, internal `hnsCall`, `HNSEndpoint`.
- **Integration role:** Network provisioning surface for container runtime networking setup.
- **Risks:** Create validation only checks gateway presence when prefix exists; `MacAddress: string(macAddress)` may serialize bytes directly rather than canonical MAC text expectation depending on caller input type formatting.
- **Study notes:** `hnsResponse` definition lives here but is consumed in `hnsfuncs.go`, so cross-file coupling is implicit.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/hnspolicy.go`
- **Purpose:** Policy schema definitions (NAT/ACL/VLAN/VSID/PA/Proxy/OutboundNAT/etc.) used in endpoint/network/policy-list payloads.
- **Important symbols/config:** `PolicyType` constants; `ACLPolicy` + `ActionType`/`DirectionType`/`RuleType`; shared `Policy` base.
- **Dependencies:** No imports; purely types.
- **Integration role:** Canonical JSON payload structures for HNS policy operations.
- **Risks:** Mixed use of explicit JSON tags and implicit field names; typo-prone constant names must exactly match HNS API strings.
- **Study notes:** Track compatibility of fields like `Protocols`, port ranges, and rule priority against `HNSSupportedFeatures`.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/hnspolicylist.go`
- **Purpose:** Manage HNS policy lists and compose route/load-balancer policies bound to endpoints.
- **Important symbols/config:** `PolicyList`; `RoutePolicy`; `ELBPolicy`; CRUD/list helpers; `AddEndpoint`/`RemoveEndpoint`; `AddLoadBalancer`; `AddRoute`.
- **Dependencies:** `encoding/json`, `logrus`, internal `hnsCall`, `HNSEndpoint`, policy base types.
- **Integration role:** Higher-level network policy attachment mechanism across multiple endpoints.
- **Risks:** `AddEndpoint`/`RemoveEndpoint` perform delete-then-create (non-atomic, race/window for policy loss); endpoint refs are string paths (`/endpoints/{id}`) with no validation.
- **Study notes:** Investigate whether HNS supports patch semantics to avoid destructive replace flow.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/hnssupport.go`
- **Purpose:** Runtime capability detection based on HNS version.
- **Important symbols/config:** `HNSSupportedFeatures`, `HNSAclFeatures`, `GetHNSSupportedFeatures`, `isHNSFeatureSupported`.
- **Dependencies:** `logrus`, `GetHNSGlobals`, `HNSVersion1803`.
- **Integration role:** Guards feature use in callers targeting mixed Windows builds.
- **Risks:** Current implementation sets all ACL feature flags to same threshold; future feature divergence may require per-flag versioning.
- **Study notes:** Pre-1803 failure path intentionally silent-ish (debug log + all false).

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/namespace.go`
- **Purpose:** Namespace lifecycle and namespace-resource (endpoint) membership operations.
- **Important symbols/config:** `Namespace`, `NamespaceResource`, `issueNamespaceRequest`, `CreateNamespace`, `RemoveNamespace`, `GetNamespaceEndpoints`, `AddNamespaceEndpoint`, `RemoveNamespaceEndpoint`; subpaths `addresource`/`removeresource`.
- **Dependencies:** `encoding/json`, `fmt`, `os`, `path`, `strings`, internal `hnsCall`.
- **Integration role:** Bridges endpoint objects into HNS namespace constructs for compartmentalized networking.
- **Risks:** Not-found detection relies on substring `"Element not found."` in error text; path joining behavior is platform/path-sensitive but used with URL-like fragments.
- **Study notes:** `issueNamespaceRequest` is reusable pattern; check error-shape stability from `hnsCall` before relying on `os.ErrNotExist`.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hns/zsyscall_windows.go`
- **Purpose:** Generated Windows syscall bridge to `vmcompute.dll` `HNSCall`.
- **Important symbols/config:** `modvmcompute`, `procHNSCall`, `_hnsCall` UTF-16 conversion wrapper, `__hnsCall` `SyscallN`, HRESULT-to-errno normalization.
- **Dependencies:** `syscall`, `unsafe`, `golang.org/x/sys/windows`.
- **Integration role:** Concrete low-level implementation backing `_hnsCall` declared in `hns.go`.
- **Risks:** Generated file must stay aligned with ABI; incorrect HRESULT mapping could mask root causes; Windows-only compile guard.
- **Study notes:** Do not hand-edit; regenerate via `go generate` when syscall contract changes.

