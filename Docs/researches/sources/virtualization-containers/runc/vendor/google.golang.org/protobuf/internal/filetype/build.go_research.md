# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/filetype/build.go

Source group: `group-037184-d5850c8ce2e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/filetype/build.go`

### Purpose
Builds runtime protobuf type metadata by combining a raw `filedesc.Builder` output with Go type bindings (`GoTypes`) and dependency index tables. It finalizes enum/message/extension type info and registers them into a type registry.

### Important symbols / configuration
- `type Builder`
  - Core inputs:
    - `File filedesc.Builder`: low-level descriptor builder.
    - `GoTypes []any`: flattened declaration + dependency Go types.
    - `DependencyIndexes []int32`: packed index lists for field/ext/service type references.
    - `EnumInfos []pimpl.EnumInfo`, `MessageInfos []pimpl.MessageInfo`, `ExtensionInfos []pimpl.ExtensionInfo`.
    - `TypeRegistry`: pluggable registry interface (defaults to `protoregistry.GlobalTypes`).
  - Contract-heavy: multiple length checks panic on mismatch.
- Flattened ordering comment is critical: enum/message/extension/service traversal order drives all index alignment.
- `func (tb Builder) Build() Out`
  - Wraps resolver with `resolverByIndex` to resolve dependencies by index (instead of global lookup).
  - Builds file descriptor via `tb.File.Build()`.
  - Initializes and registers enum/message/extension types.
  - Special-case hook for `google/protobuf/descriptor.proto`: sets concrete option message globals in `descopts`.
- `goTypeForPBKind`
  - Mapping from scalar protobuf kinds to Go reflection types, used for extension type construction.
- `type depIdxs` + `Get(i,j)`
  - Decodes sub-list offsets from reverse-appended tail metadata.
- `resolverByIndex`
  - `FindEnumByIndex` / `FindMessageByIndex` resolve either in-file descriptors or external descriptors via `pimpl.Export{}` and `goTypes`.

### Dependencies
- Internal protobuf packages:
  - `internal/filedesc`, `internal/impl` (`pimpl`), `internal/descopts`.
- Public reflect/registry APIs:
  - `protoreflect`, `protoregistry`.
- `reflect` stdlib for dynamic type wiring.

### Integration role
This is the bridge between generated/static descriptor data and runtime reflection/type registry behavior. It ensures:
- descriptor graph can resolve type references quickly by numeric index,
- concrete Go enum/message/extension types are attached to descriptors,
- global/type registry visibility for reflection-based operations.

### Risks / sharp edges
- Panics on metadata mismatch (`EnumInfos`, `MessageInfos`, `ExtensionInfos` lengths) and registration errors.
- Correctness depends on strict flattened ordering and exact `DependencyIndexes` encoding.
- `nil` message go-type is treated as map entry sentinel; wrong `nil` placement can silently skip registration.
- Global mutable side effect for descriptor options (`descopts.*`) is path/package-name gated and special-case sensitive.

### Study notes
- Treat `GoTypes` + `DependencyIndexes` as a compact ABI between codegen and runtime.
- Understand the 5 dependency sub-lists and reverse offset footer; this is key to following `depIdxs.Get`.
- `resolverByIndex` enables local-first resolution and only falls back to descriptor extraction from external Go types when index points outside in-file declarations.

