# Research: sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-spec/specs-go/features/features.go

Source group: `group-028937-2af9afb9ff33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/opencontainers/runtime-spec/specs-go/features/features.go`

### Purpose
Defines the OCI runtime “features” schema as Go structs for JSON encoding/decoding. This is a capability-description model (not execution logic), used to report what a runtime recognizes/supports.

### Important symbols and configuration surface
- `Features`: top-level capability envelope.
  - Version bounds: `OCIVersionMin`, `OCIVersionMax`.
  - Recognized lists: `Hooks`, `MountOptions`.
  - Linux-specific subtree: `Linux *Linux`.
  - Extension surface: `Annotations map[string]string`.
  - Safety-related field: `PotentiallyUnsafeConfigAnnotations []string` (supports prefix matching via trailing `.`).
- `Linux`: Linux capability groups and recognized primitives.
  - `Namespaces`, `Capabilities`.
  - Sub-capability structs: `Cgroup`, `Seccomp`, `Apparmor`, `Selinux`, `IntelRdt`, `MemoryPolicy`, `MountExtensions`, `NetDevices`.
- Boolean capability flags are mostly `*bool` (e.g., `Seccomp.Enabled`, `Cgroup.V2`), creating a tri-state:
  - `true`/`false` known;
  - `nil` = unknown.
- Lists are often documented similarly: `nil` means unknown, not “none supported”.
- JSON tags are all `omitempty`, so unknown/empty fields can be omitted from output.

### Dependencies
- No imports in this file.
- Depends only on Go built-in types and JSON struct tags.
- As a vendored file, it depends semantically on OCI Runtime Spec’s feature schema contract.

### Integration role
- Acts as a shared wire-format contract between container tooling/runtime components.
- Enables feature discovery/introspection by serializing runtime capabilities.
- Separates compile-time capability presence from host runtime environment support (explicit in many comments).

### Risks and sharp edges
- Tri-state semantics are easy to misuse: treating `nil` as `false` can cause incorrect capability decisions.
- `omitempty` can hide distinctions between “unset/unknown” and “empty list provided” unless callers handle nil carefully.
- Comments note “compiled in” vs “host supports it”; consumers may conflate these and make wrong scheduling/policy choices.
- Minor doc inconsistency risk: `IntelRdt.Schemata` comment references `enableMonitoring` (same as `Monitoring`), which may be a comment-level mismatch.

### Study notes
- This file is purely schema/data model; behavior lives elsewhere.
- For research, follow call sites that construct/populate `Features` to see actual capability detection logic.
- Pay special attention to deserialization consumers and policy code to verify proper unknown-state handling.

