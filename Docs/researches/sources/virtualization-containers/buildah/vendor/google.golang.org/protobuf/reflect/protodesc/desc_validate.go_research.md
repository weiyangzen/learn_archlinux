# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/reflect/protodesc/desc_validate.go

Source group: `group-028244-670ad024b51c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/reflect/protodesc/desc.go`
- **Purpose**: Entry point for building runtime descriptors from `descriptorpb` protos (`NewFile`, `NewFiles`) with import/dependency handling and staged construction.
- **Important symbols/config**:
  - `Resolver` interface (`FindFileByPath`, `FindDescriptorByName`) defines dependency lookup contract.
  - `FileOptions.AllowUnresolvable` toggles placeholder-based permissive resolution.
  - `New` does a 3-stage pipeline: allocate declarations (`init*Declarations`) -> resolve references (`resolver`) -> validate (`validate*Declarations`).
  - Edition/syntax handling includes guardrails against unsupported editions except specific testdata prefix.
  - `importSet` and `importPublic` enforce import visibility and duplicate detection.
  - `NewFiles` + `addFileDeps` recursively topologically register files and detect cycles.
- **Dependencies**: Internal `filedesc`, `errors`, `strs`, `editionssupport`; reflection/registry APIs; descriptor protos.
- **Integration role**: Central bridge from serialized schema (`FileDescriptorProto`/`FileDescriptorSet`) to in-memory reflective graph used by protobuf runtime.
- **Risks**:
  - `AllowUnresolvable` can mask schema errors behind placeholders.
  - Import path uniqueness/public import propagation errors are strict and can fail late for complex sets.
  - Option imports are always allowed unresolved, which may hide option symbol issues.
- **Study notes**: Read this first to understand the end-to-end control flow and where `desc_init`, `desc_resolve`, and `desc_validate` are invoked.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/reflect/protodesc/desc_init.go`
- **Purpose**: Stage 1 initializer that allocates descriptor structs and copies declaration-local metadata from descriptor protos.
- **Important symbols/config**:
  - `descsByName` map tracks declared symbols and enforces uniqueness.
  - `initEnumDeclarations`, `initMessagesDeclarations`, `initExtensionDeclarations`, `initServiceDeclarations` build descriptor trees.
  - `makeBase` validates names, computes full names (special enum-value namespace behavior), sets parent/index links.
  - `mergeEditionFeatures` is applied per descriptor to inherit/override edition feature flags.
  - Options are `proto.Clone`’d before storing closures for descriptor options.
  - Field init sets number/cardinality/kind/json name plus edition-driven transforms (e.g., legacy required, delimited->group).
- **Dependencies**: `filedesc` layout types (`L0/L1/L2` layers), `descriptorpb`, feature merge from `editions.go`.
- **Integration role**: Produces a complete symbol table + skeletal descriptor graph before cross-reference resolution.
- **Risks**:
  - Incorrect full-name derivation would cascade into resolver failures.
  - Edition feature interactions can subtly rewrite field semantics.
  - `canBePacked` exists but is not used in this file; packing validity is enforced later.
- **Study notes**: Focus on `makeBase` and message/field init loops to understand how raw protos become structured nodes.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/reflect/protodesc/desc_resolve.go`
- **Purpose**: Stage 2 resolver that binds type/extendee/service method references and decodes defaults.
- **Important symbols/config**:
  - `resolver` combines `local` declarations + `remote` registry, constrained by `imports`.
  - `resolveMessageDependencies` wires oneofs, required-number cache, field type targets, defaults.
  - `resolveExtensionDependencies` resolves extendee + field type + defaults.
  - `resolveServiceDependencies` resolves RPC input/output messages.
  - `findDescriptor` implements protobuf lexical scope lookup (walks parent scopes), then remote lookup gated by imported files.
  - `partialName` models full-vs-relative references; `unknownPrefix "*."` marks unresolved-relative placeholders.
  - `unmarshalDefault` validates default applicability and supports enum fallback when permissive mode is enabled.
- **Dependencies**: `protoregistry` (`NotFound` semantics), `defval` for default parsing, `filedesc` placeholders.
- **Integration role**: Converts string/name references into concrete descriptor pointers and normalized runtime defaults.
- **Risks**:
  - Import-gated remote lookup can produce “found but not imported” failures that are easy to misdiagnose.
  - Placeholder fallback may defer hard failures to later consumers.
  - Default parsing has nuanced constraints (presence/composite/repeated) that can reject descriptors unexpectedly.
- **Study notes**: The scope search algorithm in `findDescriptor` is critical for understanding reference resolution behavior.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/reflect/protodesc/desc_validate.go`
- **Purpose**: Stage 3 semantic validator enforcing protobuf/protoc compatibility constraints after resolution.
- **Important symbols/config**:
  - `validateEnumDeclarations`: reserved checks, alias policy, open-enum rules, required first value rules.
  - `validateMessageDeclarations`: field uniqueness/reserved-range/extension-range checks, oneof invariants, proto3 restrictions, recursive nested validation.
  - `validateExtensionDeclarations`: number/cardinality constraints, extendee range checks, MessageSet rules, proto3 extension limitation to descriptor options.
  - Helpers: `isPackable`, `checkValidGroup`, `checkValidMap`, `isOptionalMessage`.
- **Dependencies**: `protowire` reserved number ranges; `flags.ProtoLegacy`; `genid` map field identities; `strs` normalization utilities.
- **Integration role**: Final correctness gate preventing malformed descriptors from entering registry/runtime.
- **Risks**:
  - Behavior depends on runtime flags (`ProtoLegacy`) and edition/proto3 mode.
  - Very strict protoc-compat checks can break non-standard generators.
  - Placeholder descriptors can bypass some checks until later use.
- **Study notes**: This file explains most user-visible schema validation errors; map/group/oneof checks are especially high-value to learn.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/reflect/protodesc/editions.go`
- **Purpose**: Edition feature-default loading, caching, and merge logic between parent descriptors and child feature sets.
- **Important symbols/config**:
  - `init()` unmarshals embedded `editiondefaults.Defaults` and hard-fails process on corruption.
  - `toEditionProto`/`fromEditionProto` map internal/runtime edition enums.
  - `getFeatureSetFor` selects defaults for an edition (linear search, cached by edition, supports unstable exception).
  - `mergeEditionFeatures` overlays child feature fields onto inherited parent `filedesc.EditionFeatures`.
  - Hardened Go-feature extension read via reflective descriptor lookup (works for generated and dynamic messages).
  - `initFileDescFromFeatureSet` applies defaults then explicit overrides.
- **Dependencies**: embedded defaults blob, `gofeaturespb` extension descriptor, `genid` field numbers, `proto.Clone/Merge`.
- **Integration role**: Supplies feature semantics used during initialization/validation (presence, enum openness, packing, encoding, JSON behavior, Go-specific toggles).
- **Risks**:
  - Unsupported edition/default mismatch terminates process (`os.Exit(1)`), not recoverable error.
  - Extension parsing is defensive, but malformed feature payload may silently ignore intended Go-specific settings.
- **Study notes**: Understand this file to reason about edition-driven behavior changes without changing schema syntax.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/reflect/protodesc/proto.go`
- **Purpose**: Reverse conversion from reflective descriptors back to `descriptorpb` messages (`To*DescriptorProto` family).
- **Important symbols/config**:
  - `ToFileDescriptorProto` serializes file metadata, imports/public deps, source locations, declarations, syntax/edition, option imports.
  - `ToDescriptorProto`, `ToFieldDescriptorProto`, `ToEnumDescriptorProto`, etc. recursively serialize all declaration kinds.
  - `ToFieldDescriptorProto` handles extension extendee, type/type_name precedence, proto3 optional, editions normalization (group->message, required->optional encoding compatibility), defaults marshaling.
  - `fullNameOf` strips `unknownPrefix "*."` for unresolved-relative placeholders and otherwise emits canonical dotted full names.
- **Dependencies**: `defval.Marshal`, `strs.JSONCamelCase`, `descriptorpb`, `proto.Clone`.
- **Integration role**: Enables descriptor round-tripping, export, and interoperability with tooling expecting `FileDescriptorProto`.
- **Risks**:
  - Panic path if default marshaling fails for non-enum fallback scenarios.
  - Back-compat normalization for Editions may surprise downstream tools that expect raw internal kinds/labels.
  - Placeholder/unresolved names are emitted best-effort and may produce non-canonical outputs.
- **Study notes**: Pair with `desc.go` to understand round-trip fidelity and where lossy/compatibility transforms are intentionally applied.

