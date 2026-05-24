# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/remote/api/api.go

Source group: `group-032543-b7a9ebd3f83e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/remote/api/api.go`

**Purpose**
Defines the wire-level request/response DTOs for Docker libnetwork’s remote network driver protocol. This is a schema/contract file, not behavior logic.

**Important symbols and configuration**
- `Response{Err string}` + `GetError()` is the common error envelope embedded in all responses.
- Capability handshake:
  - `GetCapabilityResponse` with `Scope`, `ConnectivityScope`, and `GwAllocChecker`.
  - `GwAllocChecker=true` signals daemon may call `GwAllocCheck` before `CreateNetworkRequest`.
- Network lifecycle payloads:
  - `AllocateNetworkRequest/Response`, `FreeNetworkRequest/Response`
  - `CreateNetworkRequest/Response`, `DeleteNetworkRequest/Response`
- Endpoint lifecycle payloads:
  - `CreateEndpoint*`, `DeleteEndpoint*`, `EndpointInfo*`
  - `JoinRequest/JoinResponse`, `LeaveRequest/LeaveResponse`
- Connectivity hooks:
  - `ProgramExternalConnectivity*`, `RevokeExternalConnectivity*`
- Discovery path:
  - `DiscoveryNotification`, `DiscoveryResponse`
- Mixed option/value typing:
  - Some `Options` are `map[string]string` (allocate path), others `map[string]any` (create/join/connectivity paths).

**Dependencies**
- `discoverapi` for `DiscoveryType`
- `driverapi` for IPAM (`driverapi.IPAMData`)
- `types` for routing enum (`types.RouteType`)
- Go `net` for `IPNet` and `HardwareAddr`

**Integration role**
Acts as the shared schema between libnetwork and remote plugins (typically JSON over plugin RPC/HTTP). It bridges internal libnetwork concepts (IPAM data, route types, discovery events) to external driver implementations.

**Risks / sharp edges**
- Contract drift/version skew: plugins and daemon must agree on field names/types.
- `map[string]any` and `DiscoveryData any` reduce type safety; runtime decode mismatches are possible.
- Inconsistent `Options` typing (`string` vs `any`) can cause subtle plugin parsing bugs.
- `Response.Err` is string-based, so structured error metadata is not preserved.
- `Interface` uses `net.IPNet`/`HardwareAddr`; if serialized directly, encoding expectations must be consistent.

**Study notes**
- Read alongside remote driver client/server handlers to see exact endpoint names and JSON marshaling behavior.
- Trace lifecycle order: capability -> (optional gw alloc check) -> network create -> endpoint create -> join -> connectivity hooks.
- Verify how `RouteType`, `StaticRoute`, and gateway flags are consumed in sandbox setup.

