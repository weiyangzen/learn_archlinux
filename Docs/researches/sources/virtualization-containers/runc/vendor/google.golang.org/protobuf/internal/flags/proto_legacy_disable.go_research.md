# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go

Source group: `group-037185-59c04b1617c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/flags/flags.go`

- **Purpose**: Defines exported internal feature flags for protobuf runtime behavior, with values resolved via build-tag-selected constants.
- **Important symbols/configuration**:
  - `ProtoLegacy`: master compatibility toggle for legacy proto behaviors (MessageSets, older proto1/proto2/proto3 edge semantics).
  - `LazyUnmarshalExtensions`: currently hard-linked to `ProtoLegacy`; enabling legacy mode also enables lazy extension unmarshaling.
  - Both rely on unexported `protoLegacy` set in companion files.
- **Dependencies**: No imports; compile-time dependency on sibling files that define `protoLegacy` under mutually exclusive build tags.
- **Integration role**: Central read point for other protobuf internal packages to branch logic without directly handling build tags.
- **Risks**:
  - Legacy mode broadens behavior surface and may re-enable obscure/less-tested compatibility paths.
  - `LazyUnmarshalExtensions = ProtoLegacy` couples two behaviors; cannot independently tune extension laziness.
  - Comment explicitly warns compatibility promises do not apply, so behavior may change abruptly across versions.
- **Study notes**:
  - Track all call sites of `flags.ProtoLegacy` and `flags.LazyUnmarshalExtensions` to map legacy-only execution paths.
  - Verify whether vendor consumers in `runc` ever build with `-tags protolegacy`; default is off.

### `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go`

- **Purpose**: Default build-tag branch that disables legacy protobuf behavior.
- **Important symbols/configuration**:
  - Build constraint: `//go:build !protolegacy`
  - `const protoLegacy = false`
- **Dependencies**: Paired with `proto_legacy_enable.go`; Go build system selects exactly one branch.
- **Integration role**: Supplies safe/default constant so `flags.go` exports legacy flags as `false` unless explicitly overridden.
- **Risks**:
  - If users expect old wire/runtime quirks, default disable can cause behavior mismatches during migration.
- **Study notes**:
  - Confirm downstream build pipelines do not accidentally inject `protolegacy` tag in production.

### `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_enable.go`

- **Purpose**: Alternate build-tag branch that enables legacy protobuf behavior.
- **Important symbols/configuration**:
  - Build constraint: `//go:build protolegacy`
  - `const protoLegacy = true`
- **Dependencies**: Mutually exclusive counterpart to disable file; selected only when `protolegacy` tag is passed.
- **Integration role**: Activates legacy and lazy-extension behaviors transitively through exported flags in `flags.go`.
- **Risks**:
  - Enables code paths with weaker forward-compatibility guarantees and potentially higher maintenance/security exposure.
  - Build reproducibility risk if tag usage differs across environments.
- **Study notes**:
  - Treat `protolegacy` as an explicit migration/compatibility switch; document when and why it is required.
  - For debugging odd protobuf behavior, first check effective build tags before deeper runtime analysis.

