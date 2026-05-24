# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/filetype/build.go

Source group: `group-028231-7eaa130ebf0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/filetype/build.go`

### Purpose
Builds runtime protobuf type metadata by combining:
- raw descriptor data (`filedesc.Builder` output), and
- generated Go types (`GoTypes`, `EnumInfos`, `MessageInfos`, `ExtensionInfos`).

It bridges descriptor-only structures into fully typed, registrable reflection objects (`protoreflect`/`protoregistry`).

### Important Symbols and Configuration
- `type Builder`
  - Core inputs:
    - `File filedesc.Builder`
    - `GoTypes []any` (declarations first, dependencies after)
    - `DependencyIndexes []int32` (5 concatenated dependency lists + reverse offsets trailer)
    - `EnumInfos`, `MessageInfos`, `ExtensionInfos`
    - `TypeRegistry` (defaults to `protoregistry.GlobalTypes`)
  - Contract assumptions are strict; length mismatches panic.
- `func (tb Builder) Build() Out`
  - Installs `resolverByIndex` into `tb.File.FileRegistry` for index-based dependency resolution.
  - Builds file descriptor, populates enum/message/extension info, registers each type.
  - Special-cases `google/protobuf/descriptor.proto` to set `descopts.*` concrete option message instances.
- `var goTypeForPBKind`
  - Maps scalar protobuf kinds to Go `reflect.Type` for extension type construction.
- `type depIdxs` / `Get(i, j int32)`
  - Decodes indexed dependency sublists via reverse-stored offsets.
- `type resolverByIndex`
  - Resolves enum/message descriptors by dependency index, preferring local file declarations, falling back to Go-type-based descriptor lookup via `pimpl.Export{}`.

### Dependencies
- Internal protobuf packages:
  - `internal/filedesc`, `internal/impl` (`pimpl`), `internal/descopts`
- Reflection/registry APIs:
  - `protoreflect`, `protoregistry`
- Go stdlib:
  - `reflect`

### Integration Role
This is a central assembly step in generated protobuf runtime initialization:
- Generated code prepares flattened type/dependency tables.
- `Builder.Build()` turns them into runtime descriptors and registers them globally (or custom registry).
- Index-based resolver reduces reliance on global name/path lookup for intra-file and known dependency linkage.

### Risks and Failure Modes
- Panics on malformed generated metadata:
  - enum/message/extension count mismatches.
  - registration conflicts/errors (`RegisterEnum/Message/Extension` panics).
- Implicit ordering invariants:
  - Flattened ordering and dependency index encoding must exactly match generator expectations.
- Global side effects:
  - Defaults to global registries; duplicate registrations across init paths can fail.
- Descriptor special-case:
  - Hard-coded `descriptor.proto` option message name matching; fragile if assumptions diverge.

### Study Notes
- Key concept: “flattened ordering” is the backbone; all indices and type slices depend on it.
- `DependencyIndexes` format is non-obvious: appended reverse offsets define sublist starts.
- Resolver strategy:
  - local declaration index => direct descriptor from `fbOut` slices,
  - otherwise => descriptor from Go type via internal export helpers.
- Map-entry messages are represented by `nil` in `GoTypes` and skipped during message info init.

