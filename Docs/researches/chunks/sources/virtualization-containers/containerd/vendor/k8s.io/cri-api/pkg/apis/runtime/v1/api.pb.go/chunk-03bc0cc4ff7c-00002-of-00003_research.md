## `sources/virtualization-containers/containerd/vendor/k8s.io/cri-api/pkg/apis/runtime/v1/api.pb.go` (chunk `00002/00003`)

### Purpose
This chunk is generated Go protobuf code for CRI v1 runtime/image/stats APIs. It defines wire-level request/response/message types plus protobuf reflection plumbing (`Reset`, `ProtoReflect`, getters), and includes a large serialized `rawDesc` for the underlying `.proto`.

### Important Symbols / Configuration
- **Image lifecycle**
  - `PullImageResponse.ImageRef` (with strict identity consistency note across `Image.id`, `Container.image_id`, etc.; semantic change noted from v1.36).
  - `RemoveImageRequest/Response`.
- **Runtime config/status**
  - `NetworkConfig`, `RuntimeConfig`, `UpdateRuntimeConfigRequest/Response`.
  - `RuntimeCondition`, `RuntimeStatus`, `StatusRequest`, `StatusResponse`.
  - Feature surfaces: `RuntimeHandlerFeatures`, `RuntimeHandler`, `RuntimeFeatures`.
- **Filesystem and resource stats**
  - `ImageFsInfoRequest/Response`, `FilesystemIdentifier`, `FilesystemUsage`, `WindowsFilesystemUsage`, `UInt64Value`.
  - `ContainerStats*` family (`ContainerStats`, `ListContainerStats*`, `StreamContainerStats*`, filters).
  - Resource breakdown types: `CpuUsage`, `MemoryUsage`, `SwapUsage`, `IoUsage`, and Windows variants.
  - PSI support: `PsiStats`, `PsiData`.
- **Operational/runtime events**
  - `ReopenContainerLogRequest/Response`.
  - `CheckpointContainerRequest/Response`.
  - `GetEventsRequest`, `ContainerEventResponse`.
- **Metrics API**
  - `ListMetricDescriptors*`, `MetricDescriptor`.
  - `List/StreamPodSandboxMetrics*`, `PodSandboxMetrics`, `ContainerMetrics`, `Metric`.
- **Runtime config discovery/update**
  - `RuntimeConfigRequest/Response`, `LinuxRuntimeConfiguration` (`CgroupDriver`).
  - `UpdatePodSandboxResourcesRequest/Response`.
- **Descriptor internals**
  - `file_*_msgTypes` indices in this chunk are roughly `111..169`.
  - Very large `file_*_rawDesc` byte blob contains proto schema encoding.

### Dependencies
- Direct protobuf runtime deps:
  - `google.golang.org/protobuf/runtime/protoimpl`
  - `google.golang.org/protobuf/reflect/protoreflect`
- Cross-type dependencies inside same generated file:
  - Reuses many previously defined CRI types (`ImageSpec`, `PodSandboxConfig`, `PodSandboxStatus`, `ContainerStatus`, `LinuxContainerResources`, enums like `MetricType`, `CgroupDriver`, `ContainerEventType`).

### Integration Role
- This file is the typed contract layer between CRI clients (e.g., kubelet) and runtime implementations (containerd CRI plugin).
- The types here back gRPC request/response serialization and capability negotiation (runtime features/handlers), plus telemetry paths (stats/events/metrics).

### Risks / Gotchas
- **Generated file**: manual edits are fragile and will be overwritten by proto regeneration.
- **Semantic compatibility**: `image_ref` meaning changed (v1.36 note); mismatched assumptions can break ID correlation logic.
- **Nil/optional fields**: many getters return zero/nil; callers must handle absent nested messages.
- **Comment-level invariants not enforced in code**: e.g., timestamps “must be > 0”, label-key/value ordering expectations.
- **Linux/Windows divergence**: parallel stat/resource types can drift in behavior support.
- **Descriptor bulk**: large embedded `rawDesc` increases file size and review noise.

### Study Notes
- For behavior changes, inspect the source `.proto` and CRI release notes rather than this generated file.
- Focus review effort on:
  - `StatusResponse` feature propagation (`RuntimeHandlers`, `Features`).
  - Stats/filter semantics (`ContainerStatsFilter` AND behavior, label selector limits).
  - Event and metrics surfaces (`ContainerEventResponse`, `MetricDescriptor` + `Metric` pairing rules).
