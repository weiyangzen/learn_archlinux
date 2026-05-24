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
