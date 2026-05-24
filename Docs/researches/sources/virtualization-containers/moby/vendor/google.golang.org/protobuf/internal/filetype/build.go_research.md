# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filetype/build.go

Source group: `group-034495-d782ecb5a890`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filetype/build.go`

**Purpose**
- Converts a raw protobuf file descriptor build (`filedesc.Builder`) plus generated Go type metadata into runtime `protoreflect` type descriptors.
- Bridges descriptor-only data with concrete Go enum/message/extension types, then registers them into a type registry.

**Important symbols / configuration**
- `type Builder`: central input contract.
- `Builder.GoTypes`: flattened declaration types first, then dependency types; ordering is critical.
- `Builder.DependencyIndexes`: packed dependency index table with 5 logical sublists (message fields, extension targets, extension field deps, service inputs, service outputs) and reverse-appended offsets.
- `Builder.EnumInfos`, `MessageInfos`, `ExtensionInfos`: output-side typed wrappers expected to match built descriptor counts.
- `Build()`: orchestrates resolver injection, descriptor build, type binding, and registry registration.
- `resolverByIndex`: dependency resolver that resolves by index (fast/local) before falling back to file registry/name lookup behavior.
- `goTypeForPBKind`: scalar protobuf kind -> Go `reflect.Type` map used for non-message/enum extension fields.
- `depIdxs.Get(i,j)`: index indirection into packed dependency table.

**Dependencies**
- Internal protobuf packages: `filedesc`, `impl` (`pimpl`), `descopts`.
- Reflection/registry APIs: `protoreflect`, `protoregistry`.
- Go `reflect` for runtime type binding.

**Integration role**
- Core runtime wiring used by generated protobuf code paths: it finalizes file descriptors and registers enum/message/extension types so reflection, dynamic lookup, and extension handling work consistently.
- Special-cases `google/protobuf/descriptor.proto` to seed `descopts` global option message prototypes.

**Risks / failure modes**
- Strict length/order coupling: mismatches in `EnumInfos`/`MessageInfos`/`ExtensionInfos` vs built descriptors panic.
- Dependency index corruption or wrong flattened ordering can cause incorrect type resolution or index panics.
- Uses global registries by default (`GlobalFiles`, `GlobalTypes`), so duplicate registration or cross-package init ordering can panic.
- Map-entry messages are represented as `nil` in `GoTypes`; incorrect handling can silently skip expected bindings.

**Study notes**
- Focus first on flattened-order invariants; most correctness depends on generation-time ordering matching this file.
- Trace `resolverByIndex.FindEnumByIndex/FindMessageByIndex` to understand “local declaration vs external Go type” resolution split.
- The `descriptor.proto` option-type patch is a key historical compatibility hook worth remembering when debugging custom option behavior.

