# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protodesc/desc_validate.go

Source group: `group-034509-98dcf9a415e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protodesc/desc.go`
- **Purpose:** Main constructor pipeline from `descriptorpb.FileDescriptorProto` / `FileDescriptorSet` into runtime `protoreflect.FileDescriptor` / `protoregistry.Files`.
- **Important symbols/config:** `Resolver` interface; `FileOptions` with `AllowUnresolvable`; `NewFile`, `NewFiles`, `FileOptions.New`, `FileOptions.NewFiles`, `addFileDeps`; `importSet` for duplicate/public-import tracking.
- **Dependencies:** Uses `internal/filedesc` for descriptor structs/placeholders, `protoregistry` for lookup/registration, `descriptorpb` for source protos, plus local init/resolve/validate helpers.
- **Integration role:** Orchestrates 3-phase build: allocate declarations (`desc_init.go`), resolve links/defaults (`desc_resolve.go`), enforce protobuf semantics (`desc_validate.go`), with edition feature initialization (`editions.go`).
- **Risks:** `AllowUnresolvable` can hide schema/linkage problems behind placeholders; edition support is range-gated with a testdata path exception; option imports are intentionally separate from normal symbol visibility (easy to misread).
- **Study notes:** Focus on syntax/edition handling, import dedup/public transitive import logic, source-location span parsing, and DFS dependency registration (`addFileDeps`) including cycle detection via temporary `nil` entries.

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protodesc/desc_init.go`
- **Purpose:** Phase-1 declaration materialization from descriptor protos into `filedesc` objects with stable storage and base metadata.
- **Important symbols/config:** `descsByName`; `init*Declarations` family for enums/messages/extensions/services/methods/fields/oneofs; `makeBase` (name validation, fullname derivation, duplicate detection); `mergeEditionFeatures` application per node.
- **Dependencies:** `internal/filedesc`, `protoreflect`, `descriptorpb`, cloned options via `proto.Clone`, name building via `internal/strs.Builder`.
- **Integration role:** Produces in-file symbol table and partially filled nodes before cross-reference resolution; preserves pointer stability by preallocating slices.
- **Risks:** `makeBase` only checks local duplicates (remote conflicts deferred until registry registration); enum value naming scope special-case is subtle and easy to break.
- **Study notes:** Track how raw proto fields are copied except deferred references/defaults/oneof/extendee handling, and how editions features can alter interpreted kind/cardinality (e.g., delimited message => group kind).

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protodesc/desc_resolve.go`
- **Purpose:** Phase-2 linker: resolves type/extendee/method I/O references, wires oneofs, parses defaults, and enforces import-scoped lookup.
- **Important symbols/config:** `resolver{local, remote, imports, allowUnresolvable}`; `resolveMessageDependencies`, `resolveExtensionDependencies`, `resolveServiceDependencies`; `findDescriptor` scope-walk algorithm; `partialName` + `unknownPrefix`; `unmarshalDefault`.
- **Dependencies:** `protoregistry` lookups, `filedesc` placeholders/default container, `defval.Unmarshal` for default literals.
- **Integration role:** Converts string references (`type_name`, `extendee`, method input/output) into concrete descriptors or placeholders, preparing objects for semantic validation.
- **Risks:** Relative-name fallback search can resolve unexpected outer scopes; “found but not imported” is explicitly rejected; placeholders may propagate unresolved states; default parsing has special fallback behavior for unresolved enums.
- **Study notes:** Understand lookup order (`scope`, parent scopes, global), import gate checks, and kind inference when field kind is unspecified (`k == 0`).

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protodesc/desc_validate.go`
- **Purpose:** Phase-3 semantic validator matching protoc-like constraints for enums, messages, extensions, groups, and map-entry shapes.
- **Important symbols/config:** `validateEnumDeclarations`, `validateMessageDeclarations`, `validateExtensionDeclarations`; helpers `isPackable`, `isOptionalMessage`, `checkValidGroup`, `checkValidMap`.
- **Dependencies:** `protowire` reserved number bounds, `filedesc` range validators, `flags.ProtoLegacy` gating legacy MessageSet, `genid` constants for canonical map entry fields.
- **Integration role:** Final guardrail before returning descriptors; rejects structurally valid-but-semantic-invalid descriptor graphs.
- **Risks:** Strict protoc parity may reject hand-crafted/borderline descriptor sets; proto3/open-enum and proto3-optional synthetic-oneof rules are easy failure points; MessageSet support is intentionally constrained.
- **Study notes:** Key hotspots are reserved/extension overlap checks, oneof field contiguity/synthetic ordering, map-entry canonical form checks, and proto3 restrictions on required fields/extensions.

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protodesc/editions.go`
- **Purpose:** Edition feature default loading, edition enum conversion, and parent-child feature merge logic (including Go-specific feature extension fields).
- **Important symbols/config:** global `defaults` + `defaultsCache`; `fromEditionProto`/`toEditionProto`; `getFeatureSetFor`; `mergeEditionFeatures`; `initFileDescFromFeatureSet`.
- **Dependencies:** embedded defaults blob (`internal/editiondefaults`), `filedesc.EditionFeatures`, `gofeaturespb` extension descriptor access via reflective API.
- **Integration role:** Supplies normalized edition behavior to file/message/field initialization and downstream validation/serialization behavior.
- **Risks:** Unsupported editions cause process exit in init/default resolution paths; cache guarded by mutex is global shared state; merge logic must tolerate dynamic/adversarial extension payloads (defensive checks are present).
- **Study notes:** Review fixed+overridable default merge, then explicit override merge; note reflective extraction of Go features avoids generated-message-only extension APIs.

### `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protodesc/proto.go`
- **Purpose:** Reverse conversion: reflective descriptors back to `descriptorpb` protos (`To*DescriptorProto` family).
- **Important symbols/config:** `ToFileDescriptorProto`, `ToDescriptorProto`, `ToFieldDescriptorProto`, `ToEnumDescriptorProto`, `ToServiceDescriptorProto`, `ToMethodDescriptorProto`, `fullNameOf`.
- **Dependencies:** `proto.Clone` for options copies, `defval.Marshal` for defaults, `strs.JSONCamelCase` compatibility behavior, `descriptorpb` output types.
- **Integration role:** Enables descriptor serialization/export/round-tripping from runtime descriptor objects, including source locations, dependencies, options, and editions metadata.
- **Risks:** Default marshal panics on non-enum marshal errors; unresolved placeholder names are emitted without leading dot via `unknownPrefix` handling; extension `json_name` behavior preserves historical protoc bug compatibility.
- **Study notes:** Pay attention to Editions-specific normalization (`GROUP`->`MESSAGE`, `REQUIRED`->`OPTIONAL` in serialized proto semantics) and optional imports exposure through non-standard `OptionImports()` interface detection.

