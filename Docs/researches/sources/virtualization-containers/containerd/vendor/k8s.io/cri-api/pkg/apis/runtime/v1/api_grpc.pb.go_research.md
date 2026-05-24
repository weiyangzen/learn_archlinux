# Research: sources/virtualization-containers/containerd/vendor/k8s.io/cri-api/pkg/apis/runtime/v1/api_grpc.pb.go

Source group: `group-029389-aae8d4941ff5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/k8s.io/cri-api/pkg/apis/runtime/v1/api.proto`

- **Purpose**: Canonical CRI v1 contract between kubelet and container runtime. Defines both `RuntimeService` (pod/container lifecycle, exec/attach, stats, status, events, runtime config) and `ImageService` (image lifecycle and fs info), plus all request/response/resource model messages.
- **Important symbols / configuration**
  - Services: `RuntimeService`, `ImageService`.
  - High-impact RPC families: lifecycle (`RunPodSandbox`, `CreateContainer`, `Start/Stop/Remove*`), observability (`*Stats`, `Status`, `GetContainerEvents`), streaming list endpoints (`Stream*`) gated by `CRIListStreaming`.
  - Compatibility-sensitive enums/messages: `NamespaceMode`, `SecurityProfile`, `SupplementalGroupsPolicy`, `CgroupDriver`, `Signal`, `MetricType`.
  - Security/resource fields: seccomp/apparmor profiles, user/group mappings, cgroup v2 `unified`, hugepages, `UpdatePodSandboxResources`, user namespaces/runtime handler features.
  - Contractual invariants called out in comments: idempotency of stop/remove calls, immutable annotations echoing, `PullImageResponse.image_ref` consistency across image/container status fields, static metric descriptors/runtime config expectations.
- **Dependencies**
  - Protobuf 3 + gRPC codegen target (`go_package = k8s.io/cri-api/pkg/apis/runtime/v1`).
  - Consumer/producer dependency on kubelet feature gates and KEP-defined behavior (notably CRI list streaming and image volume source semantics).
- **Integration role**
  - Upstream schema source for generated Go types and gRPC stubs (`api.pb.go`, `api_grpc.pb.go`) vendored into containerd.
  - Runtime implementations must conform exactly; kubelet behavior is built around these method semantics and field invariants.
- **Risks**
  - Contract drift risk: local edits to vendored proto without synchronized regen break wire/type compatibility.
  - Behavioral risk: ignoring idempotency/identity invariants causes kubelet reconciliation bugs.
  - Streaming risk: `Stream*` RPCs must deliver complete non-duplicated sets then EOF; partial/incomplete streams are discarded by kubelet.
  - Security misconfiguration risk in complex fields (privileged + seccomp/apparmor/userns interactions).
- **Study notes**
  - Treat comments as normative spec, not optional docs.
  - Focus first on lifecycle + status + image_ref consistency, then advanced features (metrics, checkpoint, resize, userns).
  - If researching runtime bugs, map symptoms to exact RPC guarantees in this proto before inspecting implementation.

## `sources/virtualization-containers/containerd/vendor/k8s.io/cri-api/pkg/apis/runtime/v1/api_grpc.pb.go`

- **Purpose**: Generated Go gRPC bindings for `api.proto`; provides typed client/server interfaces, method constants, handlers, and service descriptors for CRI Runtime/Image services.
- **Important symbols / configuration**
  - Method path constants: `RuntimeService_*_FullMethodName`, `ImageService_*_FullMethodName`.
  - Client constructors/interfaces: `NewRuntimeServiceClient`, `RuntimeServiceClient`, `NewImageServiceClient`, `ImageServiceClient`.
  - Server interfaces + compatibility scaffolding: `RuntimeServiceServer`, `ImageServiceServer`, `Unimplemented*Server`, `Unsafe*Server`.
  - Registration + descriptors: `RegisterRuntimeServiceServer`, `RegisterImageServiceServer`, `*_ServiceDesc`.
  - Streaming uses generic gRPC stream types (`grpc.ServerStreamingClient[...]`, `grpc.GenericServerStream[...]`), with compatibility aliases for old non-generic names.
  - Version gate: compile-time requires `grpc.SupportPackageIsVersion9` (gRPC-Go v1.64+).
- **Dependencies**
  - `google.golang.org/grpc`, `grpc/codes`, `grpc/status`, `context`.
  - Generated from the proto source (`Metadata` points to upstream `staging/src/.../api.proto` path).
- **Integration role**
  - This is the concrete API surface containerd code compiles against for CRI RPC transport.
  - Server-side runtime plugins implement these interfaces; client-side CRI callers invoke these stubs.
- **Risks**
  - **Do-not-edit** file: manual changes are overwritten on regen and can desync from proto.
  - gRPC version mismatch can fail compile due to `SupportPackageIsVersion9`.
  - Vendored regen mismatch (proto changed, stubs not regenerated) causes missing methods/signature drift.
  - Minor generated-code issues (e.g., typo in comments like “pancis”) indicate generated provenance, not logic bugs, but highlight need to trust source proto over hand edits.
- **Study notes**
  - For behavior, read `api.proto`; this file is transport glue.
  - For debugging RPC routing/interceptors, inspect `_..._Handler` functions and `ServiceDesc` method/stream registration.

## `sources/virtualization-containers/containerd/vendor/k8s.io/cri-api/pkg/apis/runtime/v1/constants.go`

- **Purpose**: Handwritten CRI shared constants for runtime conditions and CRI log format tags/stream identifiers.
- **Important symbols / configuration**
  - Runtime condition keys: `RuntimeReady`, `NetworkReady` (string values used in `RuntimeCondition.type`).
  - Log stream enum-like type/value: `LogStreamType`, `Stdout`, `Stderr`.
  - Log tagging: `LogTag`, `LogTagPartial` (`"P"`), `LogTagFull` (`"F"`), `LogTagDelimiter` (`":"`).
- **Dependencies**
  - Internal package-level dependency only (`package v1`); consumed by runtime/log parsing code elsewhere.
- **Integration role**
  - Defines canonical string literals that must match CRI status/log conventions across producers/consumers.
  - Prevents hardcoded magic strings in callers/parsers.
- **Risks**
  - String mismatch risk: divergent constants between components can break readiness interpretation or log parsing.
  - Extensibility note in comments implies current tag format is intentionally limited; adding tags requires coordinated parser changes.
- **Study notes**
  - Treat these as protocol constants, not local preferences.
  - When auditing logging/readiness bugs, verify exact constant usage before deeper runtime investigation.

