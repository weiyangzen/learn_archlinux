# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/filedesc/desc_list_gen.go

Source group: `group-028230-4cb4ab447012`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `build.go`
- **Purpose**: Entry-point builder that turns raw `FileDescriptorProto` bytes into runtime `protoreflect.FileDescriptor` plus flattened enum/message/extension/service slices.
- **Important symbols/config**:
  - `Builder` inputs: `RawDescriptor` (required), counts (`NumEnums`, etc.), `TypeResolver`, `FileRegistry`, `GoPackagePath`.
  - `Build()` auto-derives counts when all counts are zero, defaults resolvers/registries to globals, constructs via `newRawFile`, registers file.
  - `resolverByIndex` + list constants (`listFieldDeps`, `listExtTargets`, etc.) define index-based dependency lookup contract.
  - `unmarshalCounts` recursively counts declarations from wire bytes.
- **Dependencies**: `protowire` parsing, `genid` field numbers, `protoregistry` globals, `protoreflect` interfaces.
- **Integration role**: Orchestrates init pipeline before `desc_init`/`desc_lazy` do seed/full parse and dependency resolution.
- **Risks**: Panics on malformed descriptors or registration conflicts; assumes wire format consistency and contiguous repeated-field layout downstream.
- **Study notes**: Start here to understand lifecycle and the flattened-order indexing contract used later for dependency resolution.

### `desc.go`
- **Purpose**: Core descriptor model types implementing `protoreflect` APIs (`File`, `Message`, `Field`, `Enum`, `Extension`, `Service`, etc.).
- **Important symbols/config**:
  - L0/L1/L2 split: eager identity/meta vs lazy heavy data.
  - `Edition` enum + `EditionFeatures` govern semantics (presence, packed, UTF-8, JSON, API level, etc.).
  - Lazy init primitives: `File.lazyInit`, `lazyInitOnce`, `once` flag + mutex.
  - Default handling: `defaultValue`, `DefaultValue`, `unmarshalDefault`, mutation guard for `[]byte` defaults.
  - Naming helpers: `stringName`, `isGroupLike`.
  - Surrogate files (`SurrogateProto2/Proto3/Edition2023`) for standalone construction.
- **Dependencies**: `descopts`, `descfmt`, `defval`, `messageset`, `genid`, `strs`, `protoreflect`.
- **Integration role**: Canonical in-memory representation consumed by reflection and generated code/runtime.
- **Risks**: Many invariants are “must be consistent”; violations panic or produce subtle behavior (oneof links, default enums, map/group semantics).
- **Study notes**: Track where values come from (seed/full parse) vs computed lazily; many accessors look simple but depend on earlier resolver steps.

### `desc_init.go`
- **Purpose**: Fast “seed” parse from raw bytes to allocate/stamp descriptor skeletons and key metadata before full lazy parse.
- **Important symbols/config**:
  - `newRawFile` creates `File`, preallocates declaration pools, seeds parse, eagerly resolves extension extendees, runs `checkDecls`.
  - `initDecls`/`alloc*` preserve stable addresses by preallocating exact capacities.
  - `unmarshalSeed` scans top-level fields, enforces contiguous repeated blocks, records section offsets, initializes syntax/edition/options/features.
  - Per-type `unmarshalSeed` methods set names, counts, visibility, map-entry/message-set/lazy basics, placeholders for unresolved refs.
  - `nameBuilderPool` reuses `strs.Builder`.
- **Dependencies**: `protowire`, `genid`, `strs`, `protoreflect`, edition feature helpers.
- **Integration role**: Establishes flattened ordering and identity graph required by lazy full parse and dependency index mapping.
- **Risks**: Panics on non-contiguous repeated fields, invalid syntax, malformed fully-qualified names; incorrect counts trigger `mismatching cardinality`.
- **Study notes**: Critical for understanding why later code can safely take pointers into slices and resolve by index.

### `desc_lazy.go`
- **Purpose**: Full lazy parse of raw descriptor payload and late resolution of type/method/default dependencies.
- **Important symbols/config**:
  - `File.lazyRawInit` sequence: `unmarshalFull` -> `resolveMessages` -> `resolveExtensions` -> `resolveServices`.
  - `resolve*Dependency` tries `resolverByIndex`, then local declarations, then registry by full name, else placeholder.
  - `unmarshalFull` methods parse options, reserved ranges, oneofs/fields/methods, imports and option imports.
  - `optionsUnmarshaler` creates per-options lazy decode closure with `proto.UnmarshalOptions{AllowPartial:true, Resolver:db.TypeResolver}`.
  - `appendOptions` distinguishes nil (unset) vs empty (explicit).
- **Dependencies**: `protowire`, `proto`, `descopts`, `genid`, `strs`, `sync`, `reflect`.
- **Integration role**: Converts seed skeletons into fully usable descriptors only when needed, minimizing init-time work.
- **Risks**: Panics if descriptor options package not imported (`*p == nil`), unmarshal errors, or inconsistent oneof/type wiring; dependency resolver quality impacts placeholder leakage.
- **Study notes**: Best file to inspect for deferred-cost behavior and cross-file/type resolution semantics.

### `desc_list.go`
- **Purpose**: Generic list/index utilities for descriptor subcollections (imports, names, ranges, oneof fields, source locations).
- **Important symbols/config**:
  - Lazy index maps via `sync.Once` (`Names`, `OneofFields`, `SourceLocations`).
  - Validation helpers: `CheckValid` for names/ranges, `CheckOverlap` for field ranges.
  - Range semantics: enum ranges end-inclusive; field ranges stored end-exclusive but exposed inclusive via helper.
  - `SourceLocations.ByDescriptor` builds descriptor path dynamically using `genid` field-number segments.
  - `pathKey` optimized small-path comparable key (array fast path, string fallback).
- **Dependencies**: `protoreflect`, `protowire`, `genid`, `descfmt`, internal `errors`, `math`, `sort`, `sync`.
- **Integration role**: Powers lookup/validation APIs exposed through descriptor accessors.
- **Risks**: Off-by-one misunderstandings on field-range representation; path mapping returns empty location on parent mismatch/non-standard descriptor ancestry.
- **Study notes**: Useful when debugging reflection lookups (`ByName`, source spans, reserved/extension range checks).

### `desc_list_gen.go`
- **Purpose**: Generated typed list wrappers for descriptor sets (`Enums`, `Messages`, `Fields`, `Services`, etc.) with lazy indexes.
- **Important symbols/config**:
  - Uniform API: `Len`, `Get`, `ByName` (+ `ByNumber`/`ByJSONName`/`ByTextName` where relevant).
  - `Fields.lazyInit` includes proto2 group compatibility aliases (lowercased JSON/text name fallbacks when `isGroupLike`).
  - First-seen wins in duplicate-name/number index maps.
- **Dependencies**: `protoreflect`, `descfmt`, `sync`, `strings`, `pragma`.
- **Integration role**: Backing collections used directly by descriptor accessor methods in `desc.go`.
- **Risks**: Duplicate declarations silently shadow later entries in maps (by design); could surprise diagnostics if upstream data invalid.
- **Study notes**: Mostly boilerplate; inspect `Fields` behavior for most non-trivial lookup edge cases.

### `editions.go`
- **Purpose**: Parses edition default feature sets and computes effective `EditionFeatures` inheritance/overrides.
- **Important symbols/config**:
  - Global caches: `defaultsCache`, `defaultsKeys`.
  - `init()` loads `editiondefaults.Defaults` and seeds surrogate-file feature sets.
  - `unmarshalFeatureSet` and `unmarshalGoFeature` decode protobuf feature fields into runtime booleans/ints.
  - `getFeaturesFor` selects nearest lower/equal edition default.
  - `featuresFromParentDesc` supports inheritance from `File`/`Message`.
- **Dependencies**: `editiondefaults` embedded defaults blob, `protowire`, `genid`, `protoreflect`.
- **Integration role**: Central policy source for edition-driven behavior used during seed/full parse and field semantics.
- **Risks**: Unknown feature fields panic; unsupported edition panics; relies on defaults ordering in `defaultsKeys`.
- **Study notes**: Key to understanding post-proto2/proto3 semantics migration (2023/2024 editions, Go-specific feature extensions).

### `placeholder.go`
- **Purpose**: Placeholder descriptor implementations used when dependencies cannot yet be fully resolved.
- **Important symbols/config**:
  - `PlaceholderFile`, `PlaceholderEnum`, `PlaceholderEnumValue`, `PlaceholderMessage`.
  - Return minimal identity data (`Path` or `FullName`), `IsPlaceholder()==true`, and empty descriptor collections.
  - Shared empty singleton lists/ranges to avoid allocations.
- **Dependencies**: `protoreflect`, `descopts`, `pragma`.
- **Integration role**: Keeps descriptor graph usable under partial resolution; later resolver passes can replace placeholders when possible.
- **Risks**: Consumers that assume non-placeholder rich metadata may misbehave; one method (`ExtensionRangeOptions`) intentionally panics on invalid index.
- **Study notes**: Check `IsPlaceholder()` before relying on options, parent links, or detailed structure.

### `presence.go`
- **Purpose**: Determines whether generated/runtime presence bitmap should track a field, and whether lazy semantics apply.
- **Important symbols/config**:
  - `UsePresenceForField(fd) (usePresence, canBeLazy)`.
  - Excludes non-synthetic oneofs and maps from bitmap.
  - Message/group fields: bitmap only when field is lazy.
  - Scalar/other fields: bitmap follows `fd.HasPresence()`.
- **Dependencies**: `protoreflect`.
- **Integration role**: Small policy hook likely consumed by codegen/runtime memory/layout logic for field presence tracking.
- **Risks**: Relies on runtime type assertion for `IsLazy()` support on message/group fields; semantic changes to synthetic oneof handling impact proto3 optional behavior.
- **Study notes**: Compact but important for wire/API correctness and memory tradeoffs in generated structs/runtime internals.

