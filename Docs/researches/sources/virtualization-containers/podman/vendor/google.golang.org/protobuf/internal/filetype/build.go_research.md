# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/filetype/build.go

Source group: `group-036009-47b54e761504`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/filetype/build.go`

**Purpose**
- Builds protobuf runtime type metadata by combining a raw `filedesc.Builder` output with generated Go type info.
- Registers enum/message/extension types into a type registry and wires dependency resolution through index-based lookup instead of name-based global lookup.

**Important symbols / configuration**
- `type Builder`: core input struct.
- `Builder.File` (`filedesc.Builder`): descriptor construction input.
- `Builder.GoTypes`: flattened declaration + dependency Go types; ordering is critical.
- `Builder.DependencyIndexes`: packed index lists (5 dependency categories) with reverse-appended offsets.
- `Builder.EnumInfos`, `Builder.MessageInfos`, `Builder.ExtensionInfos`: populated and registered during `Build()`.
- `Builder.TypeRegistry`: custom registry hook; defaults to `protoregistry.GlobalTypes`.
- `func (tb Builder) Build() Out`: main pipeline; panics on length mismatches/registration errors.
- `resolverByIndex`: resolver adapter that maps dependency indexes to local descriptors or external Go-type descriptors.
- `goTypeForPBKind`: scalar protobuf kind → Go `reflect.Type` map.
- `depIdxs.Get(i,j)`: decodes ith sub-list + jth element from packed dependency index layout.

**Dependencies**
- Internal protobuf packages: `descopts`, `filedesc`, `impl` (`pimpl`).
- Reflection/runtime: `reflect`, `protoreflect`.
- Registries: `protoregistry.GlobalFiles`, `protoregistry.GlobalTypes`.

**Integration role**
- Sits between generated code metadata arrays and protobuf reflection registries.
- Ensures local file descriptor build resolves references deterministically via index mapping.
- Performs runtime registration required for reflection, dynamic lookup, and extension handling.
- Special-cases `google/protobuf/descriptor.proto` to set concrete option message globals in `descopts`.

**Risks / sharp edges**
- Hard reliance on exact flattened ordering and array lengths; mismatches cause `panic`.
- Uses global registries by default, so side effects are process-wide.
- Registration errors are converted to `panic`, not returned errors.
- `descopts` mutation is global state and specific to descriptor file/package path; fragile if assumptions change.
- Extension dependency decoding (`listExtDeps = 2`) depends on correct dependency list packing.

**Study notes**
- Understand “flattened ordering” first; most invariants derive from it.
- Trace `DependencyIndexes` encoding/decoding with `depIdxs.Get` to verify how sub-list offsets are interpreted.
- Follow `resolverByIndex.FindEnumByIndex/FindMessageByIndex` for local-vs-external descriptor resolution boundary.
- Inspect neighboring generator/builder code that produces `GoTypes`, `DependencyIndexes`, and info slices to validate assumptions.

