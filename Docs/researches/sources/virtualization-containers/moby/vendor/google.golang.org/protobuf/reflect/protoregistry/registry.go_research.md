# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protoregistry/registry.go

Source group: `group-034513-95d70b2fb2de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protoregistry/registry.go`

### Purpose
Implements protobuf runtime registries for Go:
- `Files`: registers/looks up `FileDescriptor` and top-level descriptor names.
- `Types`: registers/looks up Go-backed protobuf types (`MessageType`, `EnumType`, `ExtensionType`).
- Provides global registries (`GlobalFiles`, `GlobalTypes`) plus local per-instance registries.

### Important symbols and configuration
- `conflictPolicy` (`panic` | `warn` | `ignore`): default conflict behavior.
- `ignoreConflict`: runtime conflict handler, overridable via env var `GOLANG_PROTOBUF_REGISTRATION_CONFLICT`.
- `globalMutex`: single lock guarding both global registries.
- `NotFound`: sentinel error; callers must compare exact value (not wrapped).
- `Files.RegisterFile`: enforces namespace/path conflict checks, stores package/file/name indexes.
- `Files.FindDescriptorByName`: hierarchical lookup with nested-message traversal (`findDescriptorInMessage`).
- `Types.RegisterMessage/RegisterEnum/RegisterExtension`: typed registration with conflict detection.
- `Types.Find*` methods: typed lookup APIs including URL-based message resolution and extension-by-number index.
- Legacy branch in `FindExtensionByName` guarded by `flags.ProtoLegacy` for MessageSet extension naming.
- `checkGenProtoConflict`: explicit panic message for old `google.golang.org/genproto` aliasing issues.

### Dependencies
- Stdlib: `fmt`, `os`, `strings`, `sync`.
- Internal protobuf packages:
  - `internal/errors` (formatted errors),
  - `internal/flags` (legacy toggles),
  - `internal/encoding/messageset` (MessageSet special handling).
- Public reflection API: `google.golang.org/protobuf/reflect/protoreflect`.

### Integration role
- Core runtime plumbing for generated protobuf init paths that call registration APIs.
- Serves reflection-based features: descriptor lookup, dynamic type resolution, extension resolution.
- Global registries are the default cross-package rendezvous point; local registries support isolated resolution.

### Risks and edge cases
- Conflict policy default is `panic`: duplicate registrations can terminate process in global mode.
- Behavior can change at runtime via env var, which may mask real conflicts (`warn`/`ignore`).
- `FindFileByPath` errors on duplicates; path lookup assumes uniqueness at call sites.
- `typesByName` is `map[FullName]any`; wrong-type entries return runtime errors (“found wrong type”).
- Legacy MessageSet path depends on `flags.ProtoLegacy`; behavior differs by build/runtime config.
- Exact `NotFound` contract is performance-driven but brittle if wrappers accidentally wrap errors.

### Study notes
- Distinguish descriptor registry (`Files`) from Go type registry (`Types`); they solve related but different resolution layers.
- Registration order matters only for conflict detection; iteration order is intentionally undefined.
- Global registries are concurrency-safe via `globalMutex`; non-global registries are not internally synchronized.
- `amendErrorWithCaller`/`goPackage` improve diagnostics by showing package origin of conflicting registrations, useful in multi-module dependency debugging.

