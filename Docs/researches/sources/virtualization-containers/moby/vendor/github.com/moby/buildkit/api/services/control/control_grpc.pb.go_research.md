# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/api/services/control/control_grpc.pb.go

Source group: `group-033530-84d72e5151bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/api/services/control/control.pb.go`

- **Purpose**
  - Generated Go protobuf bindings for BuildKit `Control` API messages/enums/service descriptor (`moby.buildkit.v1`).
  - Encodes schema-level compatibility contract used by clients/servers and wire serialization.

- **Important symbols/config**
  - Enum: `BuildHistoryEventType` (`STARTED`, `COMPLETE`, `DELETED`).
  - Core request/response models: `SolveRequest`, `SolveResponse`, `StatusResponse`, `BuildHistoryRecord`, `CacheOptions`, `Exporter`, `Descriptor`, `BuildResultInfo`.
  - Compatibility/deprecation fields preserved in schema (`ExporterDeprecated`, `ExportRefDeprecated`, `Parent`, etc.).
  - Descriptor globals: `File_github_com_moby_buildkit_api_services_control_control_proto`, raw descriptor gzip helpers, `depIdxs`.

- **Dependencies**
  - External proto types: `google.protobuf.Timestamp`, `google.rpc.Status`.
  - BuildKit internals: `solver/pb` (`Definition`, `ProgressGroup`, `SourceInfo`, `Range`), `sourcepolicy/pb.Policy`, `api/types` (`WorkerRecord`, `BuildkitVersion`).
  - Protobuf runtime: `protoreflect`, `protoimpl`, `unsafe`, `sync`.

- **Integration role**
  - Used by generated gRPC stubs and any code marshaling/unmarshaling Control API payloads.
  - The raw descriptor includes service/method metadata consumed by reflection/tooling and runtime type registration.

- **Risks**
  - Generated/vendor file: manual edits will be overwritten and can desync from `control.proto`.
  - Mixed legacy/new fields can cause ambiguous behavior if both are set (`Exporter*Deprecated` vs `Exporters`, cache deprecated vs new entries).
  - `CompatibilityVersion` and history fields imply cross-version behavior sensitivity.

- **Study notes**
  - Treat as derived artifact; primary semantics live in `control.proto`.
  - For behavior questions, trace consumers of specific fields in BuildKit server/client code, especially deprecated migration paths.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/api/services/control/control.proto`

- **Purpose**
  - Source-of-truth protobuf schema for BuildKit Control gRPC service: build solve, status streaming, prune/disk usage, worker info, and build history APIs.

- **Important symbols/config**
  - Service RPCs:
    - Unary: `DiskUsage`, `Solve`, `ListWorkers`, `Info`, `UpdateBuildHistory`.
    - Streaming: `Prune` (server stream), `Status` (server stream), `Session` (bidi), `ListenBuildHistory` (server stream).
  - Build orchestration models: `SolveRequest`, `CacheOptions`, `Exporter`.
  - Execution telemetry models: `Vertex`, `VertexStatus`, `VertexLog`, `VertexWarning`.
  - Build history models: `BuildHistoryRequest/Event/Record`, `UpdateBuildHistoryRequest`, `BuildResultInfo`.
  - Versioning/deprecation strategy is explicit in comments (legacy exporter/cache fields retained for compatibility).

- **Dependencies**
  - Imports BuildKit-specific protos (`worker.proto`, `ops.proto`, `policy.proto`) and Google protos (`timestamp`, `status`).
  - `go_package` binds generated Go package path/name.

- **Integration role**
  - Canonical API contract between BuildKit daemon and clients (e.g., build frontends/CLI integrations).
  - Drives codegen for both message structs (`control.pb.go`) and gRPC stubs (`control_grpc.pb.go`).

- **Risks**
  - Backward-compat burden: deprecated fields still active in wire contract.
  - Loose map/string-heavy configs (`Attrs`, `FrontendAttrs`) shift validation burden to runtime.
  - Streaming RPCs require careful client/server lifecycle handling (timeouts, cancellation, partial streams).

- **Study notes**
  - Read comments around deprecated fields first; they define migration behavior expected in implementations.
  - Build history area is rich and likely newer; pay attention to `Result` vs `Results`, trace/log descriptors, and pin/finalize/delete flow.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/api/services/control/control_grpc.pb.go`

- **Purpose**
  - Generated gRPC client/server glue for `Control` service using `google.golang.org/grpc` generic stream APIs.

- **Important symbols/config**
  - Method constants: `Control_*_FullMethodName`.
  - Client interface/impl: `ControlClient`, `NewControlClient`, per-RPC wrappers (`Invoke` or `NewStream`).
  - Server interface: `ControlServer`, `UnimplementedControlServer`, `UnsafeControlServer`.
  - Registration/dispatch: `RegisterControlServer`, handler funcs, `Control_ServiceDesc`.
  - Stream alias compatibility types retained for older non-generic names.

- **Dependencies**
  - gRPC core packages: `grpc`, `codes`, `status`, plus `context`.
  - Requires gRPC-Go v1.64+ (`grpc.SupportPackageIsVersion9`).

- **Integration role**
  - Runtime transport layer binding proto messages to RPC method handlers.
  - Defines exactly which methods are unary vs streaming in service descriptor.
  - Enforces forward-compat embedding pattern via `UnimplementedControlServer`.

- **Risks**
  - Generated/vendor file; editing is fragile and non-portable.
  - Server implementations that do not embed `UnimplementedControlServer` correctly can break forward compatibility.
  - Streaming handlers (`Prune`, `Status`, `Session`, `ListenBuildHistory`) are operationally sensitive to backpressure/cancellation handling outside this generated layer.

- **Study notes**
  - Use this file to confirm transport semantics and method names, not business logic.
  - When debugging RPC behavior, pair this with `control.proto` and concrete server implementations.

