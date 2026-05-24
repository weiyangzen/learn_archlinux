# Research: sources/virtualization-containers/containerd/api/types/runc/options/next.pb.txt

Source group: `group-028307-6876436e262a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/api/types/runc/options/doc.go`
- **Purpose:** Package marker file for `package options` with license header; typically exists to carry package-level docs or keep a package present even when most files are generated.
- **Important symbols/config:** Only `package options`.
- **Dependencies:** None.
- **Integration role:** Ensures the directory is a valid Go package in source control/tooling workflows.
- **Risks:** No functional risk; lack of package comment means no human-facing package docs here.
- **Study notes:** Treat as scaffolding/metadata, not behavior.

### `sources/virtualization-containers/containerd/api/types/runc/options/next.pb.txt`
- **Purpose:** Text-form protobuf descriptor snapshot for the runc options API (`containerd.runc.v1`), likely used for schema comparison/compat checks.
- **Important symbols/config:**  
  - Messages: `Options`, `CheckpointOptions`, `ProcessDetails`.  
  - `Options` includes runtime toggles (`no_pivot_root`, `systemd_cgroup`), shim/container IO ownership fields (`io_uid`, `io_gid`), CRIU paths, and deprecated task API fields.  
  - `reserved_range { start: 8 end: 9 }` preserves removed field number 8.  
  - `go_package` points to `.../v2/core/runtime/v2/runc/options;options`.
- **Dependencies:** Protobuf descriptor model only (no runtime logic).
- **Integration role:** Acts as a machine-readable schema contract snapshot for generated code/API evolution checks.
- **Risks:** Drift risk versus checked-in `.proto`/generated Go (notably path/source-name differences suggest version-path transition); protobuf reserved range end is exclusive, easy to misread.
- **Study notes:** Use this to verify field numbers, deprecations, and compatibility intent before changing `.proto`.

### `sources/virtualization-containers/containerd/api/types/runc/options/oci.pb.go`
- **Purpose:** Generated Go bindings from `types/runc/options/oci.proto` for protobuf serialization and reflection.
- **Important symbols/config:**  
  - Types: `Options`, `CheckpointOptions`, `ProcessDetails`.  
  - Standard generated methods: `Reset`, `String`, `ProtoMessage`, `ProtoReflect`, getters.  
  - Descriptor globals: `File_types_runc_options_oci_proto`, raw descriptor, type builder/init.  
  - Deprecated accessors retained for `TaskApiAddress` and `TaskApiVersion`.
- **Dependencies:** `google.golang.org/protobuf/reflect/protoreflect`, `google.golang.org/protobuf/runtime/protoimpl`, plus `reflect`/`sync`.
- **Integration role:** Runtime wire-format bridge used by containerd components exchanging runc option payloads.
- **Risks:**  
  - Generated file: manual edits will be overwritten.  
  - Proto3 scalar fields have zero-value ambiguity (unset vs explicit false/0).  
  - Deprecated fields still exist and can propagate legacy usage.
- **Study notes:** Modify `oci.proto`, then regenerate; do not patch this file directly.

### `sources/virtualization-containers/containerd/api/types/runc/options/oci.proto`
- **Purpose:** Authoritative protobuf schema for runc runtime option payloads in package `containerd.runc.v1`.
- **Important symbols/config:**  
  - `option go_package = "github.com/containerd/containerd/api/types/runc/options;options"`.  
  - `Options` message controls container creation/runtime behavior, runc binary/root paths, CRIU paths, and deprecated task API connectivity/version fields.  
  - `reserved 8;` documents removed `criu_path` field to preserve wire compatibility.  
  - `CheckpointOptions` models CRIU checkpoint behavior and paths.  
  - `ProcessDetails.exec_id` identifies shim-managed exec process.
- **Dependencies:** Proto3 syntax and codegen toolchain.
- **Integration role:** Source-of-truth contract that drives generated Go and cross-component compatibility.
- **Risks:**  
  - Field-number reuse would break compatibility; reserved/deprecated markers must be preserved carefully.  
  - Coexistence of deprecated task API fields can prolong legacy coupling.  
  - Potential path/version drift with newer descriptor snapshots (`next.pb.txt`) should be managed intentionally.
- **Study notes:** Any schema evolution should prioritize additive changes, keep numbers stable, and regenerate/check compatibility artifacts immediately.

