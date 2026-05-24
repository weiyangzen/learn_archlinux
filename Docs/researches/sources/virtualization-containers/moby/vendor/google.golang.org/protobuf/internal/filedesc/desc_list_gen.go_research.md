# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filedesc/desc_list_gen.go

Source group: `group-034494-7e83ebd17b90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filedesc/build.go`
- **Purpose:** Entry-point builder that converts raw `FileDescriptorProto` bytes into a runtime `protoreflect.FileDescriptor` plus flattened descriptor slices.
- **Important symbols/config:** `Builder` (inputs: `RawDescriptor`, declaration counts, registries/resolvers), `Out`, `Build()`, `unmarshalCounts()`, dependency index list constants (`listFieldDeps`, `listExtTargets`, etc.), optional `resolverByIndex`.
- **Dependencies:** `protowire` for low-level wire parsing, `genid` for field numbers, `protoregistry` globals for fallback type/file resolution.
- **Integration role:** Feeds `newRawFile` (defined elsewhere), sets default global registries, and registers the built file into `FileRegistry` so later dependency lookups can resolve it.
- **Risks:** Heavy panic model (invalid structure, registration failure); assumes repeated fields are well-formed and counts match later allocation; wrong registry setup can lead to unresolved placeholders.
- **Study notes:** `Build` auto-derives counts only when all counts are zero; mixed partial count initialization is not auto-corrected.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filedesc/desc.go`
- **Purpose:** Core descriptor type system (`File`, `Message`, `Field`, `Enum`, `Service`, etc.) implementing `protoreflect` interfaces with staged initialization (L0/L1/L2).
- **Important symbols/config:** `Edition` enum and `EditionFeatures`; lazy init gate (`File.once`, `mu`, `lazyInitOnce`); feature-dependent methods (`HasPresence`, `IsPacked`, `EnforceUTF8`, `IsClosed`); `DefaultValue`/`unmarshalDefault`; surrogate files.
- **Dependencies:** `descopts` fallback options instances, `descfmt` formatting, `defval` default literal parsing, `messageset`, `genid`, `strs`, `protoreflect`.
- **Integration role:** Central runtime API surface used by parser/init code (`desc_init.go`, `desc_lazy.go`) and by reflection consumers; stores both parsed metadata and deferred option/relationship data.
- **Risks:** Concurrent lazy init correctness is critical; default bytes mutation triggers panic; several pseudo-internal APIs exempt from compatibility; placeholder handling can mask missing dependencies until later behavior.
- **Study notes:** L1 is eagerly required, L2 is deferred for raw descriptor builds; many field semantics are feature-driven (editions) instead of syntax-only.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filedesc/desc_init.go`
- **Purpose:** “Seed phase” parser: pre-allocates descriptor arrays and populates structural metadata from raw file bytes without fully resolving dependencies/options.
- **Important symbols/config:** `fileRaw`, `newRawFile`, `initDecls`/`alloc*`, `checkDecls`, `unmarshalSeed` for file/message/enum/extension/service, option-feature seed parsing (`unmarshalSeedOptions`).
- **Dependencies:** `protowire` and `genid` for direct wire decode; `strs.Builder` pool for name construction; editions feature helpers (`getFeaturesFor`, `unmarshalFeatureSet`).
- **Integration role:** Builds stable backing arrays in flattened ordering so later lazy/full parse can use pointer-stable descriptor elements and dependency index mapping.
- **Risks:** Strict contiguous-repeated-field assumptions (`panic("non-contiguous repeated field")`); cardinality mismatch panics; malformed fully-qualified names panic; edition feature use in non-editions syntax panics.
- **Study notes:** Top-level enum values are eagerly materialized (needed for registration), while many other parts defer to lazy/full phase.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filedesc/desc_lazy.go`
- **Purpose:** “Full/lazy phase” parser and resolver: fills L2 data, unmarshals options lazily, and resolves placeholder type dependencies.
- **Important symbols/config:** `lazyRawInit`, `unmarshalFull` methods per descriptor type, `resolveMessages`/`resolveExtensions`/`resolveServices`, dependency resolvers by index/name, `optionsUnmarshaler`.
- **Dependencies:** `proto.UnmarshalOptions` with `Builder.TypeResolver`; `descopts` option prototype vars; `protowire`/`genid`; placeholder constructors from `placeholder.go`.
- **Integration role:** Completes descriptor graph on first demand (`File.lazyInit`), connecting raw declarations to actual enum/message descriptors and converting temporary default-value bytes into typed defaults.
- **Risks:** Panics when descriptor option types are unavailable (descriptor package not imported); resolver fallback may leave placeholders; dependency index alignment must match generated metadata; subtle map/group normalization logic.
- **Study notes:** Distinguishes `nil` vs empty options bytes (`appendOptions`) so “unpopulated” vs “present but empty” options are preserved.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filedesc/desc_list.go`
- **Purpose:** Collection/list utilities and validators for names, ranges, field numbers, oneof field lookups, imports, and source locations.
- **Important symbols/config:** `Names`, `EnumRanges`, `FieldRanges`, `FieldNumbers`, `OneofFields`, `SourceLocations`, `ByDescriptor` path reconstruction, `CheckValid`/`CheckOverlap`.
- **Dependencies:** `sort`, `sync`, `math`, `protowire` bounds, `genid` path constants, internal `errors` and `descfmt`.
- **Integration role:** Provides lookup/indexing behavior behind descriptor accessors (e.g., range membership, by-name/by-number, source mapping).
- **Risks:** Range semantics differ (`EnumRanges` inclusive end vs `FieldRanges` stored exclusive-end); path-key compression may fall back to string for large/invalid segments; invalid parent file in `ByDescriptor` returns empty location silently.
- **Study notes:** Many maps are built lazily with `sync.Once`; duplicate-name detection exists for `Names`, but generated list maps often keep first occurrence silently.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filedesc/desc_list_gen.go`
- **Purpose:** Generated implementations of descriptor list types (`Enums`, `Messages`, `Fields`, etc.) with indexed lookup helpers.
- **Important symbols/config:** Per-list `lazyInit()` map indexes (`byName`, `byNum`, `byJSON`, `byText`), plus group-name lowercase compatibility aliases in `Fields`.
- **Dependencies:** `sync.Once`, `descfmt`, `protoreflect`; `isGroupLike` from `desc.go`.
- **Integration role:** Backing containers returned by descriptor API methods like `File.Messages()`, `Message.Fields()`, `Service.Methods()`.
- **Risks:** Duplicate keys are first-wins (later duplicates ignored); requires descriptors to be fully named/numbered before lazy map build for consistent lookup behavior.
- **Study notes:** Generated file; manual edits are not expected and would likely be overwritten by generation tooling.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filedesc/editions.go`
- **Purpose:** Loads and applies protobuf Editions default feature sets, including Go-specific extensions, and exposes edition-to-feature resolution.
- **Important symbols/config:** `defaultsCache/defaultsKeys`, `init()` wiring for surrogate descriptors, `unmarshalFeatureSet`, `unmarshalGoFeature`, `getFeaturesFor`.
- **Dependencies:** Embedded defaults bytes from `internal/editiondefaults`, wire decoding via `protowire`, field constants from `genid`.
- **Integration role:** Provides baseline `EditionFeatures` inherited during descriptor seed/full parsing; feature inheritance drives behavior in field/message/enum methods.
- **Risks:** Unknown feature field numbers panic; unsupported edition panic; correctness depends on `defaultsKeys` ordering from unmarshaled data (assumed monotonic for lookup loop).
- **Study notes:** Some features are intentionally ignored at runtime (naming style/default visibility) because enforcement is expected in `protoc`.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filedesc/placeholder.go`
- **Purpose:** Minimal placeholder descriptor implementations used when referenced files/types cannot yet be resolved.
- **Important symbols/config:** `PlaceholderFile`, `PlaceholderEnum`, `PlaceholderEnumValue`, `PlaceholderMessage`; shared empty list singletons.
- **Dependencies:** `descopts` default option stubs, `protoreflect` interfaces, `pragma`.
- **Integration role:** Allows descriptor graph construction to proceed with unresolved dependencies; later resolver passes may replace placeholders with real descriptors.
- **Risks:** Placeholders return sparse metadata (`ParentFile=nil`, empty members); consumers that assume fully-resolved descriptors may misbehave; some methods panic by design (`ExtensionRangeOptions` on placeholder message).
- **Study notes:** `IsPlaceholder()` is the intended guard for downstream logic that needs to distinguish unresolved symbols.

## `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/internal/filedesc/presence.go`
- **Purpose:** Encapsulates presence-bitmap policy for fields, including lazy-field eligibility.
- **Important symbols/config:** `UsePresenceForField(fd) (usePresence, canBeLazy)` decision tree for oneof/map/message/scalar cases.
- **Dependencies:** Only `protoreflect`; uses a local interface assertion to call pseudo-internal `IsLazy()`.
- **Integration role:** Likely consulted by runtime/codec layers deciding memory layout and lazy decode strategy for generated/runtime message handling.
- **Risks:** Assumes `fd` supports `IsLazy()` when kind is message/group; behavior hinges on synthetic-oneof detection for proto3 optional semantics.
- **Study notes:** Non-synthetic oneof fields explicitly bypass presence bitmap; message/group fields only use bitmap when lazy.

