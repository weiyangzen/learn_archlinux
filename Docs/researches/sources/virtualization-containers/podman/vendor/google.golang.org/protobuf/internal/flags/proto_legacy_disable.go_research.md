# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go

Source group: `group-036010-368aaf411a19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/flags/flags.go`

**Purpose**
- Defines exported, package-level feature flags for protobuf runtime behavior, driven indirectly by build tags.
- Centralizes opt-in compatibility behavior (`ProtoLegacy`) and ties related behavior (`LazyUnmarshalExtensions`) to that same switch.

**Important symbols / configuration**
- `const ProtoLegacy = protoLegacy`
  - Public-facing flag indicating whether legacy protobuf compatibility paths are enabled.
  - Backed by unexported `protoLegacy`, resolved at compile time from tag-specific files.
- `const LazyUnmarshalExtensions = ProtoLegacy`
  - Enables lazy extension unmarshaling only when legacy mode is on.
  - Hard-linked to legacy mode (not independently configurable here).

**Dependencies**
- Depends on same-package constant `protoLegacy` defined in:
  - `proto_legacy_disable.go`
  - `proto_legacy_enable.go`
- No runtime imports; compile-time wiring only.

**Integration role**
- Acts as the stable access point for internal protobuf code to branch behavior based on legacy support.
- Supports deterministic builds: behavior is fixed at build time by tags, not environment/runtime flags.

**Risks**
- Legacy behavior is explicitly outside compatibility guarantees (per comments), so upgrades may break legacy-dependent paths.
- `LazyUnmarshalExtensions` being coupled to `ProtoLegacy` may surprise maintainers expecting independent tuning.

**Study notes**
- Treat `ProtoLegacy` as a build-profile switch, not a runtime option.
- When diagnosing protobuf behavior differences, first verify whether binary was built with `-tags protolegacy`.

---

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go`

**Purpose**
- Provides default (non-legacy) definition of `protoLegacy` when `protolegacy` build tag is absent.

**Important symbols / configuration**
- Build constraints:
  - `//go:build !protolegacy`
  - `// +build !protolegacy`
- `const protoLegacy = false`

**Dependencies**
- No imports; participates in compile-time constant selection with companion enable file.

**Integration role**
- Supplies the default branch for most builds, ensuring legacy features are off unless explicitly requested.

**Risks**
- If build tooling unintentionally omits required legacy tag, legacy-dependent code paths silently stay disabled.

**Study notes**
- Dual build-tag syntax supports both modern and older Go toolchains.
- Confirms secure/default posture: backward-compat extensions are opt-in, not opt-out.

---

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_enable.go`

**Purpose**
- Provides legacy-enabled definition of `protoLegacy` when `protolegacy` build tag is present.

**Important symbols / configuration**
- Build constraints:
  - `//go:build protolegacy`
  - `// +build protolegacy`
- `const protoLegacy = true`

**Dependencies**
- No imports; mutually exclusive compile-time counterpart to disable file.

**Integration role**
- Activates protobuf internal legacy compatibility branches (via `ProtoLegacy`) for specialized backward-compat builds.

**Risks**
- Enabling this tag may reintroduce old/obscure behaviors with weaker forward guarantees.
- Divergent behavior between tagged and untagged builds can complicate reproducibility/testing if tag usage is inconsistent.

**Study notes**
- Build-tag toggling is binary-wide; all protobuf internal callers see the same constant value.
- For incident/debug workflows, capture build tags in artifact metadata to explain parsing/runtime differences.

