# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/apparmor/apparmor_linux_template.go

Source group: `group-027906-c7b02eea29e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/apparmor/apparmor.go`
- **Purpose**: Common constants/errors shared by Linux and non-Linux implementations.
- **Important symbols/config**:
  - `ProfilePrefix = "containers-default-"`: version-agnostic prefix for matching “default” profiles.
  - `Profile = ProfilePrefix + version.Version`: concrete default profile name tied to Podman common lib version.
  - `ErrApparmorUnsupported`, `ErrApparmorRootless`: canonical error values for capability gating.
- **Dependencies**:
  - `go.podman.io/common/version` for version-coupled profile naming.
- **Integration role**:
  - Provides stable API contract and naming convention used by profile loading logic.
- **Risks**:
  - Version-coupled profile names can accumulate many loaded profiles over upgrades if cleanup is external.
- **Study notes**:
  - Prefix-based behavior is important: callers may request prefix-based names and get auto-load behavior in Linux path.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/apparmor/apparmor_linux.go`
- **Purpose**: Linux + `apparmor` build-tag implementation for detecting support, generating default profile text, loading it via `apparmor_parser`, and validating requested profile usage.
- **Important symbols/config**:
  - Build tag: `//go:build linux && apparmor`.
  - `profileDirectory = "/etc/apparmor.d"` used to probe macro availability.
  - `IsEnabled()` delegates to internal verifier (`supported.NewAppArmorVerifier().IsSupported()`).
  - `InstallDefault(name)` pipes generated profile to `apparmor_parser -Kr`.
  - `IsLoaded(name)` parses `/sys/kernel/security/apparmor/profiles`.
  - `CheckProfileAndLoadDefault(name)` is core policy gate:
    - allows `"unconfined"`,
    - rejects rootless when explicit profile requested,
    - checks host AppArmor availability,
    - auto-selects `Profile` when empty,
    - auto-installs only for names with `ProfilePrefix`,
    - requires non-default custom profile to already be loaded.
  - Version handling:
    - `getAAParserVersion()` + `parseAAParserVersion()` converts semantic version to numeric `major*1e5 + minor*1e3 + patch`.
- **Dependencies**:
  - `runc/libcontainer/apparmor` for host enabled check.
  - Podman/storage helpers: `supported`, `fileutils`, `unshare`.
  - OS/process packages for command execution and sysfs reads.
  - `logrus` for operational logs.
- **Integration role**:
  - This is the enforcement point between container runtime configuration and host AppArmor state. It ensures default profile availability and prevents invalid profile usage at runtime.
- **Risks**:
  - External binary dependency (`apparmor_parser`) is hard requirement for generation/install flows.
  - Parsing of `apparmor_parser --version` assumes expected output shape; unusual formats may break feature gating.
  - `DefaultContent()` requires parser discovery even though it only returns text (can fail in environments lacking binary).
  - Rootless behavior intentionally restrictive; callers must handle empty/unsupported profile outcomes correctly.
- **Study notes**:
  - `ProfilePrefix` logic is central: default profiles are managed automatically; custom profiles are only verified.
  - Macro probing (`tunables/global`, `abstractions/base`) makes generated profile adapt to host AppArmor layout.
  - Conditional template features are version-gated by numeric thresholds (see template file).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/apparmor/apparmor_linux_template.go`
- **Purpose**: Embedded default AppArmor profile template rendered by `profileData.generateDefault`.
- **Important symbols/config**:
  - Build tag: `//go:build linux && apparmor`.
  - Template variables:
    - `.Imports`, `.InnerImports` for host-dependent include insertion.
    - `.Name` for profile identity and peer rules.
    - `.Version` gates feature blocks:
      - `ge 208096`: signal rules for unconfined/self and OCI runtime peers (`runc`, `crun`, `podman`).
      - `ge 208095`: ptrace self rule to reduce `ps` denials.
  - Security posture:
    - broad allow primitives (`network`, `capability`, `file`, `umount`),
    - explicit denies for sensitive `proc`, `sys`, mount operations.
- **Dependencies**:
  - Consumed by Go `text/template`; semantics depend on parser version values from Linux implementation.
- **Integration role**:
  - Defines baseline confinement used when default profile is auto-installed.
- **Risks**:
  - Template policy is static; host/kernel/runtime changes may require updates to avoid breakage or over-permissiveness.
  - Version threshold logic correctness depends on parser version parsing accuracy.
- **Study notes**:
  - Worth reviewing alongside upstream Podman/AppArmor policy changes; this file is the effective runtime confinement spec.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/apparmor/apparmor_unsupported.go`
- **Purpose**: Stub implementation for non-Linux or builds without `apparmor` tag.
- **Important symbols/config**:
  - Build tag: `//go:build !linux || !apparmor`.
  - `IsEnabled()` returns `false`.
  - `InstallDefault`, `IsLoaded`, `CheckProfileAndLoadDefault` return `ErrApparmorUnsupported` for explicit profile usage.
  - `CheckProfileAndLoadDefault("")` returns `("", nil)` to permit no-profile path.
  - `DefaultContent(name)` returns `(nil, nil)`.
- **Dependencies**:
  - Only shared package-level errors/constants.
- **Integration role**:
  - Preserves API compatibility across platforms/build modes while making unsupported state explicit.
- **Risks**:
  - `DefaultContent` returning `nil, nil` can be a silent no-op hazard if callers assume non-nil content on success.
- **Study notes**:
  - Callers should treat AppArmor features as optional and guard on `IsEnabled()`/error values, especially in cross-platform code.

