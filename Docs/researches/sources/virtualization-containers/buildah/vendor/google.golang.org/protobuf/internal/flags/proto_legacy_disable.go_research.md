# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go

Source group: `group-028232-104a6a016fb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/flags/flags.go`

- **Purpose**: Exposes protobuf-internal feature flags as package-level constants, with values resolved via build-tag-selected files.
- **Important symbols/configuration**:
  - `ProtoLegacy`: public constant controlling legacy protobuf compatibility behavior.
  - `LazyUnmarshalExtensions`: currently hard-wired to `ProtoLegacy` (enabled only when legacy mode is enabled).
  - `protoLegacy`: backing constant defined in sibling files via build constraints.
- **Dependencies**: No imports; depends on compile-time symbol `protoLegacy` being provided by exactly one of the build-tag files.
- **Integration role**: Central read point for other protobuf internal packages to branch behavior at compile/runtime without runtime config plumbing.
- **Risks**:
  - Build-tag mismatch can silently change protobuf behavior across builds.
  - `LazyUnmarshalExtensions` tied to `ProtoLegacy` couples two behaviors; cannot toggle independently.
  - Comments explicitly disclaim compatibility guarantees for legacy mode, so vendored consumers may face upgrade surprises.
- **Study notes**:
  - This package is policy wiring, not behavior implementation.
  - To understand concrete effects, trace all call sites reading `flags.ProtoLegacy` / `flags.LazyUnmarshalExtensions`.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go`

- **Purpose**: Defines default (non-legacy) flag state when `protolegacy` build tag is absent.
- **Important symbols/configuration**:
  - Build constraints: `//go:build !protolegacy` and legacy `+build` form.
  - `const protoLegacy = false`.
- **Dependencies**: No imports; selected by Go build system based on tags.
- **Integration role**: Provides baseline modern protobuf behavior for normal builds.
- **Risks**:
  - If consumers expect legacy compatibility but forget tag configuration, behavior changes without code changes.
- **Study notes**:
  - This is one half of a compile-time toggle pair; mutual exclusivity with `proto_legacy_enable.go` is essential.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_enable.go`

- **Purpose**: Enables legacy protobuf mode when `protolegacy` build tag is explicitly set.
- **Important symbols/configuration**:
  - Build constraints: `//go:build protolegacy` and legacy `+build` form.
  - `const protoLegacy = true`.
- **Dependencies**: No imports; activated purely by build tags.
- **Integration role**: Switches internal protobuf code paths to backward-compat behavior via `flags.ProtoLegacy`.
- **Risks**:
  - Legacy mode may include deprecated/obscure semantics and is not covered by compatibility guarantees (per `flags.go` warning).
  - Divergent behavior between environments if tag use is inconsistent in CI/release builds.
- **Study notes**:
  - Operationally, this is a compile-time feature gate; reproducibility depends on documenting and enforcing build tags.

