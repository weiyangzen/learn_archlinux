# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/reflect/protodesc/desc_validate.go

Source group: `group-036022-a781514770d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/reflect/protodesc/desc.go`
- **Purpose**: Entry point for building runtime `protoreflect.FileDescriptor` graphs from `descriptorpb.FileDescriptorProto`/`FileDescriptorSet`.
- **Important symbols/config**:
  - `Resolver` interface: `FindFileByPath`, `FindDescriptorByName`.
  - `FileOptions.AllowUnresolvable`: permits placeholder descriptors for unresolved imports/types/default enum values/extendees/service I/O.
  - `NewFile`, `FileOptions.New`: parse syntax/edition, clone options, import handling, source locations, 3-phase pipeline (init declarations → resolve refs → validate).
  - `NewFiles`, `addFileDeps`: bulk load with duplicate detection and cycle detection.
  - `importSet.importPublic`: recursively marks reachable public imports.
- **Dependencies**:
  - Internal protobuf runtime: `filedesc`, `errors`, `strs`, `editionssupport`.
  - Registry/reflection: `protoreflect`, `protoregistry`.
  - Descriptor messages: `descriptorpb`.
- **Integration role**: Core constructor used when ingesting descriptor protos (e.g., plugin/runtime reflection paths); wires this file to `desc_init.go`, `desc_resolve.go`, `desc_validate.go`, and `editions.go`.
- **Risks**:
  - Strict import/index checks can fail on malformed descriptor sets.
  - `AllowUnresolvable` can hide schema issues behind placeholders.
  - Edition gating can reject future editions except testdata prefix exception.
- **Study notes**:
  - Understand the explicit 3-step construction model.
  - Track how public imports and option imports are separated for symbol visibility.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/reflect/protodesc/desc_init.go`
- **Purpose**: Step 1 initializer: allocate descriptor structs and copy declaration-local metadata before cross-reference resolution.
- **Important symbols/config**:
  - `descsByName`: local symbol table keyed by full name.
  - `init*Declarations` for enums/messages/extensions/services/methods/fields/oneofs.
  - `makeBase`: validates nested name, computes full name, enforces uniqueness, sets `ParentFile/Parent/Index`.
  - `canBePacked`: helper for repeated scalar packability.
  - `mergeEditionFeatures` usage per node to inherit/override feature flags.
- **Dependencies**:
  - `filedesc` concrete descriptor structs (`L0/L1/L2` layers).
  - `proto.Clone` for option message isolation.
  - `strs.Builder` for efficient full-name assembly.
- **Integration role**: Produces stable in-memory descriptor topology used by resolver/validator; intentionally leaves type/default/extendee/method I/O resolution for step 2.
- **Risks**:
  - Name collisions fail fast.
  - Incorrect assumptions about enum value namespace (sibling rule) can break compatibility.
  - Edition feature merging influences field semantics (required/group/packed behavior).
- **Study notes**:
  - Focus on what is intentionally *not* set here (`type_name`, defaults, oneof index links, extendee, RPC types).

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/reflect/protodesc/desc_resolve.go`
- **Purpose**: Step 2 resolver: bind symbolic references to actual descriptors and decode field/extension defaults.
- **Important symbols/config**:
  - `resolver{local, remote, imports, allowUnresolvable}` gates remote lookup to imported files only.
  - `resolveMessageDependencies`, `resolveExtensionDependencies`, `resolveServiceDependencies`.
  - `findDescriptor` scope walk algorithm (current scope → parent scopes → global), with import enforcement.
  - `findTarget` handles enum/message/group/unknown-kind cases.
  - `partialName` (`.full` vs relative) and `unknownPrefix "*."` for unresolved relative placeholders.
  - `unmarshalDefault` via `defval.Unmarshal`, with placeholder enum default fallback in permissive mode.
- **Dependencies**:
  - `protoregistry` (`NotFound` semantics), `defval`, `filedesc` placeholders.
- **Integration role**: Connects declaration skeleton from init phase to imported/local symbols so validation can run against concrete relationships.
- **Risks**:
  - Import visibility enforcement can surprise callers when symbol exists but file not imported.
  - `allowUnresolvable` may produce invalid full names (intentional marker) that downstream code must tolerate.
  - Default parsing is strict for implicit presence/composite/repeated constraints.
- **Study notes**:
  - The scope-resolution order and import gate are key to understanding “found but not imported” errors.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/reflect/protodesc/desc_validate.go`
- **Purpose**: Step 3 semantic validator for enum/message/extension correctness under proto2/proto3/edition rules.
- **Important symbols/config**:
  - `validateEnumDeclarations`: reserved checks, alias policy, open-enum constraints, number requirements.
  - `validateMessageDeclarations`: field uniqueness/ranges/oneof/proto3 optional/synthetic oneof ordering/packability/group/map checks.
  - `validateExtensionDeclarations`: number/cardinality/json_name/oneof/extendee range/message-set/proto3 extension restrictions.
  - Helpers: `isOptionalMessage`, `isPackable`, `checkValidGroup`, `checkValidMap`.
- **Dependencies**:
  - `protowire` reserved number boundaries.
  - internal flags (`flags.ProtoLegacy`) and generated IDs (`genid`) for map field invariants.
- **Integration role**: Final safeguard before descriptor becomes usable; enforces protoc-compatible behavior and legacy edge constraints.
- **Risks**:
  - Tight compatibility checks may reject descriptors accepted by older/nonstandard tooling.
  - MessageSet legacy handling depends on runtime flag.
  - Map/group checks rely on exact structural conventions; malformed generated descriptors fail hard.
- **Study notes**:
  - Review proto3-specific bans (required fields, most extensions, closed enum usage with implicit presence).

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/reflect/protodesc/editions.go`
- **Purpose**: Edition feature default loading/caching and parent-child feature merge logic.
- **Important symbols/config**:
  - Global `defaults` loaded from embedded `editiondefaults.Defaults` at `init()`.
  - `defaultsCache` keyed by `filedesc.Edition` with mutex.
  - `fromEditionProto` / `toEditionProto` conversions.
  - `getFeatureSetFor`: select nearest applicable default edition feature set.
  - `mergeEditionFeatures`: overlays child `FeatureSet` onto parent runtime `EditionFeatures`; includes hardened parsing of Go extension features.
  - `initFileDescFromFeatureSet`: apply defaults then explicit file features.
- **Dependencies**:
  - Embedded defaults blob, `descriptorpb.FeatureSet`, `gofeaturespb` extension descriptor access, `genid` field numbers.
- **Integration role**: Supplies edition-aware behavior flags used throughout init/validate/serialization logic.
- **Risks**:
  - Unsupported edition/default mismatch leads to process exit (`os.Exit(1)`), not recoverable error.
  - Panics on unknown parent type in `mergeEditionFeatures` and unknown edition in `toEditionProto`.
- **Study notes**:
  - Go-feature extraction avoids generated-type assumptions (works with dynamic messages, malicious inputs hardened).

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/reflect/protodesc/proto.go`
- **Purpose**: Reverse conversion from runtime reflection descriptors back to `descriptorpb.*` protos.
- **Important symbols/config**:
  - Top-level mappers: `ToFileDescriptorProto`, `ToDescriptorProto`, `ToFieldDescriptorProto`, `ToEnumDescriptorProto`, `ToServiceDescriptorProto`, etc.
  - Clones options on every node to avoid aliasing.
  - Handles imports/public deps, source locations, nested declarations, reserved ranges/names, visibility.
  - Editions-specific normalization in `ToFieldDescriptorProto`:
    - Group encoded as message in proto representation.
    - Required label normalized to optional for editions compatibility.
  - Default value encoding via `defval.Marshal` with fallback for unresolved enum defaults.
  - `fullNameOf` strips `"*."` unknown-prefix placeholders when re-emitting unresolved relative names.
- **Dependencies**:
  - `protoreflect` traversal APIs, `descriptorpb` output types, `defval`, `strs`.
- **Integration role**: Serialization/export half of `protodesc`; enables round-tripping and descriptor emission for tools/plugins.
- **Risks**:
  - Panics if default marshalling fails for non-enum fallback paths.
  - Placeholder-name rewriting can lose explicit unresolved-origin detail (by design for output compatibility).
  - Depends on optional runtime interfaces (`Edition()`, `OptionImports()`, `Visibility()`) for extra fidelity.
- **Study notes**:
  - Compare with `desc.go` to understand what round-trips exactly vs what is normalized for compatibility.

