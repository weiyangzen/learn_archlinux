# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/apparmor/apparmor_linux_template.go

Source group: `group-035612-1d10a3a6593c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/apparmor/apparmor.go`

- **Purpose**: Defines shared AppArmor constants and sentinel errors used across platform-specific implementations.
- **Important symbols/config**:
  - `ProfilePrefix = "containers-default-"`: stable prefix for matching default profiles across Podman versions.
  - `Profile = ProfilePrefix + version.Version`: versioned default profile name.
  - `ErrApparmorUnsupported`, `ErrApparmorRootless`: canonical error values for feature gating.
- **Dependencies**: `go.podman.io/common/version` (injects runtime/library version into profile name).
- **Integration role**: Central contract file used by both Linux AppArmor-enabled code and unsupported stubs, keeping call sites consistent.
- **Risks**:
  - `Profile` naming changes whenever `version.Version` changes, which can create multiple loaded default profiles over time if old ones are not cleaned up.
- **Study notes**: This file is intentionally tiny; most behavior is in `apparmor_linux.go` and build-tagged stubs.

---

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/apparmor/apparmor_linux.go`

- **Purpose**: Full Linux+AppArmor implementation for capability detection, profile generation, profile loading, and parser version handling.
- **Important symbols/config**:
  - Build tag: `//go:build linux && apparmor`.
  - `profileDirectory = "/etc/apparmor.d"` for macro discovery.
  - `IsEnabled()` delegates to `supported.NewAppArmorVerifier().IsSupported()`.
  - `InstallDefault(name)` pipes generated profile to `apparmor_parser -Kr`.
  - `CheckProfileAndLoadDefault(name)` is the top-level orchestration:
    - bypass for `"unconfined"`,
    - rootless rejection for explicit profiles,
    - host AppArmor enabled check,
    - ensure non-default custom profile is already loaded,
    - lazily install default profile if missing.
  - Version gating via numeric parser version (`major*1e5 + minor*1e3 + patch`).
- **Dependencies**:
  - Internal verifier: `go.podman.io/common/pkg/apparmor/internal/supported`.
  - Rootless detection: `go.podman.io/storage/pkg/unshare`.
  - File existence helper: `go.podman.io/storage/pkg/fileutils`.
  - External binary: `apparmor_parser`.
  - Kernel interface: `/sys/kernel/security/apparmor/profiles`.
- **Integration role**: Acts as the enforcement bridge between Podman runtime profile intent and host AppArmor kernel/parser state.
- **Risks**:
  - `parseAAParserVersion` assumes first line format; unexpected parser output could break parsing.
  - `execAAParser` error message may duplicate binary path (`c.Path` plus full `c.Args`).
  - Behavior differs by privilege/rootless mode; callers must handle empty profile return vs hard error carefully.
  - Host-path assumptions (`/etc/apparmor.d`, `/sys/.../profiles`) can fail on nonstandard environments.
- **Study notes**:
  - Good area to trace for “why profile not loaded” issues: rootless branch, host enabled check, `IsLoaded`, then `InstallDefault`.
  - Template version thresholds in the companion file depend on parsed numeric version here.

---

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/apparmor/apparmor_linux_template.go`

- **Purpose**: Defines the default AppArmor profile template rendered by `profileData.generateDefault`.
- **Important symbols/config**:
  - Build tag: `//go:build linux && apparmor`.
  - Uses `.Imports`, `.InnerImports`, `.Name`, `.Version`.
  - Security defaults include broad denies on `/proc`, `/sys`, mount operations.
  - Conditional rules:
    - `if ge .Version 208096`: signal rules for unconfined/self and OCI runtimes (`runc`, `crun`, `podman`).
    - `if ge .Version 208095`: ptrace allowance for same-profile tracing.
- **Dependencies**: Go `text/template` execution from `apparmor_linux.go`; version integer semantics must match parser logic there.
- **Integration role**: Policy source of truth for generated “containers-default-*” profiles.
- **Risks**:
  - Threshold constants (`208095`, `208096`) are opaque and tightly coupled to parser-version encoding.
  - Template policy updates directly affect confinement behavior; small rule edits can cause container runtime regressions.
- **Study notes**:
  - Cross-check with parser-version parsing when debugging missing signal/ptrace rules.
  - Macro imports are injected externally, so final output depends on host macro availability.

---

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/apparmor/apparmor_unsupported.go`

- **Purpose**: Non-Linux or AppArmor-disabled stub implementation to satisfy package API without runtime support.
- **Important symbols/config**:
  - Build tag: `//go:build !linux || !apparmor`.
  - `IsEnabled() -> false`.
  - `InstallDefault`, `IsLoaded` return `ErrApparmorUnsupported`.
  - `CheckProfileAndLoadDefault("") -> "" , nil`; non-empty name returns unsupported error.
  - `DefaultContent(name) -> nil, nil` (not an error).
- **Dependencies**: Reuses shared error vars from `apparmor.go`.
- **Integration role**: Compile-time portability layer preventing Linux-specific code from being required on unsupported targets.
- **Risks**:
  - `DefaultContent` returning `(nil, nil)` can be a silent footgun if callers assume non-nil bytes on success.
  - Inconsistent semantics across functions (some error, one silent nil) require careful caller handling.
- **Study notes**:
  - Verify callers check `IsEnabled()` and/or guard against nil profile content when cross-platform behavior matters.

