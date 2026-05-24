# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/runtime-spec/specs-go/features/features.go

Source group: `group-037123-1546af95a89f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/runtime-spec/specs-go/features/features.go`

### Purpose
Defines the Go data model for OCI runtime **feature discovery/capability reporting** (serialized via JSON). It describes what a runtime recognizes or has compiled in, especially for Linux-specific functionality.

### Important Symbols / Configuration Surface
- `Features` (top-level):
  - Spec compatibility bounds: `OCIVersionMin`, `OCIVersionMax`.
  - Recognized lists: `Hooks`, `MountOptions`.
  - Linux subtree: `Linux *Linux`.
  - Extension metadata: `Annotations map[string]string`.
  - Security-sensitive annotation allowlist/prefix list: `PotentiallyUnsafeConfigAnnotations`.
- `Linux`:
  - Recognized primitives: `Namespaces`, `Capabilities`.
  - Feature groups: `Cgroup`, `Seccomp`, `Apparmor`, `Selinux`, `IntelRdt`, `MemoryPolicy`, `MountExtensions`, `NetDevices`.
- Boolean capability structs use `*bool` (`Cgroup`, `Seccomp.Enabled`, `Apparmor.Enabled`, etc.) to represent tri-state:
  - `true` / `false` / `nil` = unknown.
- `Seccomp` splits “known” vs “currently supported” flags:
  - `KnownFlags` vs `SupportedFlags` (kernel/libseccomp dependent support).
- `MountExtensions` -> `IDMap` indicates idmapped mount support exposure.

### Dependencies
- No runtime logic here; purely struct/type declarations.
- Depends only on Go standard typing and `encoding/json` tag conventions (`json:"...,omitempty"`).
- As vendored code, it tracks the OCI runtime-spec’s `specs-go/features` schema expectations.

### Integration Role
- Acts as a **contract type** for feature-reporting APIs/commands (e.g., runtime emits/consumes JSON matching these fields).
- Upstream components can gate behavior based on recognized fields and compile-time support.
- `omitempty` and pointer usage reduce payload size and preserve “unknown” semantics across serialization.

### Risks / Gotchas
- `nil` is semantically “unknown”, not “unsupported”; callers can misinterpret omitted fields as false/empty.
- Commented nuance: some fields are compile-time capability indicators, explicitly unrelated to host runtime environment; consumers may conflate the two.
- Vendored schema drift risk: if runtime code or tooling assumes newer/older fields than this vendored snapshot, compatibility confusion can occur.
- Prefix semantics in `PotentiallyUnsafeConfigAnnotations` (trailing `"."`) require careful matching logic in consumers.

### Study Notes
- Treat this file as schema/reference, not behavior.
- When auditing feature handling, trace where these structs are populated and interpreted (especially `*bool` nil handling).
- Pay special attention to places that compare `KnownFlags` vs `SupportedFlags` and compile-time vs host capability checks.

