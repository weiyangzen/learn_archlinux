# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/types/runc/options/next.pb.txt

Source group: `group-028744-d9dca1a7889b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/types/runc/options/doc.go`
- **Purpose:** Package marker file for `options`; carries license header and declares `package options`.
- **Important symbols/config:** No symbols, constants, or docs beyond package declaration.
- **Dependencies:** None directly.
- **Integration role:** Keeps package structure valid even if generated files are the primary content.
- **Risks:** No functional risk; easy to overlook because it contains no API notes.
- **Study notes:** Treat as scaffolding, not behavior-bearing code.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/types/runc/options/next.pb.txt`
- **Purpose:** Text protobuf descriptor snapshot for `containerd.runc.v1` schema (likely used for API compatibility checks/review).
- **Important symbols/config:** Defines messages `Options`, `CheckpointOptions`, `ProcessDetails`; includes field numbers/types/json names; includes reserved range `8..9` (field 8 reserved); proto3 syntax.
- **Dependencies:** Protobuf schema tooling/descriptor pipeline.
- **Integration role:** Canonical structural view of wire contract independent of Go codegen.
- **Risks:** Descriptor/go package drift risk: `go_package` here points to `.../v2/core/runtime/v2/runc/options;options`, which differs from `oci.proto` in this vendor tree. If mixed artifacts are used, import/runtime confusion can occur.
- **Study notes:** Use this file to verify field-number stability and detect breaking schema edits quickly.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/types/runc/options/oci.pb.go`
- **Purpose:** Generated Go bindings for `oci.proto` messages used in runtime option transport.
- **Important symbols/config:**  
  - `type Options`: runtime creation/config knobs (`NoPivotRoot`, `NoNewKeyring`, `ShimCgroup`, `IoUid`, `IoGid`, `BinaryName`, `Root`, `SystemdCgroup`, `CriuImagePath`, `CriuWorkPath`, deprecated `TaskApiAddress`, `TaskApiVersion`).  
  - `type CheckpointOptions`: CRIU/checkpoint behavior (`Exit`, `OpenTcp`, `ExternalUnixSockets`, `Terminal`, `FileLocks`, `EmptyNamespaces`, `CgroupsMode`, `ImagePath`, `WorkPath`).  
  - `type ProcessDetails`: `ExecID` for shim-managed exec processes.  
  - Descriptor/init plumbing via `protoimpl`, `protoreflect`, raw descriptor gzip, and message exporters.
- **Dependencies:** `google.golang.org/protobuf/reflect/protoreflect`, `google.golang.org/protobuf/runtime/protoimpl`, Go `reflect`, `sync`.
- **Integration role:** Actual compile-time/runtime types used by containerd components to serialize/deserialize runc option payloads.
- **Risks:**  
  - Generated file: manual edits will be lost.  
  - Proto3 zero-values can blur “unset vs false/0/empty”.  
  - Deprecated task API fields may still linger in callers.  
  - Wire compatibility depends on immutable field numbers/reservations.
- **Study notes:** Prefer reading `oci.proto` for intent; use this file to confirm generated tags, getters, and deprecation markers in Go.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/types/runc/options/oci.proto`
- **Purpose:** Source-of-truth protobuf schema for runc runtime options and checkpoint/process detail payloads.
- **Important symbols/config:**  
  - `package containerd.runc.v1`, `syntax = "proto3"`.  
  - `option go_package = "github.com/containerd/containerd/api/types/runc/options;options"`.  
  - `Options`, `CheckpointOptions`, `ProcessDetails` messages.  
  - `reserved 8` with note that `criu_path` was removed in containerd v2.0.  
  - Deprecated fields: `task_api_address` and `task_api_version`.
- **Dependencies:** Protobuf compiler + Go plugin for generated bindings.
- **Integration role:** Defines stable wire contract across containerd/runc-related components.
- **Risks:**  
  - Changing field numbers or reusing reserved slots breaks compatibility.  
  - Deprecated fields create long-tail compatibility burden.  
  - Free-form string fields (`cgroups_mode`, paths, addresses) rely on external validation.
- **Study notes:** This file is the best place to track semantic evolution; compare against `next.pb.txt`/`oci.pb.go` to catch version skew and packaging migration signals.

