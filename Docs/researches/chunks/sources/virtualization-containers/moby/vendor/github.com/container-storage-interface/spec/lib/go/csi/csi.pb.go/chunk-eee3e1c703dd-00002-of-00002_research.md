### CHUNK Notes: `csi.pb.go` (Node gRPC bindings, partial)

- **Purpose**
  - This chunk is generated Go gRPC glue for CSI `csi.v1.Node` service.
  - It defines both client-side RPC invocations and server-side registration/dispatch for node-level volume lifecycle operations.

- **Important symbols / configuration**
  - `type NodeClient interface` and `type nodeClient struct { cc *grpc.ClientConn }`
  - `NewNodeClient(cc)` constructor.
  - Client RPC wrappers using `cc.Invoke(...)` with fixed full-method names:
    - `/csi.v1.Node/NodeStageVolume`
    - `/csi.v1.Node/NodeUnstageVolume`
    - `/csi.v1.Node/NodePublishVolume`
    - `/csi.v1.Node/NodeUnpublishVolume`
    - `/csi.v1.Node/NodeGetVolumeStats`
    - `/csi.v1.Node/NodeExpandVolume`
    - `/csi.v1.Node/NodeGetCapabilities`
    - `/csi.v1.Node/NodeGetInfo`
  - `type NodeServer interface` defines required server handlers.
  - `UnimplementedNodeServer` provides forward-compatible defaults returning `codes.Unimplemented`.
  - `RegisterNodeServer` + per-method `_Node_*_Handler` functions wire decoding, interceptor chaining, and type assertions.
  - `_Node_serviceDesc` declares `ServiceName: "csi.v1.Node"` and `Metadata: "github.com/container-storage-interface/spec/csi.proto"`.

- **Dependencies**
  - `google.golang.org/grpc` (`ClientConn`, `Server`, interceptors, service descriptors).
  - `context` for request scoping/cancellation.
  - gRPC status/codes for unimplemented defaults.
  - Request/response message types generated elsewhere in the same `csi.pb.go`.

- **Integration role**
  - Acts as transport adapter between CSI business logic implementations and gRPC runtime.
  - In Moby’s vendored CSI spec, this is foundational for plugin communication at the node service boundary.

- **Risks / gotchas**
  - Generated vendor code: manual edits are fragile and will be overwritten on regen/vendor update.
  - Proto/runtime version skew can break compatibility (method set/signatures/service names must match peer).
  - Embedding `UnimplementedNodeServer` without overriding methods yields runtime `Unimplemented` responses.
  - Method-name string mismatches (if altered externally) would fail RPC routing.

- **Study notes**
  - Read this with the `.proto` (`spec/csi.proto`) to map transport stubs to contract semantics.
  - For behavior analysis, inspect concrete `NodeServer` implementations elsewhere; this chunk only provides plumbing.
  - Compare with other service sections (Controller/Identity) in the same generated file for consistent patterns.
