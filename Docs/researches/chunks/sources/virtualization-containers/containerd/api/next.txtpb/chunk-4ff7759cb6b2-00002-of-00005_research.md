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
