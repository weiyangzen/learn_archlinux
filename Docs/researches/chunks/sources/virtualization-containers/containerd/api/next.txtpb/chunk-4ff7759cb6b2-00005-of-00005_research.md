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
