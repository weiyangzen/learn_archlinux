# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api.pb.go

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api.pb.go`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api.pb.go/chunk-6a3fdc0377cc-00001-of-00002_research.md` |
| 2 | 262144-337183 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api.pb.go/chunk-6a3fdc0377cc-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6a3fdc0377cc-00001-of-00002`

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

### Chunk 2: `chunk-6a3fdc0377cc-00002-of-00002`

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api.pb.go` (chunk `6a3fdc0377cc-00002-of-00002`)

- **Purpose**
  - This chunk is generated protobuf/runtime metadata for NRI API v1alpha1: serialized file descriptor bytes, enum/message/service registration tables, dependency index wiring, and `init()` type registration.
  - It is not business logic; it is schema glue used by gRPC/protobuf reflection, marshaling, and method/type resolution.

- **Important symbols and configuration**
  - `file_pkg_api_api_proto_rawDesc` + `file_pkg_api_api_proto_rawDescGZIP()`:
    - Stores proto descriptor bytes and lazily compresses once via `sync.Once` + `protoimpl.X.CompressGZIP`.
  - Enum/message/service sizing:
    - `NumEnums: 10`, `NumMessages: 98`, `NumServices: 3`.
    - Arrays: `file_pkg_api_api_proto_enumTypes`, `..._msgTypes`, `..._goTypes`, `..._depIdxs`.
  - Service surfaces visible in descriptor bytes and `depIdxs`:
    - `Runtime`: `RegisterPlugin`, `UpdateContainers`.
    - `Plugin`: full pod/container lifecycle hooks (`Configure`, `Synchronize`, `RunPodSandbox`, `CreateContainer`, `UpdateContainer`, post-* hooks, stop/remove, `StateChange`, `ValidateContainerAdjustment`, etc.).
    - `HostFunctions`: `Log`.
  - Field/enum exposure visible here includes advanced Linux/resource knobs (`LinuxMemoryPolicy` with `MpolMode`/`MpolFlag`, CPU/memory/io/seccomp/rdt-related fields, ownership tracking via `FieldOwners`/`OwningPlugins`).

- **Dependencies**
  - Heavy reliance on protobuf runtime internals: `protoimpl`, `reflect`, `sync`.
  - Type coupling through integer-indexed `file_pkg_api_api_proto_depIdxs` mapping fields/RPC signatures to `goTypes` entries.
  - Generated exporter functions for each message are installed when `!protoimpl.UnsafeEnabled`.

- **Integration role**
  - Central binding layer between `api.proto` schema and Go runtime types under `nri/pkg/api`.
  - Enables containerd NRI plugin/runtime RPC interoperability by registering all request/response and model types plus service method signatures.
  - Final `TypeBuilder.Build()` publishes `File_pkg_api_api_proto` and then clears raw tables (`rawDesc/goTypes/depIdxs = nil`) to reduce retained memory.

- **Risks**
  - Manual edits are brittle and will be overwritten by regeneration.
  - Index-based `depIdxs` is fragile to schema drift if generated artifacts get out of sync with `api.proto`/toolchain versions.
  - Large auto-generated init/exporter block increases review noise; semantic changes can hide in regenerated diffs.

- **Study notes**
  - Treat this as derived output; inspect `api.proto` for intent-level understanding.
  - For change auditing, focus on:
    - Enum/value additions (especially `Field`, `Mpol*`, scheduler/seccomp/rdt-related types).
    - RPC signature changes in `depIdxs` and service descriptors.
    - `NumMessages/NumServices` deltas indicating surface-area changes.
