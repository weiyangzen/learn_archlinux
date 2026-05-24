## Chunk Notes: `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api.pb.go` (chunk 1/2)

### Purpose
Generated Go protobuf bindings for NRI API (`pkg/api/api.proto`) used by containerd-side runtime/plugin communication. This chunk defines most API enums, message structs, and protobuf reflection plumbing (`Reset`, `ProtoReflect`, getters).

### Important symbols/configuration
- **Event model**
  - `Event` enum (`RUN_POD_SANDBOX`, `CREATE_CONTAINER`, `UPDATE_CONTAINER`, `VALIDATE_CONTAINER_ADJUSTMENT`, etc.).
  - `ConfigureResponse.Events int32` is a **bitmask** of subscribed events.
- **Lifecycle request/response types**
  - Pod/container lifecycle pairs: `RunPodSandbox*`, `CreateContainer*`, `StartContainer*`, `UpdateContainer*`, `StopContainer*`, `RemoveContainer*`, plus `Post*` variants.
  - `SynchronizeRequest/Response` with `More` for chunked state sync.
- **Mutation/coordination types**
  - `ContainerAdjustment`, `ContainerUpdate`, `ContainerEviction`.
  - `ValidateContainerAdjustmentRequest/Response` for admission-like validation.
- **Resource/security model**
  - `LinuxResources`, `LinuxMemory`, `LinuxCPU`, `LinuxPids`, `HugepageLimit`, `LinuxIOPriority`, `LinuxScheduler`, `LinuxRdt`, `LinuxMemoryPolicy`, `LinuxSeccomp`, `LinuxSyscall`.
  - `SecurityProfile` + `SecurityProfile_ProfileType`.
- **Ownership tracking**
  - `Field`, `CompoundFieldOwners`, `FieldOwners`, `OwningPlugins` track which plugin owns which adjusted field/entry.
- **Compatibility hints**
  - Several fields marked “for NRI v1 emulation” (`Pid`, some Linux pod/container fields).
- **Optional wrappers**
  - `OptionalString/Int/UInt*/Bool/FileMode/RepeatedString` used to express presence in proto3-style APIs.

### Dependencies
- Direct runtime deps:  
  - `google.golang.org/protobuf/reflect/protoreflect`  
  - `google.golang.org/protobuf/runtime/protoimpl`
- Internal dependency is the source schema `pkg/api/api.proto`; this file is generated (`protoc-gen-go v1.34.1`, `protoc v3.20.1`).

### Integration role
- Acts as the strongly-typed wire contract between runtime and NRI plugins.
- Encodes plugin registration/config (`RegisterPluginRequest`, `ConfigureRequest`) and runtime callback payloads.
- Enables plugin-driven container mutation and conflict/accountability handling via ownership metadata.

### Risks
- **Do-not-edit generated file**: manual edits will be overwritten and can desync from `.proto`.
- **Bitmask/event coupling**: `ConfigureResponse.Events` must stay aligned with `Event` enum semantics.
- **Presence semantics**: wrappers vs zero values are easy to misuse (e.g., unset vs explicit `0/false`).
- **Ownership correctness**: incorrect `FieldOwners` bookkeeping can cause plugin conflict bugs.
- **Large API surface**: many related structs increase drift risk if callers only partially populate required context.

### Study notes
- Read `pkg/api/api.proto` alongside this file for canonical field comments and RPC intent.
- For behavior, focus on:
  1. `Configure*` + `Event` subscription flow,
  2. `ContainerAdjustment`/`ContainerUpdate` application path,
  3. `ValidateContainerAdjustment*` + ownership maps.
- This chunk ends inside `file_pkg_api_api_proto_rawDesc`; service descriptors/remaining generated tail are likely in chunk 2.
