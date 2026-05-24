# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/options/runhcs.proto

Source group: `group-028650-ecb18ddceb57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/options/doc.go`
- **Purpose**: Minimal package anchor for `options`; no declarations beyond `package options`.
- **Important symbols/configuration**: None.
- **Dependencies**: None directly.
- **Integration role**: Keeps package structure valid/documentable in vendored tree, especially if generated/other files are conditionally present.
- **Risks**: No runtime risk; only organizational/maintenance relevance.
- **Study notes**: Real behavior is defined in `runhcs.proto` and generated `runhcs.pb.go`.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/options/runhcs.pb.go`
- **Purpose**: Generated Go protobuf bindings for `runhcs.proto`; provides runtime types, enums, getters, descriptors, and reflection metadata.
- **Important symbols/configuration**:
  - `Options` message with 20 config fields controlling shim/runtime behavior (logging, sandbox platform/isolation, UVM CPU/memory/scratch, network proxy, IO retry, timezone inheritance, log scrubbing, default annotations).
  - Enums: `Options_DebugType` (`NPIPE`, `FILE`, `ETW`) and `Options_SandboxIsolation` (`PROCESS`, `HYPERVISOR`).
  - `ProcessDetails` message for PID query enrichment (`image_name`, `created_at`, CPU/memory counters, `process_id`, `exec_id`).
  - Generated internals: descriptor blobs, `TypeBuilder`, `protoimpl` state/cache, map entry for `default_container_annotations`.
- **Dependencies**:
  - `google.golang.org/protobuf/{reflect/protoreflect,runtime/protoimpl}`
  - `google.golang.org/protobuf/types/known/timestamppb`
  - Go stdlib: `reflect`, `sync`, `unsafe`.
- **Integration role**:
  - Serialization contract between containerd/runhcs components and config consumers.
  - `Options` is explicitly documented as create-time customization payload.
  - `ProcessDetails` supports richer process listing responses.
- **Risks**:
  - Generated file: manual edits will be overwritten.
  - Schema evolution risk: changing field numbers/types breaks wire compatibility.
  - `unsafe` use is generator/runtime-driven; upgrades of protobuf toolchain/runtime must stay compatible.
  - Ambiguous/overlapping config semantics (`debug` vs `log_level`) require callers to follow documented precedence.
- **Study notes**:
  - Treat this file as an artifact; inspect `runhcs.proto` for canonical intent.
  - Cross-check any behavior assumptions in consuming code (validation/defaulting is not implemented here, only data shape/getters).

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/options/runhcs.proto`
- **Purpose**: Source-of-truth protobuf schema for runhcs shim options and process detail payloads.
- **Important symbols/configuration**:
  - `message Options` defines runtime knobs:
    - Logging: `debug`, `debug_type`, `log_level`, `scrub_logs`.
    - Sandbox/runtime identity: `sandbox_image`, `sandbox_platform`, `sandbox_isolation`.
    - VM resources/storage: `vm_processor_count`, `vm_memory_size_in_mb`, `default_*_scratch_size_in_gb`, `share_scratch`, `GPUVHDPath`, `boot_files_root_path`.
    - Networking/IO/timezone: `NCProxyAddr`, `io_retry_timeout_in_sec`, `no_inherit_host_timezone`.
    - Workload metadata: `default_container_annotations` map.
  - Enums `DebugType` and `SandboxIsolation` encode constrained option sets.
  - `message ProcessDetails` defines process metrics payload including timestamp and CPU/memory counters.
  - `option go_package` binds generation target to the `options` package path.
- **Dependencies**:
  - Imports `google/protobuf/timestamp.proto` for `created_at`.
- **Integration role**:
  - Defines wire format and compatibility boundary for shim configuration and process reporting APIs.
  - Drives generated Go code used by vendored hcsshim/containerd integration.
- **Risks**:
  - Backward-compatibility hazards if field numbers are reused/changed.
  - Some fields rely on consumer-side interpretation/defaulting (comments describe behavior; schema itself does not enforce constraints like valid platform strings).
  - Mixed naming styles (`GPUVHDPath`, `NCProxyAddr` vs snake_case fields) can cause confusion across language bindings.
- **Study notes**:
  - Use comments as semantic contract for precedence/defaults.
  - When auditing behavior, trace where `Options` is validated/applied in shim code; proto alone only defines shape, not enforcement.

