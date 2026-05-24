# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/options/runhcs.proto

Source group: `group-032902-32a12b9561c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/options/doc.go`
- **Purpose**: Package marker for `options`; currently no package docs beyond `package options`.
- **Important symbols/config**: None.
- **Dependencies**: None.
- **Integration role**: Establishes the Go package namespace used by generated protobuf code in the same directory.
- **Risks**: No behavioral risk; only risk is missing human-authored package documentation for maintainers.
- **Study notes**: Treat as structural glue, not logic.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/options/runhcs.pb.go`
- **Purpose**: Generated Go bindings for `runhcs.proto`; defines runtime-usable types for shim options and process detail payloads.
- **Important symbols/config**:
  - Enums: `Options_DebugType` (`NPIPE`, `FILE`, `ETW`), `Options_SandboxIsolation` (`PROCESS`, `HYPERVISOR`).
  - Messages: `Options` (20 config fields), `ProcessDetails` (PID/query telemetry fields).
  - Key operational fields in `Options`: logging (`debug`, `debug_type`, `log_level`, `scrub_logs`), sandbox/runtime behavior (`sandbox_*`, `boot_files_root_path`, `share_scratch`), UVM sizing (`vm_processor_count`, `vm_memory_size_in_mb`, scratch sizes), networking (`NCProxyAddr`), resiliency (`io_retry_timeout_in_sec`), policy injection (`default_container_annotations`), timezone handling.
  - Generated protobuf machinery: getters, descriptors, raw descriptor gzip, `TypeBuilder`.
- **Dependencies**:
  - `google.golang.org/protobuf` runtime (`protoreflect`, `protoimpl`).
  - `google.protobuf.Timestamp` via `timestamppb` for `ProcessDetails.created_at`.
  - `reflect`, `sync`, `unsafe` used by generated internals.
- **Integration role**:
  - Wire format contract between containerd/runhcs configuration producers and the shim consumer.
  - Used at runtime for serialization/deserialization and for default-zero behavior via generated getters.
- **Risks**:
  - **Generated file**: manual edits will be lost; changes must be made in `.proto` then regenerated.
  - **Semantic sharp edges**: `log_level` overrides `debug`; `io_retry_timeout_in_sec=0` means infinite retry; isolation/platform combinations are constrained by comments but not strongly validated at schema level.
  - **Resource/scheduling misconfig**: VM CPU/memory/scratch defaults can cause performance or density issues if set poorly.
  - **Security/observability tradeoff**: logging configuration and `scrub_logs` directly affect sensitive-data exposure.
- **Study notes**:
  - Read this file mainly to confirm generated API surface; authoritative intent is in `runhcs.proto`.
  - Useful for locating exact Go field names/json tags used by callers.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/options/runhcs.proto`
- **Purpose**: Source-of-truth protobuf schema for runhcs shim create-time options and process metadata returned by PID queries.
- **Important symbols/config**:
  - `message Options` with 20 fields governing debugging, sandbox image/platform/isolation, LCOW/WCOW boot/scratch behavior, UVM sizing, GPU VHD attach path, CPU limit scaling, network proxy address, log level, IO reconnect timeout, default annotations, timezone inheritance, and log scrubbing.
  - Enums embedded in `Options`:
    - `DebugType`: `NPIPE`, `FILE`, `ETW`.
    - `SandboxIsolation`: `PROCESS`, `HYPERVISOR`.
  - `message ProcessDetails`: image name, creation timestamp, CPU time counters, memory counters, process ID, exec ID.
  - `option go_package = "github.com/Microsoft/hcsshim/cmd/containerd-shim-runhcs-v1/options"`.
- **Dependencies**:
  - Imports `google/protobuf/timestamp.proto`.
  - Depends on protobuf toolchain for codegen (`protoc` + `protoc-gen-go`).
- **Integration role**:
  - Defines cross-component contract for configuration handoff into `containerd-shim-runhcs-v1`.
  - Drives generated Go code vendored in Moby, so compatibility depends on field numbers and enum stability.
- **Risks**:
  - Backward-compatibility hazards if field numbers/types/enums change.
  - Comments document platform constraints (e.g., LCOW expects `HYPERVISOR`) but schema does not enforce them.
  - Ambiguous operational defaults (zeros/omitted fields) can produce unexpected runtime behavior if callers assume explicit validation.
- **Study notes**:
  - Treat comments as critical behavioral spec; many runtime semantics live there rather than in type constraints.
  - For investigations, map each field to where shim startup/CRI plumbing consumes it to verify actual enforcement vs documented intent.

