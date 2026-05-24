# Research: sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go

Source group: `group-037378-aedf8cdabbaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/go-selinux/label/label.go`

- **Purpose**: Cross-platform helper for SELinux mount-label formatting plus lightweight initialization hook.
- **Important symbols/config**
  - `Init()`: calls `selinux.GetEnabled()` for side-effect initialization.
  - `FormatMountLabel(src, mountLabel)`: convenience wrapper using `context` mount option.
  - `FormatMountLabelByType(src, mountLabel, contextType)`: appends `contextType="label"` to mount options if label is non-empty.
- **Dependencies**: `fmt`, `github.com/opencontainers/selinux/go-selinux`.
- **Integration role**: Produces mount option strings consumed by container/runtime mount operations; keeps label-injection logic centralized.
- **Risks / edge cases**
  - No validation of `contextType`; caller controls option key.
  - Empty `mountLabel` is a no-op (returns `src` unchanged), which can silently skip labeling.
  - Relies on quoting via `%q`; downstream mount option parsing must accept that form.
- **Study notes**
  - `context` vs `fscontext` behavior is intentionally delegated to caller via `FormatMountLabelByType`.
  - This file is platform-agnostic and paired with Linux/stub implementations for actual label operations.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go`

- **Purpose**: Linux SELinux label lifecycle logic for container process/mount labels and relabel operations.
- **Important symbols/config**
  - `validOptions`: accepted `InitLabels` options (`disable`, `type`, `filetype`, `user`, `role`, `level`).
  - `ErrIncompatibleLabel`: returned when both `z` and `Z` appear.
  - `InitLabels(options)`: derives default labels (`selinux.ContainerLabels()`), applies overrides, handles `disable`, reserves custom MCS labels, and returns `(processLabel, mountLabel)`.
  - `SetFileLabel`, `SetFileCreateLabel`: wrappers over SELinux kernel label APIs.
  - `Relabel(path, fileLabel, shared)`: recursive relabel (`Chcon(..., true)`), forcing level `s0` when `shared`.
  - `Validate`, `RelabelNeeded`, `IsShared`: parse docker-style `z`/`Z` relabel intent flags.
- **Dependencies**: `errors`, `fmt`, `strings`, `github.com/opencontainers/selinux/go-selinux`.
- **Integration role**: Core bridge between runtime security options and kernel SELinux labeling behavior on Linux.
- **Risks / edge cases**
  - Option parsing is strict (`key:value`); malformed options hard-fail.
  - `disable` returns empty process label plus privileged mount label; security implications depend on caller usage.
  - `Validate`/`RelabelNeeded`/`IsShared` use substring checks, so any string containing `z`/`Z` triggers behavior.
  - Label reservation path ignores `ErrMCSAlreadyExists` intentionally; correctness depends on higher-level coordination (e.g., pod-shared labels).
- **Study notes**
  - Deferred cleanup releases `mountLabel` only on error, preventing leaked reservations.
  - `filetype` maps to mount context `type`, while `level` and `user` propagate to both process and mount contexts.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/selinux/go-selinux/label/label_stub.go`

- **Purpose**: Non-Linux fallback (`//go:build !linux`) that no-ops SELinux labeling APIs.
- **Important symbols/config**
  - Stubbed versions of `InitLabels`, `SetFileLabel`, `SetFileCreateLabel`, `Relabel`, `DisableSecOpt`, `Validate`, `RelabelNeeded`, `IsShared`.
  - Returns zero-values (`nil`, `false`, empty labels) and no errors.
- **Dependencies**: none beyond package scope.
- **Integration role**: Preserves API compatibility across platforms while disabling SELinux behavior where unsupported.
- **Risks / edge cases**
  - Silent no-op behavior can mask expectation mismatches in cross-platform tests.
  - Security-option paths relying on `Validate` become permissive on non-Linux.
- **Study notes**
  - Build tags cleanly separate platform behavior; callers should not assume SELinux effects outside Linux.
  - Presence of `DisableSecOpt` here implies corresponding Linux implementation exists elsewhere in the package set.

