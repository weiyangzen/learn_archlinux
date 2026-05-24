# Research: sources/virtualization-containers/containerd/api/next.txtpb

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/containerd/api/next.txtpb`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/containerd/api/next.txtpb/chunk-4ff7759cb6b2-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/containerd/api/next.txtpb/chunk-4ff7759cb6b2-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/containerd/api/next.txtpb/chunk-4ff7759cb6b2-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/containerd/api/next.txtpb/chunk-4ff7759cb6b2-00004-of-00005_research.md` |
| 5 | 1048576-1212316 | `Docs/researches/chunks/sources/virtualization-containers/containerd/api/next.txtpb/chunk-4ff7759cb6b2-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4ff7759cb6b2-00001-of-00005`

## CHUNK: `sources/virtualization-containers/containerd/api/next.txtpb` (bytes `0-262144`)

### Purpose
This chunk is a textproto-encoded `FileDescriptorSet` segment, not handwritten API logic. It captures protobuf schema metadata (types, fields, options, comments, source spans) for at least:
- `google/protobuf/any.proto`
- `google/protobuf/descriptor.proto`

### Important symbols/configuration
- `google.protobuf.Any`
  - `type_url` (string), `value` (bytes)
  - Language packaging options (`go_package`, `java_package`, `csharp_namespace`, etc.)
- Core descriptor graph from `descriptor.proto`
  - `FileDescriptorSet`, `FileDescriptorProto`, `DescriptorProto`, `FieldDescriptorProto`, `EnumDescriptorProto`, `ServiceDescriptorProto`, options/messages for reflection.
- Edition and feature machinery
  - `Edition` enum (`LEGACY`, `PROTO2`, `PROTO3`, `2023`, `2024`, etc.)
  - `FeatureSet` and per-target feature controls (`field_presence`, `enum_type`, `json_format`, naming style, visibility).
- Extension declarations at high number ranges
  - e.g. `536000000` and large extension ranges for tooling/custom options.
- Dense `source_code_info.location` entries mapping AST paths/spans/comments.

### Dependencies
- Strong dependency on protobuf well-known types and descriptor runtime semantics.
- References to external extension types like `.buf.descriptor.v1.*` indicate tooling ecosystem coupling (Buf metadata/extensions), though definitions are outside this chunk.

### Integration role
- Serves as schema/reflection input for tooling/runtime that needs descriptor-level introspection (generation, validation, dynamic handling).
- In a repository context, this likely acts as a canonical descriptor snapshot for API “next” state, with imports bundled (`buf_extension.is_import: true`).

### Risks
- Generated artifact scale/complexity: manual edits are high-risk.
- Version skew risk: descriptor fields for editions/features can break older protobuf toolchains.
- Extension-number and custom-option handling must stay consistent across generators/parsers.
- Deprecated/internal-use fields (noted in comments) can be misused by downstream tools.
- This is a partial chunk; semantic conclusions about full file coverage are incomplete until remaining chunks are reviewed.

### Study notes
- Treat this file as generated metadata; investigate upstream `.proto` sources for behavioral intent.
- When debugging descriptor paths, use `SourceCodeInfo.Location.path/span` to map back to original proto structure.
- Focus review on:
  - feature/edition defaults,
  - custom option retention/targets,
  - extension ranges and Buf-specific declarations,
  - compatibility impacts for consumers on older protobuf runtimes.

### Chunk 2: `chunk-4ff7759cb6b2-00002-of-00005`

## Chunk Notes: `sources/virtualization-containers/containerd/api/next.txtpb` (chunk `00002/00005`)

### Purpose
This chunk is a **textproto-encoded descriptor dump** (`FileDescriptorProto`/`SourceCodeInfo`) for containerd APIs, not handwritten service logic. It captures schema, comments, options, and extensions for multiple `.proto` files, including containerd event/runtime/type contracts and imported Google well-known protos.

### Important symbols and configuration
- `types/fieldpath.proto` defines custom options:
  - `containerd.types.fieldpath_all` on `google.protobuf.FileOptions` (`63300`)
  - `containerd.types.fieldpath` on `google.protobuf.MessageOptions` (`64400`)
- Many event proto files set `[containerd.types.fieldpath_all]: true` at file level.
- Strong use of `go_package` options, e.g.:
  - `github.com/containerd/containerd/api/events;events`
  - `github.com/containerd/containerd/api/types;types`
  - runtime packages under `api/runtime/...`
- `buf_extension` metadata appears on descriptors:
  - `module_info.name = buf.build/containerd/api-dev`
  - `is_import` distinguishes imported vs module-owned files.
- Runtime bootstrap protocol (`runtime/bootstrap/v1/bootstrap.proto`) is explicitly documented in comments:
  - JSON over stdin/stdout handshake
  - extensibility via `google.protobuf.Any` and `Extension`
  - `LogLevel` enum includes negative values (trace/debug), positive (warn/error/fatal/panic).
- `runtime/sandbox/v1/sandbox.proto` defines a full Sandbox service surface (create/start/stop/wait/status/ping/shutdown/metrics).
- `runtime/task/v2/shim.proto` content is present but truncated in this chunk.

### Dependencies seen in this chunk
- Google WKTs: `any.proto`, `timestamp.proto`, `empty.proto`, `descriptor.proto`.
- Internal containerd types: `types/mount.proto`, `types/metrics.proto`, `types/platform.proto`, `types/task/task.proto`, `types/fieldpath.proto`.
- Cross-file message reuse (e.g., events and runtime APIs referencing shared `types.*` messages).

### Integration role
This file acts as a **compiled schema index** used for:
- codegen/introspection tooling,
- API compatibility checks,
- preserving source comments/locations for docs/tooling,
- extension-based behaviors (e.g., fieldpath-related processing).

### Risks / gotchas
- It is a generated/compiled artifact; manual edits are error-prone and likely overwritten.
- Heavy reliance on `Any` requires stable type URLs and consumer-side unpacking discipline.
- Open enums and proto3 optional fields require compatibility-aware consumers.
- Socket path length constraints (noted in bootstrap comments) are operationally important.
- This chunk is partial; some message/service definitions are incomplete at boundaries.

### Study notes
- Treat `path`/`span` blocks as `SourceCodeInfo.Location` mappings (useful for doc/index tooling).
- For behavior changes, inspect corresponding source `.proto` files; use this descriptor dump mainly as a schema snapshot and cross-reference map.
- Pay special attention to extension usage (`fieldpath_all`, `fieldpath`) since it likely drives downstream field-selection/update tooling.

### Chunk 3: `chunk-4ff7759cb6b2-00003-of-00005`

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

### Chunk 4: `chunk-4ff7759cb6b2-00004-of-00005`

## Chunk Notes: `sources/virtualization-containers/containerd/api/next.txtpb` (bytes `786432-1048576`)

### What this chunk is
- This is a **generated protobuf descriptor text** (`proto3`) for containerd APIs, not hand-authored service logic.
- It captures schema contracts (`message`, `service`, field numbers/types), comments (`source_code_info`), and generation metadata (`go_package`, `buf_extension`).
- This slice starts mid-descriptor (tail of event service comments for `Forward`/`Subscribe`) and ends mid-`services/tasks/v1/tasks.proto`, so coverage is partial.

### Important symbols/configuration in this chunk
- `buf_extension.module_info` shows primary origin `buf.build/containerd/api-dev`; imported Google API proto shows `buf.build/googleapis/googleapis` with a pinned commit.
- Frequent contract patterns:
  - `labels` maps with documented size limits (4096-byte key/value pair in multiple services).
  - `filters []string` semantics are OR-based and use containerd filter syntax.
  - Patch-style updates via `google.protobuf.FieldMask` or explicit `fields []string`.
  - Heavy use of `google.protobuf.Any` for plugin/runtime-specific extension points.
  - Streaming RPCs exist (`mounts.List`, `snapshots.List`, `streaming.Stream` bidi).

### Integration role
- This chunk defines containerd’s API surface for metadata and runtime orchestration domains: images, introspection, leases, mounts, namespaces, sandbox lifecycle, snapshots, streaming, and task lifecycle entry points.
- It is foundational for generated client/server code and wire compatibility across containerd components/plugins.

### Embedded file highlights (manifest order within chunk)
1. `services/images/v1/images.proto`  
Purpose: image metadata CRUD (`Images` service). Key symbols: `Image`, `target Descriptor`, `source_date_epoch`, `DeleteImageRequest.target` optional guard. Risks: shallow metadata semantics can hide missing content until later; update-mask misuse and label overwrite risks.

2. `google/rpc/status.proto`  
Purpose: standard RPC error envelope (`code/message/details[Any]`). Role: used by introspection plugin init errors. Risk: inconsistent detail typing/localization unless callers standardize `Any` payloads.

3. `types/introspection.proto`  
Purpose: runtime request/response payload types (`RuntimeRequest`, `RuntimeInfo`). Key symbols: runtime `options/features` as `Any`, `annotations` map. Risk: weak typing in `Any` fields can break cross-runtime interoperability.

4. `services/introspection/v1/introspection.proto`  
Purpose: inspect server/plugins (`Plugins`, `Server`, `PluginInfo`). Key symbols: `Plugin.init_err` as `google.rpc.Status`, dynamic `PluginInfoRequest.options`, server deprecation warnings. Risks: plugin-defined `options/extra` contracts vary; capability detection may drift across versions.

5. `services/leases/v1/leases.proto`  
Purpose: retention/GC protection via leases and resource references. Key symbols: `Create/Delete/List`, `AddResource/DeleteResource/ListResources`, `sync` delete option. Risks: lease leaks delay GC; incorrect resource typing (e.g., snapshotter type strings) can cause orphaned refs.

6. `services/mounts/v1/mounts.proto`  
Purpose: activation registry for mount sets. Key symbols: `Activate` with `temporary`, `Update` with `FieldMask`, streaming `List`. Risks: temporary activation lifecycle mistakes, and streaming consumers needing backpressure/cancellation handling.

7. `services/namespaces/v1/namespace.proto`  
Purpose: namespace CRUD and metadata updates. Key symbols: `Namespace.labels`, `UpdateNamespaceRequest.update_mask` semantics for map keys. High-impact risk: namespace deletion cascades to contained objects; label partial-update pitfalls.

8. `types/sandbox.proto`  
Purpose: sandbox metadata model (`Sandbox`, nested `Runtime`). Key symbols: `sandbox_id`, runtime/options/spec as `Any`, `extensions` map of `Any`, `sandboxer`. Risks: schema flexibility (`Any`) shifts validation burden to controllers/shims.

9. `services/sandbox/v1/sandbox.proto`  
Purpose: split API between metadata `Store` and runtime `Controller` for sandbox lifecycle. Key symbols: controller ops (`Create/Start/Platform/Stop/Wait/Status/Shutdown/Metrics/Update`), address/version/spec/state fields. Risks: store/runtime state divergence, transport/address compatibility (`ttrpc+unix`, `grpc+vsock`), and large surface area for partial failures.

10. `services/snapshots/v1/snapshots.proto`  
Purpose: snapshot lifecycle (`Prepare/View/Mounts/Commit/Remove/Stat/Update/List/Usage/Cleanup`). Key symbols: `Kind` enum (`VIEW/ACTIVE/COMMITTED`), immutable vs mutable `Info` fields, streaming `List`. Risks: misuse of keys/parents can break lineage; incorrect update masks can attempt immutable fields.

11. `services/streaming/v1/streaming.proto`  
Purpose: generic bidi streaming tunnel (`Stream(Any)<->(Any)`), plus `StreamInit.id`. Risk: fully dynamic payloads increase protocol discipline requirements and runtime type checks.

12. `services/tasks/v1/tasks.proto` (partial in this chunk)  
Visible scope: beginning of `CreateTaskRequest` (stdio paths, terminal, checkpoint descriptor, options `Any`, `runtime_path`, then truncates at `task_api_address`). Risk note: field-order/number stability is critical; full task contract must be read in next chunk before drawing lifecycle conclusions.

### Study notes / follow-ups
- Next pass should focus on `tasks.proto` continuation and cross-check field-mask behavior consistency across `images`, `namespaces`, `snapshots`, and `mounts`.
- For implementers, treat `Any` fields and streaming RPCs as primary complexity hotspots.
- This chunk is contract-centric; behavioral guarantees still require reading service implementations and API docs/tests.

### Chunk 5: `chunk-4ff7759cb6b2-00005-of-00005`

## `sources/virtualization-containers/containerd/api/next.txtpb` (CHUNK `chunk-4ff7759cb6b2-00005-of-00005`)

### Purpose
This chunk is a **text-format protobuf descriptor bundle** (`FileDescriptorSet`-style content), not handwritten API docs. It captures containerd API schemas (messages/services/options/comments) for codegen, compatibility checks, and API surface review.

### Important symbols and configuration (observed in this chunk)
- Tail of `services/tasks/v1` descriptors:
  - Lifecycle and process RPCs: `Create`, `Start`, `Delete`, `DeleteProcess`, `Exec`, `Kill`, `Wait`, `Metrics`, etc.
  - Key fields: `container_id`, `exec_id`, `pid`, `exit_status`, `exited_at`.
  - Extensibility via `google.protobuf.Any` in task spec/resources/options.
  - `task_api_address` / `task_api_version` fields documented (supports version `2` and `3`).
- `services/transfer/v1/transfer.proto`:
  - Single `Transfer.Transfer` RPC with `TransferRequest { source Any, destination Any, options }`.
  - `TransferOptions.progress_stream` suggests out-of-band progress stream wiring.
- `services/ttrpc/events/v1/events.proto`:
  - `Events.Forward(ForwardRequest)` forwards prebuilt event envelopes.
- `services/version/v1/version.proto`:
  - Minimal `Version.Version(Empty) -> VersionResponse { version, revision }`.
- `types/runc/options/oci.proto`:
  - Runtime knobs (`no_pivot_root`, `systemd_cgroup`, CRIU paths, `binary_name`, etc.).
  - `task_api_address` and `task_api_version` are marked **deprecated** here.
  - Reserved field range includes removed `criu_path` slot.
- `types/runtimeoptions/v1/api.proto`:
  - Runtime config as `{ type_url, config_path, config_body }`.
- `types/transfer/*`:
  - `container.proto`: `ContainerPath` with `no_walk`, `preserve_ownership`.
  - `imagestore.proto`: `ImageStore`, `UnpackConfiguration`, `ImageReference` (prefix/digest overwrite behaviors).
  - `importexport.proto`: `ImageImportStream` / `ImageExportStream` plus platform/export toggles.
  - `progress.proto`: generic progress event payload (`event`, `progress`, `total`, `Descriptor`).
  - `registry.proto`: OCI registry resolver/auth callback model, HTTP debug enum, auth enum (`NONE`, `CREDENTIALS`, `REFRESH`, `HEADER`).
  - `streaming.proto`: transport primitives `Data`, `WindowUpdate`, `ReadStream`, `WriteStream`.

### Dependencies
- Core Google types: `Any`, `Empty`, `Timestamp`.
- Containerd shared types: `Descriptor`, `Metric`, `Process`, `ProcessInfo`, `Envelope`, `Platform`.
- Repeated `go_package` options map each proto to generated Go package paths.
- `buf_extension.module_info` points to `buf.build/containerd/api-dev`.

### Integration role
This chunk defines the wire contracts connecting:
- task/shim runtime control,
- transfer subsystem (import/export/registry/auth/progress/streaming),
- event forwarding over ttrpc,
- and daemon version introspection.

It is effectively an API contract manifest consumed by generated clients/servers and compatibility tooling.

### Risks and review flags
- `Any`-typed fields shift validation burden to runtime; type URL mismatches are easy failure points.
- Deprecated-but-present task API fields in runc options can cause migration ambiguity.
- Transfer/auth stream IDs and callback semantics are powerful but easy to misconfigure (broken progress/auth flows).
- `HTTPDebug`/`logs_stream` and auth secrets increase leakage risk if logging/sink policy is weak.
- Proto evolution constraints apply strongly: field numbers/reserved ranges must remain stable.

### Study notes
- Treat this file as **generated API metadata**; verify behavior in corresponding `.proto` and implementation layers.
- Build a mental map of transfer composition:
  - service RPC (`TransferRequest`) + typed `Any` payloads (`ImageStore`, `OCIRegistry`, stream descriptors, etc.) + progress/auth side streams.
- Since this is the final chunk, use earlier chunks to confirm descriptor-set header context and any omitted files/method comments.
