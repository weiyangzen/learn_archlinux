# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go

Source group: `group-029280-870e94a0f46c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/internal/flags/flags.go`

**Purpose**
- Defines exported, package-level feature flags for protobuf internal behavior, with values supplied by build-tag-selected constants.

**Important symbols / configuration**
- `const ProtoLegacy = protoLegacy`
  - Public internal switch for legacy protobuf compatibility behaviors (MessageSets, proto1/pre-release proto2/proto3 quirks).
  - Explicitly documented as outside compatibility guarantees.
- `const LazyUnmarshalExtensions = ProtoLegacy`
  - Lazy extension unmarshaling is not independently configurable here; it is hard-coupled to legacy mode.

**Dependencies**
- Depends on unexported `protoLegacy` constant provided by sibling files selected via Go build tags.
- No runtime dependencies; compile-time constant wiring only.

**Integration role**
- Acts as a central compile-time policy surface used by other protobuf internal packages to branch behavior.
- In vendored `containerd`, this affects protobuf parsing/compat semantics globally for that build.

**Risks**
- `LazyUnmarshalExtensions` being aliased to `ProtoLegacy` means enabling legacy mode may unintentionally enable deferred extension materialization paths.
- Legacy mode is unstable by contract (“may suddenly be removed or changed”), so builds relying on it carry upgrade risk.

**Study notes**
- Trace call sites of `flags.ProtoLegacy` and `flags.LazyUnmarshalExtensions` in protobuf internals to see concrete behavior toggles.
- Verify whether containerd build pipelines ever pass `-tags=protolegacy`; default path is legacy-disabled.

---

### FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go`

**Purpose**
- Provides default value of `protoLegacy` when `protolegacy` build tag is **not** set.

**Important symbols / configuration**
- Build constraints:
  - `//go:build !protolegacy`
  - `// +build !protolegacy`
- `const protoLegacy = false`

**Dependencies**
- No imports; selected purely by Go build tag resolution.

**Integration role**
- Default build posture for protobuf internals in most environments: legacy compatibility features off.

**Risks**
- If teams assume legacy compatibility is present, behavior differences can surface only at runtime tests/integration.
- Dual build-tag comments maintain backward compatibility with older Go versions; removing one can reduce portability.

**Study notes**
- Confirms secure/default-minimal behavior unless explicitly opted in.
- Check CI matrices for accidental divergence between tagged and untagged builds.

---

### FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_enable.go`

**Purpose**
- Provides opt-in value of `protoLegacy` when `protolegacy` build tag is set.

**Important symbols / configuration**
- Build constraints:
  - `//go:build protolegacy`
  - `// +build protolegacy`
- `const protoLegacy = true`

**Dependencies**
- No imports; activated solely by compile-time tag selection.

**Integration role**
- Enables legacy protobuf behavior set across internals via `flags.ProtoLegacy` (and thus `LazyUnmarshalExtensions`).

**Risks**
- Non-default behavior can mask modern incompatibilities and create environment-specific parsing/serialization outcomes.
- Because this mode is outside compatibility guarantees, protobuf library upgrades may break tagged builds unexpectedly.

**Study notes**
- Treat `protolegacy` as a migration/compat bridge, not a stable long-term baseline.
- For reproducibility, document tag usage explicitly in build scripts and release metadata.

