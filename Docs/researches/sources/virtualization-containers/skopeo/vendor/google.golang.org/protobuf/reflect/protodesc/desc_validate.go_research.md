# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/reflect/protodesc/desc_validate.go

Source group: `group-037773-c4a42e47f9d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/reflect/protodesc/desc.go`

- **Purpose**: Entry point for building `protoreflect.FileDescriptor` / `protoregistry.Files` from `descriptorpb` protos (`FileDescriptorProto`, `FileDescriptorSet`), including syntax/edition setup, import wiring, source locations, declaration init, dependency resolution, and validation.
- **Important symbols/config**:
  - `Resolver` interface (`FindFileByPath`, `FindDescriptorByName`) governs external symbol lookup.
  - `FileOptions.AllowUnresolvable` enables placeholder descriptors for missing imports/types/default enum values/method I/O/extendees.
  - `NewFile`, `FileOptions.New`, `NewFiles`, `addFileDeps`.
  - Edition gating checks `editionssupport.Minimum/Maximum` with special-case testdata path.
  - `importSet` tracks direct/public imports and prevents duplicate import paths.
- **Dependencies**:
  - Internal: `filedesc`, `errors`, `strs`, `editionssupport`.
  - Reflection/registry: `protoreflect`, `protoregistry`.
  - Schema protos: `descriptorpb`.
  - Uses resolver + later helpers from sibling files (`init*`, `resolve*`, `validate*`).
- **Integration role**: Central constructor pipeline used by vendored protobuf runtime consumers (here via skopeo’s vendored tree) to materialize runtime descriptors from serialized schema metadata.
- **Risks**:
  - `AllowUnresolvable` can mask real schema issues by producing placeholders.
  - Import/public-import dedup and cycle-like conditions are strict; malformed descriptor sets fail early.
  - Edition unsupported => hard error (except explicit testdata escape hatch).
- **Study notes**:
  - Three-phase flow is key: **declare names** → **resolve references** → **validate semantics**.
  - `OptionDependency` handling is intentionally separate from normal imports to avoid symbol leakage.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/reflect/protodesc/desc_init.go`

- **Purpose**: Phase-1 declaration initializer; allocates descriptor structs and copies local metadata from descriptor protos without resolving cross-type references.
- **Important symbols/config**:
  - `descsByName` local symbol table.
  - `initEnumDeclarations`, `initMessagesDeclarations`, `initFieldsFromDescriptorProto`, `initExtensionDeclarations`, `initServiceDeclarations`, etc.
  - `makeBase` validates names, builds full names, enforces no duplicate declarations.
  - `canBePacked` helper for packed eligibility logic (scalar repeated only, excluding string/bytes/message/group).
  - Edition feature merge at each scope (`mergeEditionFeatures`).
- **Dependencies**:
  - `filedesc` internal descriptor structs (`L0/L1/L2` layering).
  - `descriptorpb` options/features; `proto.Clone` for option safety.
- **Integration role**: Produces stable in-memory descriptor graph skeleton consumed by resolver/validator phases.
- **Risks**:
  - Any invalid nested name or duplicate full name aborts construction.
  - Deferred fields (type names/extendees/default parsing/oneof linking) mean later phases are required for correctness.
- **Study notes**:
  - Preallocating slices “to ensure stable pointers” is important because subsequent wiring stores pointers into these arrays.
  - Enum value full names are siblings of enum parent namespace (special naming rule in `makeBase`).

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/reflect/protodesc/desc_resolve.go`

- **Purpose**: Phase-2 dependency resolver; binds fields/extensions/methods to concrete enum/message descriptors and parses defaults.
- **Important symbols/config**:
  - `resolver` struct: `local`, `remote`, `imports`, `allowUnresolvable`.
  - `resolveMessageDependencies`, `resolveExtensionDependencies`, `resolveServiceDependencies`.
  - `findDescriptor` scope-walk resolution strategy (relative names bubble up parent scopes).
  - `partialName` (supports full `.name` and relative names; placeholder `*.` prefix for unknown roots).
  - `unmarshalDefault` via `defval.Unmarshal` with relaxed fallback for unresolved enums.
- **Dependencies**:
  - Remote resolution through `Resolver` and `protoregistry`.
  - Placeholder constructors in `filedesc`.
  - `defval` for default literal parsing.
- **Integration role**: Converts syntactic references (`type_name`, `extendee`, method I/O names) into linked runtime descriptors constrained by import visibility.
- **Risks**:
  - “Found but not imported” is a hard failure (strict import hygiene).
  - Unknown kinds + `AllowUnresolvable` can yield dual placeholder enum/message handles.
  - Default value parsing failures can be subtle, especially enum defaults with unresolved symbols.
- **Study notes**:
  - Resolution checks local declarations before remote registry.
  - Relative name lookup order mirrors protoc scoping behavior.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/reflect/protodesc/desc_validate.go`

- **Purpose**: Phase-3 semantic validator enforcing protobuf rules for enums/messages/extensions/maps/groups/oneofs/proto2-proto3 constraints.
- **Important symbols/config**:
  - `validateEnumDeclarations`, `validateMessageDeclarations`, `validateExtensionDeclarations`.
  - Helpers: `isPackable`, `checkValidGroup`, `checkValidMap`, `isOptionalMessage`.
  - Uses runtime flag `flags.ProtoLegacy` for MessageSet acceptance.
  - Proto3/edition-specific restrictions (e.g., required fields disallowed, extension limitations).
- **Dependencies**:
  - `protowire` reserved field number ranges.
  - `genid` map-entry canonical key/value field identities.
  - `strs` naming transforms (enum prefix checks, JSON camel casing).
- **Integration role**: Final gate to prevent constructing inconsistent descriptors even if parsing and resolution succeeded.
- **Risks**:
  - Highly strict compatibility checks may reject legacy/quirky descriptors.
  - Map/group validation encodes protoc-specific behavior; divergence from producer toolchains could surface.
- **Study notes**:
  - Oneof ordering logic distinguishes synthetic proto3-optional oneofs and enforces placement after real oneofs.
  - Extension validation has explicit proto3 exception only for descriptor option messages.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/reflect/protodesc/editions.go`

- **Purpose**: Edition feature-default loading and merge logic bridging descriptor proto `FeatureSet` into internal `filedesc.EditionFeatures`.
- **Important symbols/config**:
  - Global `defaults` loaded from embedded `editiondefaults.Defaults` at init.
  - `getFeatureSetFor` caches merged defaults per edition (`defaultsCache` + mutex).
  - `fromEditionProto` / `toEditionProto`.
  - `mergeEditionFeatures` overlays child feature settings on inherited parent features, including Go-specific extension features.
  - `initFileDescFromFeatureSet` initializes file edition features from defaults then explicit overrides.
- **Dependencies**:
  - Embedded defaults blob (`internal/editiondefaults`).
  - `gofeaturespb` extension field descriptors, `genid` field numbers.
- **Integration role**: Provides consistent edition-aware semantics used during descriptor initialization in `desc.go` / `desc_init.go`.
- **Risks**:
  - Unsupported edition in defaults path can trigger `os.Exit(1)` (process-terminating behavior).
  - Defensive handling avoids panics with dynamic/adversarial messages, but init/default load failures are fatal.
- **Study notes**:
  - Merge order matters: parent → edition defaults → explicit child feature overrides.
  - Go-specific feature extraction intentionally avoids generated-message-only extension APIs.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/reflect/protodesc/proto.go`

- **Purpose**: Reverse conversion path: runtime `protoreflect` descriptors back to `descriptorpb` protos (`To*DescriptorProto` family).
- **Important symbols/config**:
  - `ToFileDescriptorProto`, `ToDescriptorProto`, `ToFieldDescriptorProto`, `ToEnumDescriptorProto`, `ToServiceDescriptorProto`, etc.
  - Preserves imports/public imports, source locations, options, visibility, edition, and option imports (via optional interface).
  - `fullNameOf` handles placeholder-relative names by stripping `*.` prefix; normal names emitted as `.fully.qualified`.
  - Editions normalization in fields: group/required represented compatibly for downstream consumers.
- **Dependencies**:
  - `defval.Marshal` for default literal serialization.
  - `strs.JSONCamelCase` workaround for legacy extension `json_name` quirk.
- **Integration role**: Enables descriptor serialization/export/round-tripping from runtime reflection objects.
- **Risks**:
  - Default marshaling can panic on unexpected non-enum failures (`panic(fmt.Sprintf(...))` path).
  - Subtle behavior differences for placeholders and editions compatibility rewrites may affect strict round-trip expectations.
- **Study notes**:
  - Code accounts for descriptors that are `FileImport` wrappers and for optional runtime interfaces (`Edition()`, `OptionImports()`).
  - Most option payloads are cloned to avoid aliasing mutable option messages.

