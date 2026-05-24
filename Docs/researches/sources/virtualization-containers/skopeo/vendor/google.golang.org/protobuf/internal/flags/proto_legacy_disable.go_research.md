# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go

Source group: `group-037761-2bf818450855`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/flags/flags.go`

- **Purpose**: Defines internal protobuf runtime feature flags that are controlled indirectly by build tags, exposing stable names (`ProtoLegacy`, `LazyUnmarshalExtensions`) to the rest of the module.
- **Important symbols/configuration**:
  - `const ProtoLegacy = protoLegacy`: public package-level constant bound to a per-build constant defined in companion files.
  - `const LazyUnmarshalExtensions = ProtoLegacy`: ties lazy extension unmarshaling behavior to the legacy-compatibility mode.
- **Dependencies**: Depends on same-package constant `protoLegacy` (resolved at compile time via build-tag-selected file). No external imports.
- **Integration role**: Central switch point for internal protobuf behavior gating; other internal packages can branch on these constants without handling build tags directly.
- **Risks**:
  - Enabling `protolegacy` can reintroduce legacy/obscure behavior with weaker forward guarantees (explicitly outside compatibility promise).
  - `LazyUnmarshalExtensions` being hard-coupled to `ProtoLegacy` means the behaviors cannot be toggled independently.
- **Study notes**:
  - This is compile-time feature selection, not runtime config.
  - Look for `if flags.ProtoLegacy` / `if flags.LazyUnmarshalExtensions` call sites to map behavior impact.

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_disable.go`

- **Purpose**: Default build variant that disables legacy protobuf behavior.
- **Important symbols/configuration**:
  - Build constraints: `//go:build !protolegacy` and legacy `+build` form.
  - `const protoLegacy = false`.
- **Dependencies**: Same package only; selected by Go build system when `protolegacy` tag is absent.
- **Integration role**: Provides the default value consumed by `flags.go`, making `ProtoLegacy` and `LazyUnmarshalExtensions` false in normal builds.
- **Risks**:
  - If downstream code assumes legacy paths exist, behavior mismatches can appear when tag is not set.
- **Study notes**:
  - Confirms “secure/default-modern” baseline is no legacy mode.
  - Presence of both build-tag syntaxes improves compatibility with older/newer Go tooling.

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/flags/proto_legacy_enable.go`

- **Purpose**: Alternate build variant that enables legacy protobuf behavior.
- **Important symbols/configuration**:
  - Build constraints: `//go:build protolegacy` and legacy `+build` form.
  - `const protoLegacy = true`.
- **Dependencies**: Same package only; selected when build is invoked with `-tags=protolegacy`.
- **Integration role**: Activates legacy-gated branches across protobuf internals through `flags.ProtoLegacy` (and transitively `LazyUnmarshalExtensions`).
- **Risks**:
  - Expands compatibility surface to deprecated/obscure semantics that may change or be removed without guarantee.
  - Potential test drift if CI does not exercise both tag modes.
- **Study notes**:
  - This file and `proto_legacy_disable.go` are mutually exclusive compile units.
  - Useful for bisecting behavior regressions between modern and legacy protobuf handling.

