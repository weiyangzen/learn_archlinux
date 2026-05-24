# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/reflect/protoregistry/registry.go

Source group: `group-037197-01682cc51822`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/reflect/protoregistry/registry.go`

**Purpose**
- Implements protobuf runtime registries for descriptors (`Files`) and Go-backed protobuf types (`Types`).
- Provides global registries (`GlobalFiles`, `GlobalTypes`) plus local registry instances, with lookup, registration, counting, and iteration APIs.
- Enforces name/number uniqueness and conflict behavior during registration.

**Important Symbols / Configuration**
- `conflictPolicy` (`panic` | `warn` | `ignore`): default conflict handling, overridable by linker flag or `GOLANG_PROTOBUF_REGISTRATION_CONFLICT`.
- `ignoreConflict`: central conflict dispatcher; panics/warns/ignores and references protobuf FAQ.
- `globalMutex`: shared RW lock used only when operating on global registries.
- `NotFound`: sentinel error; callers are expected to return this exact value on misses.
- `Files` internals:
  - `descsByName map[FullName]any` for top-level descriptors and package markers.
  - `filesByPath map[string][]FileDescriptor` allows duplicate file paths.
  - `RegisterFile`, `FindDescriptorByName`, `FindFileByPath`, `Range*`, `Num*`.
- `Types` internals:
  - `typesByName` stores enum/message/extension runtime types keyed by full name.
  - `extensionsByMessage` indexes extensions by containing message + field number.
  - `RegisterMessage`, `RegisterEnum`, `RegisterExtension`, `Find*`, `Range*`, `Num*`.
- Compatibility guard:
  - `checkGenProtoConflict` panics with upgrade guidance when old `genproto` aliases cause WKT duplicate registration.
- Legacy path:
  - `FindExtensionByName` has `flags.ProtoLegacy` + `messageset` fallback for MessageSet naming behavior.

**Dependencies**
- Standard library: `fmt`, `os`, `strings`, `sync`.
- Protobuf internals: `internal/errors`, `internal/flags`, `internal/encoding/messageset`.
- Public reflection API: `google.golang.org/protobuf/reflect/protoreflect`.

**Integration Role**
- Core runtime plumbing for descriptor/type resolution used by protobuf serialization, dynamic reflection, `Any` URL resolution, and extension lookup.
- Vendor location under `runc` means container/runtime code can rely on deterministic local protobuf registry behavior without external module drift.
- Supports both global process-wide registration patterns and isolated custom registries.

**Risks / Edge Cases**
- Conflict mode `panic` can terminate process during duplicate registration; env/linker overrides are explicitly non-stable compatibility-wise.
- Duplicate file path registration is allowed, so `FindFileByPath` may return an error (`multiple files named`), not a single file.
- `NotFound` identity contract is strict; wrappers that replace/wrap it can break fast-path resolver expectations.
- MessageSet legacy branch can return extension from message-name aliasing only when `ProtoLegacy` is enabled.
- Global lock is shared for both files/types; heavy registration/lookup contention may affect startup/runtime in high-concurrency systems.
- Iteration order for all `Range*` methods is undefined (map iteration).

**Study Notes**
- `Files` registers only top-level declarations (plus enum values in top-level scope semantics); nested lookup is handled dynamically via `findDescriptorInMessage`.
- `FindDescriptorByName` walks parent prefixes and uses suffix traversal to resolve nested members.
- `RegisterExtension` validates both full-name uniqueness and `(containing message, field number)` uniqueness.
- Error augmentation (`amendErrorWithCaller`) attaches previous/current Go package paths to diagnose cross-module duplicates.

