# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/reflect/protoregistry/registry.go

Source group: `group-036024-91983d64c98b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/reflect/protoregistry/registry.go`

**Purpose**
- Implements protobuf descriptor/type registries for Go reflection:
  - `Files`: stores `FileDescriptor` and top-level descriptor namespace.
  - `Types`: stores Go-backed `EnumType`, `MessageType`, `ExtensionType`.
- Provides global defaults (`GlobalFiles`, `GlobalTypes`) and lookup/iteration APIs used by protobuf runtime paths.

**Important symbols and configuration**
- `conflictPolicy` (`panic` default) controls registration conflicts; override via:
  - link-time `-X ...protoregistry.conflictPolicy=warn|ignore|panic`
  - env `GOLANG_PROTOBUF_REGISTRATION_CONFLICT`
- `ignoreConflict(...)` enforces policy; `panic` includes protobuf FAQ link.
- `globalMutex` guards global registries only (`GlobalFiles`, `GlobalTypes`).
- `NotFound` is a sentinel error; callers/resolvers are expected to return this exact value on misses.
- `Files.RegisterFile`:
  - rejects namespace conflicts (package/type name collisions).
  - allows duplicate file paths in registry, but treats same-path re-registration as conflict (policy-dependent).
- `checkGenProtoConflict` panics with upgrade guidance for known `genproto` moved WKTs.
- `Types.RegisterMessage/RegisterEnum/RegisterExtension`:
  - checks name conflicts; extensions also enforce unique `(containing message, field number)`.
- `FindExtensionByName` has MessageSet legacy fallback gated by `flags.ProtoLegacy`.

**Dependencies**
- Standard: `fmt`, `os`, `strings`, `sync`.
- Protobuf internals:
  - `internal/errors` (formatted errors),
  - `internal/flags` (legacy feature gate),
  - `internal/encoding/messageset` (MessageSet extension-name behavior).
- Public protobuf reflection API: `protoreflect`.

**Integration role**
- Core registry layer beneath protobuf reflection/type resolution in vendored runtime.
- Enables:
  - descriptor lookup by full name/path,
  - type lookup by name/URL (`Any.type_url`),
  - extension lookup by name or field number.
- Used transitively by generated protobuf code registration and dynamic operations (serialization, resolution).

**Risks / behavior edges**
- Default conflict behavior is `panic`: duplicate registrations can terminate process.
- Global mutable singletons + runtime registration ordering can create nondeterministic startup failures if dependencies double-register symbols.
- `FindFileByPath` returns error when multiple files share path (valid registry state, ambiguous query).
- Iteration order is undefined across `Range*` methods.
- `NotFound` is identity-sensitive; wrapping/substituting breaks fast-path contract.
- MessageSet compatibility branch depends on `flags.ProtoLegacy`; behavior can differ by build/runtime configuration.

**Study notes**
- Keep clear mental model of dual registries:
  - `Files` = descriptor namespace integrity.
  - `Types` = Go concrete type bindings.
- Conflict diagnostics are improved by `amendErrorWithCaller` + `goPackage`; useful when tracking vendored duplicate definitions.
- `findDescriptorInMessage` resolves nested members (enums/values/extensions/fields/oneofs/messages), so name resolution is not only top-level map lookup.

