# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/filetype/build.go

Source group: `group-037760-92923278a429`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/filetype/build.go`

### Purpose
Builds runtime protobuf type descriptors (`protoreflect.FileDescriptor` plus enum/message/extension type metadata) from:
- a raw file descriptor builder (`filedesc.Builder`), and
- generated Go types (`GoTypes`) + dependency index tables.

It bridges static descriptor data and concrete Go reflection types, then registers the resulting types into a type registry.

### Important Symbols / Configuration
- `type Builder`
  - Core inputs:
    - `File filedesc.Builder`
    - `GoTypes []any`: flattened declarations first (enums then messages), then external dependencies.
    - `DependencyIndexes []int32`: compact index table for 5 dependency lists (message fields, extension targets, extension refs, service inputs, service outputs), with reverse-appended offsets.
    - `EnumInfos []pimpl.EnumInfo`, `MessageInfos []pimpl.MessageInfo`, `ExtensionInfos []pimpl.ExtensionInfo`
    - `TypeRegistry` interface (defaults to `protoregistry.GlobalTypes`).
- `func (tb Builder) Build() Out`
  - Installs `resolverByIndex` into `tb.File.FileRegistry` to resolve deps by precomputed indices.
  - Validates enum/message/extension info lengths, panics on mismatch.
  - Populates reflect types/descriptors and registers enum/message/extension types.
  - Special-cases `google/protobuf/descriptor.proto` to seed `descopts.*` concrete option message singletons.
- `goTypeForPBKind`
  - Maps scalar `protoreflect.Kind` to Go `reflect.Type` for extension element typing.
- `type depIdxs []int32` + `Get(i,j)`
  - Decodes sublist element via reverse offset table.
- `resolverByIndex`
  - `FindEnumByIndex` / `FindMessageByIndex`: resolves to local file decls when index is within local enum+message span, otherwise asks `pimpl.Export{}` for descriptor from Go type.

### Dependencies
- Internal protobuf packages:
  - `internal/filedesc`, `internal/impl` (`pimpl`), `internal/descopts`
- Public reflection/registry APIs:
  - `protoreflect`, `protoregistry`
- Go reflection:
  - `reflect`

### Integration Role
This is a key assembly point used by generated protobuf init paths:
- turns descriptor literals + generated Go structs/enums into live runtime types,
- ensures dependency resolution is deterministic/index-based instead of only global-name lookup,
- registers types for reflection, Any resolution, extensions, and service/method type links across the protobuf runtime.

### Risks / Failure Modes
- Hard panics on shape mismatches (`EnumInfos`/`MessageInfos`/`ExtensionInfos` vs built descriptor counts).
- Correctness depends on exact flattened-order contract between generated tables and runtime traversal.
- `DependencyIndexes` encoding is compact but non-obvious; bad offsets can silently resolve wrong descriptors before surfacing elsewhere.
- Global registries (`GlobalFiles`, `GlobalTypes`) remain fallback/shared state; registration conflicts can panic via returned errors.
- `descriptor.proto` special-case uses type assertions to `protoreflect.ProtoMessage`; invalid `GoTypes` content would panic.

### Study Notes
- Understand flattened ordering first; everything else (GoTypes slices and dep index lookup) depends on it.
- Track split between “local declaration index” vs “external dependency index” in resolver methods.
- The reverse-offset trick in `depIdxs.Get` is central to decoding dependency sublists.
- Map-entry messages are represented by `nil` in `GoTypes` and intentionally skipped for `MessageInfos` population.

