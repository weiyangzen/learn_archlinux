# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-spec/specs-go/features/features.go

Source group: `group-033866-fb2181096d66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-spec/specs-go/features/features.go`

**Purpose**
Defines the OCI runtime feature-reporting data model (`features` package) as Go structs with JSON tags, including runtime-spec version bounds and Linux-specific capability surfaces.

**Important symbols / configuration**
- `Features`: top-level feature envelope.
- `OCIVersionMin`, `OCIVersionMax`: supported OCI Runtime Spec version range strings.
- `Hooks`, `MountOptions`: recognized names/options; comments define `nil` as “unknown” (not “none”).
- `Annotations`: implementation-specific metadata/extensions.
- `PotentiallyUnsafeConfigAnnotations`: annotation keys/prefixes considered potentially unsafe in `config.json`.
- `Linux`: Linux-only feature subtree.
- `Linux.Namespaces`, `Linux.Capabilities`: recognized namespace/capability names with same `nil == unknown` semantic.
- Linux capability sub-structs: `Cgroup`, `Seccomp`, `Apparmor`, `Selinux`, `IntelRdt`, `MemoryPolicy`, `MountExtensions`, `NetDevices`.
- Pointer booleans (`*bool`) are used throughout to preserve tri-state: true/false/unknown.
- `Seccomp` splits `KnownFlags` vs `SupportedFlags` (kernel/libseccomp-dependent subset).
- `MountExtensions.IDMap.Enabled`: compile-time idmap mount support signal.
- `json:",omitempty"` on all fields keeps output compact and omits unknown/unset values.

**Dependencies**
- No imports in this file.
- Depends only on built-in Go types (`string`, `[]string`, `map[string]string`, pointers) and intra-file type composition.

**Integration role**
- Acts as a shared schema for serializing/deserializing runtime feature information in vendored OCI runtime-spec code.
- Enables callers to reason about compile-time support vs unknown status without collapsing absent data into `false`/empty support.

**Risks / gotchas**
- Misinterpreting `nil` slices/pointers as “unsupported” can cause incorrect capability gating.
- `omitempty` can hide unknown/unset fields; consumers must distinguish absent vs explicit false/empty where needed.
- Some fields explicitly describe compile-time support, not host/kernel runtime availability (easy to misuse in diagnostics).
- Comment inconsistency risk: IntelRdt `Schemata`/`Monitoring` comments both reference `enableMonitoring`, which may confuse readers.

**Study notes**
- Treat this file as a contract/schema, not feature-detection logic.
- When auditing callers, verify they preserve tri-state semantics and do not default missing JSON fields to “no support.”
- Cross-check any runtime behavior assumptions against the producer of this struct (outside this file).

