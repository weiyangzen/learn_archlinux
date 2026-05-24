# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/proto/manifest.pb.go

Source group: `group-028754-5ef40d255207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/proto/gen.go`
- **Purpose:** Build helper for regenerating protobuf bindings for continuity manifest types.
- **Important symbols/configuration:**
  - `//go:generate protoc --go_out=. manifest.proto`
  - `//go:generate mv .../manifest.pb.go .`
  - `//go:generate rmdir -p github.com/containerd/continuity/proto`
- **Dependencies:** Requires `protoc` plus Go protobuf plugin (`protoc-gen-go`) available in PATH.
- **Integration role:** Keeps generated Go file colocated in package `proto` while `go_package` still points to `github.com/containerd/continuity/proto;proto`; cleanup removes temporary nested output tree.
- **Risks:**
  - Generation is tool-version-sensitive; output drift can occur across `protoc` / plugin versions.
  - `mv`/`rmdir` are shell-utils assumptions (POSIX-like env).
- **Study notes:** This file is procedural glue; schema authority is `manifest.proto`, not this file.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/proto/manifest.pb.go`
- **Purpose:** Auto-generated Go protobuf bindings for manifest schema; runtime serialization/deserialization and reflection support.
- **Important symbols/configuration:**
  - Message types: `Manifest`, `Resource`, `XAttr`, `ADSEntry`.
  - Core fields:
    - `Manifest.resource []*Resource`
    - `Resource` metadata fields (`path`, `uid/gid`, `mode`, `size`, `digest`, `target`, `major/minor`, `xattr`, `ads`)
    - `XAttr{name,data}`, `ADSEntry{name,data,digest}`
  - Generated runtime machinery: `File_manifest_proto`, raw descriptor gzip, type builder/init, `Exporter` funcs when `!protoimpl.UnsafeEnabled`.
  - Compatibility guards: `protoimpl.EnforceVersion(...)`.
- **Dependencies:** `google.golang.org/protobuf/reflect/protoreflect`, `google.golang.org/protobuf/runtime/protoimpl`, standard `reflect`, `sync`.
- **Integration role:** Concrete wire-format contract used by vendored continuity consumers in containerd; this is what compiled code imports and marshals.
- **Risks:**
  - Manual edits are unsafe and will be lost on regeneration.
  - Semantics are not strongly validated in codegen (for example ADS “data or digest” rule is documentary, not enforced).
  - Deprecated `user/group` fields remain in wire format; misuse can create cross-implementation ambiguity.
- **Study notes:** Treat as derived artifact. When behavior questions arise, trace to `manifest.proto` comments/field numbers first, then verify consuming code enforcement.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/proto/manifest.proto`
- **Purpose:** Canonical protobuf schema describing filesystem/resource manifests for container bundle continuity.
- **Important symbols/configuration:**
  - `syntax = "proto3";`
  - `package proto;`
  - `option go_package = "github.com/containerd/continuity/proto;proto";`
  - Messages: `Manifest`, `Resource`, `XAttr`, `ADSEntry`.
  - Notable schema choices:
    - `repeated string path` allows multi-path representation (hardlink-style modeling).
    - `user`/`group` marked deprecated to reserve field numbers.
    - `digest` format documented as OCI-style `<alg>:<encoded>`.
- **Dependencies:** Protobuf toolchain; references OCI digest conventions in comments (external spec dependency at semantic level).
- **Integration role:** Single source of truth for cross-language/wire compatibility; drives generated Go code via `go:generate`.
- **Risks:**
  - Proto field numbers are stable API; changing/removing fields incorrectly breaks compatibility.
  - Several constraints are comment-level only (digest ordering, ADS data-vs-digest rule, type-specific validity like `size` for regular files), so enforcement must exist in higher-level logic.
  - OS-specific path semantics can produce portability edge cases.
- **Study notes:** For schema evolution, preserve field numbers, prefer additive changes, and encode invariants in validators/tests since proto3 alone won’t enforce many of the documented rules.

