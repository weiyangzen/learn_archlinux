# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/reflect/protoregistry/registry.go

Source group: `group-028246-cb802d4abd8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/reflect/protoregistry/registry.go`

### Purpose
Core runtime registry for protobuf reflection in Go:
- `Files`: registers and resolves protobuf *descriptors* (files, messages, enums, services, extensions).
- `Types`: registers and resolves protobuf *Go-backed types* (`MessageType`, `EnumType`, `ExtensionType`).
- Provides global registries (`GlobalFiles`, `GlobalTypes`) used by default across the process.

### Important symbols and configuration
- `conflictPolicy` (`panic` | `warn` | `ignore`): duplicate registration behavior.
- `GOLANG_PROTOBUF_REGISTRATION_CONFLICT`: runtime override of conflict policy.
- `ignoreConflict(...)`: conflict handler hook; panics/warns/ignores depending on policy.
- `NotFound`: sentinel error; callers must return this exact value for fast-path resolver behavior.
- `globalMutex`: shared lock for global registries only.
- `Files` internals:
  - `descsByName map[FullName]any`: package nodes and top-level descriptors.
  - `filesByPath map[string][]FileDescriptor`: supports duplicate paths.
  - `RegisterFile`, `FindDescriptorByName`, `FindFileByPath`, range/count methods.
- `Types` internals:
  - `typesByName map[FullName]any`
  - `extensionsByMessage map[MessageFullName]map[FieldNumber]ExtensionType`
  - `RegisterMessage/Enum/Extension`, lookup/range/count methods.
- `checkGenProtoConflict`: explicit panic guidance for stale `google.golang.org/genproto` versions on well-known types.
- MessageSet legacy handling in `FindExtensionByName` gated by `flags.ProtoLegacy`.

### Dependencies
- Stdlib: `fmt`, `os`, `strings`, `sync`.
- Internal protobuf packages:
  - `internal/errors` (formatted/sentinel errors),
  - `internal/flags` (legacy feature gate),
  - `internal/encoding/messageset` (MessageSet extension-name logic).
- Public reflection API: `protoreflect` types/descriptors.

### Integration role
- Central resolver layer bridging generated descriptors/types and runtime reflection-based operations.
- Used by protobuf marshalling/unmarshalling, dynamic message workflows, Any URL type resolution, and extension lookup.
- Vendor location (`buildah/vendor/...`) indicates Buildah embeds this upstream behavior for deterministic protobuf runtime semantics.

### Risks and edge cases
- Global duplicate registration can panic by default; multi-module builds with overlapping generated protos are fragile unless policy adjusted.
- `FindFileByPath` errors when multiple files share a path; consumers must handle non-unique paths.
- Map iteration order is undefined in all `Range*` methods; callers must not depend on ordering.
- `NotFound` contract is strict; wrapping it can break resolver fast paths.
- Conflict suppression (`warn`/`ignore`) can hide real namespace/type collisions and lead to surprising resolution results.
- Legacy MessageSet lookup path only works when `flags.ProtoLegacy` is enabled.

### Study notes
- `Files` indexes only top-level declarations directly; nested members are resolved by suffix traversal (`findDescriptorInMessage`).
- Global and local registries behave differently regarding locking and conflict override behavior.
- Error augmentation (`amendErrorWithCaller`) adds Go package origin diff, useful for diagnosing duplicate generated code across modules.
- `RegisterExtension` validates both name uniqueness and `(containing message, field number)` uniqueness.

