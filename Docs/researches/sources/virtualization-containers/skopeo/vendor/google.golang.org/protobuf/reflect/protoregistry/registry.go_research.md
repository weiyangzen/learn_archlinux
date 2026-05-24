# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/reflect/protoregistry/registry.go

Source group: `group-037775-8615f80d44f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/reflect/protoregistry/registry.go`

### Purpose
Core protobuf runtime registry implementation for:
- Descriptor/files lookup (`Files`)
- Go type lookup for protobuf symbols (`Types`)
It underpins dynamic resolution by full name, file path, Any type URL, and extension number.

### Important symbols and configuration
- `GlobalFiles`, `GlobalTypes`: process-wide default registries.
- `globalMutex`: shared lock used only for global registries.
- `NotFound`: sentinel error; callers/resolvers are expected to return this exact value on misses.
- Conflict behavior:
  - `conflictPolicy` default `"panic"`, overridable by linker flag or env `GOLANG_PROTOBUF_REGISTRATION_CONFLICT` (`panic|warn|ignore`).
  - `ignoreConflict(...)` centralizes panic/warn/ignore handling.
- `Files`:
  - `descsByName map[FullName]any`, `filesByPath map[string][]FileDescriptor`, `numFiles`.
  - `RegisterFile`, `FindDescriptorByName`, `FindFileByPath`, range/count helpers.
  - `checkGenProtoConflict` hard-fails with upgrade guidance for old `genproto` moves.
- `Types`:
  - `typesByName`, `extensionsByMessage`, counters for enum/message/extension.
  - `RegisterMessage`, `RegisterEnum`, `RegisterExtension`, shared `register`.
  - `FindEnumByName`, `FindMessageByName`, `FindMessageByURL`, `FindExtensionByName`, `FindExtensionByNumber`.
  - MessageSet legacy fallback in `FindExtensionByName` gated by `flags.ProtoLegacy`.
- Helper logic:
  - `rangeTopLevelDescriptors` registers only top-level symbols (plus enum values).
  - `amendErrorWithCaller`/`goPackage` annotate conflicts with Go package origin.

### Dependencies
- Stdlib: `fmt`, `os`, `strings`, `sync`.
- Protobuf internals:
  - `internal/errors` (formatted errors),
  - `internal/flags` (legacy feature gate),
  - `internal/encoding/messageset` (MessageSet extension naming).
- Public API types from `reflect/protoreflect`.

### Integration role
- Acts as authoritative in-memory index for generated/described protobuf artifacts.
- Used during dynamic serialization/deserialization and reflection workflows (especially Any URL and extension resolution).
- Global registries let generated packages self-register at init time while still allowing local registries for isolation.

### Risks / edge cases
- Default conflict policy panics on duplicate registrations; can crash startup if deps conflict.
- `FindFileByPath` errors when multiple files share a path (not deterministic single result).
- Iteration order in all `Range*` methods is undefined (map iteration).
- `NotFound` identity requirement can be violated by wrappers, harming fast-path checks.
- Global mutable state + init-order/dependency graph can create subtle registration conflicts.
- Legacy MessageSet behavior is conditional and easy to miss in mixed proto1/proto2 legacy systems.

### Study notes
- Read flow in this order: `Register*` → `register`/conflict handling → `Find*`.
- Track distinction between descriptor registry (`Files`) vs type registry (`Types`).
- Pay special attention to:
  - package-name conflict checks in `RegisterFile`,
  - path-duplication semantics,
  - extension lookup by `(containing message, field number)` vs by full field name,
  - URL-to-name truncation in `FindMessageByURL`.

