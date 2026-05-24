## CHUNK Notes: `sources/virtualization-containers/containerd/api/next.txtpb` (chunk `00003/00005`)

### Purpose
This chunk is part of a protobuf descriptor-set text dump (`next.txtpb`) for containerd APIs. It captures schema metadata (messages, services, options, comments via `source_code_info`) rather than executable logic.

### Important symbols and configuration
- `runtime/task/v2/shim.proto` tail and near-complete `runtime/task/v3/shim.proto`:
  - Core RPC service: `Task` with lifecycle/process ops: `Create`, `Start`, `Delete`, `State`, `Wait`, `Kill`, `Exec`, `Pids`, `Stats`, `Pause/Resume`, `Shutdown`, etc.
  - Key messages: `CreateTaskRequest`, `ExecProcessRequest`, `UpdateTaskRequest` (map `annotations`), `ConnectResponse` (`shim_pid`, `task_pid`, `version`).
  - `go_package`:
    - v2: `.../api/runtime/task/v2;task`
    - v3: `.../api/runtime/task/v3;task`
- `google/protobuf/field_mask.proto`:
  - `FieldMask.paths` only field; extensive semantic comments (projection/update semantics, JSON form).
- `services/containers/v1/containers.proto`:
  - Metadata object `Container` (id, labels, image, runtime/options, spec, snapshot fields, extensions, sandbox).
  - CRUD + streaming list service `Containers`.
  - Uses `UpdateContainerRequest.update_mask` (`FieldMask`).
- `services/content/v1/content.proto`:
  - CAS-facing `Content` service with unary + streaming RPCs: `Info`, `Update`, `List`(stream), `Read`(stream), `Write`(bi-stream), `Abort`.
  - `WriteAction` enum: `STAT`, `WRITE`, `COMMIT`.
  - `WriteContentRequest/Response` define transactional write protocol (`ref`, `offset`, `expected`, `total`, labels).
- `types/descriptor.proto`:
  - OCI-style `Descriptor` (`media_type`, `digest`, `size`, `annotations`).
- `services/diff/v1/diff.proto`:
  - `Diff` service: `Apply`, `Diff`.
  - Reproducibility control: `source_date_epoch` in `DiffRequest`.
- `types/event.proto` + `services/events/v1/events.proto`:
  - Event envelope model (`timestamp`, `namespace`, `topic`, `event: Any`).
  - `Events` service: `Publish`, `Forward`, `Subscribe`(stream).

### Dependencies observed
- Well-known protos: `Any`, `Empty`, `Timestamp`, `FieldMask`.
- Internal shared types: `types/mount.proto`, `types/task/task.proto`, `types/descriptor.proto`, `types/event.proto`, `types/fieldpath.proto`.
- Buf module metadata present (`buf.build/containerd/api-dev`), indicating managed schema publishing.

### Integration role
This chunk defines major containerd control-plane API contracts:
- Shim/task runtime control (`task/v2`, `task/v3`).
- Container metadata management (`services/containers`).
- Content store ingestion and reads (`services/content`).
- Filesystem diff/patch workflows (`services/diff`).
- Event bus contract (`services/events` + `types.Envelope`).

### Risks and sharp edges
- Heavy use of `google.protobuf.Any` (`spec`, `options`, payloads, events) shifts correctness to runtime type resolution.
- `FieldMask` update semantics can accidentally update/reset broad state if mask handling is wrong or omitted.
- Streaming write protocol is offset-sensitive; overlapping/invalid offsets are explicitly error-prone.
- Version-skew risk between `task/v2` and `task/v3` clients/shims.
- Descriptor dump includes massive `source_code_info`; tooling that naively parses/stores it may incur memory/perf overhead.

### Study notes
- Treat `source_code_info.leading_comments` as authoritative behavioral guidance (many operational semantics are documented there).
- Compare `task/v2` vs `task/v3` message/service deltas to understand migration impact.
- For client implementation review, prioritize:
  1. `Content.Write` stream state machine
  2. `FieldMask` handling in update RPCs
  3. `Any` type URL conventions across runtime/options/event payloads.
