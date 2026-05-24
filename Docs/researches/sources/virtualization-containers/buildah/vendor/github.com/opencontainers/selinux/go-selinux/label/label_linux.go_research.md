# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go

Source group: `group-027805-2c7dd9c34517`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/go-selinux/label/label.go`

- **Purpose:** Platform-agnostic helpers for constructing SELinux mount option strings and triggering SELinux package initialization.
- **Key symbols:**
  - `Init()`: calls `selinux.GetEnabled()` for side-effect initialization.
  - `FormatMountLabel(src, mountLabel)`: convenience wrapper using `context`.
  - `FormatMountLabelByType(src, mountLabel, contextType)`: appends `contextType="label"` to mount options.
- **Configuration behavior:** If `mountLabel` is empty, mount options are unchanged. If `src` is empty, returns only the label option; otherwise appends with comma.
- **Dependencies:** `fmt` and `github.com/opencontainers/selinux/go-selinux`.
- **Integration role:** Used by container runtime/storage mount flows to apply SELinux labeling (`context` or `fscontext`) without duplicating option-string logic.
- **Risks / caveats:** Uses `%q` quoting, so consumers must pass the full returned string directly to mount APIs; manual post-processing could break escaping. Choice of `context` vs `fscontext` changes relabel semantics materially.
- **Study notes:** This file is intentionally small and delegates all policy/state to `go-selinux`; logic here is string composition only.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go`

- **Purpose:** Linux implementation of SELinux label lifecycle for containers: initialize process/mount labels, validate relabel opts, and apply/relabel filesystem labels.
- **Key symbols/config:**
  - `validOptions`: accepted label options (`disable`, `type`, `filetype`, `user`, `role`, `level`).
  - `ErrIncompatibleLabel`: forbids using `z` and `Z` together.
  - `InitLabels(options)`: core parser/mutator for process and mount labels.
  - `SetFileLabel`, `SetFileCreateLabel`, `Relabel`: file and create-time labeling operations.
  - `Validate`, `RelabelNeeded`, `IsShared`: security-opt parsing helpers (`z`/`Z` semantics).
- **Important behavior details:**
  - No-op when SELinux is disabled.
  - `disable` option returns privileged mount label (`PrivContainerMountLabel`) and empty process label.
  - `filetype` maps to mount context `type`; `level`/`user` propagate to mount context too.
  - On changed process MCS level, releases old label and reserves new one (`ReserveLabelV2`), tolerating `ErrMCSAlreadyExists`.
  - Shared relabel (`z`) forces level to `s0` before recursive `Chcon`.
- **Dependencies:** `errors`, `fmt`, `strings`, and deep reliance on `go-selinux` context/label APIs (`ContainerLabels`, `NewContext`, `ReleaseLabel`, `Chcon`, etc.).
- **Integration role:** Critical bridge between container CLI/engine security options and actual SELinux kernel/userland label operations.
- **Risks / caveats:**
  - Option parsing is strict (`key:value`); malformed input fails whole init.
  - `disable` produces mount label not usable by confined labels (intentional but security-relevant).
  - Label reservation uniqueness is only guaranteed for auto-generated levels; user-provided levels are accepted as-is.
  - Relabel is recursive and potentially expensive/risky on large trees.
- **Study notes:** `InitLabels` is the main control point; understand its defer/release paths and MCS reservation behavior to reason about leaks/conflicts.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/selinux/go-selinux/label/label_stub.go`

- **Purpose:** Non-Linux build stub (`//go:build !linux`) providing no-op implementations so callers compile cross-platform.
- **Key symbols:** Stubbed versions of `InitLabels`, `SetFileLabel`, `SetFileCreateLabel`, `Relabel`, `DisableSecOpt`, `Validate`, `RelabelNeeded`, `IsShared`.
- **Behavior:** Always returns empty labels / nil errors / false flags; `DisableSecOpt` returns `nil`.
- **Dependencies:** None.
- **Integration role:** Preserves API compatibility for non-Linux targets while effectively disabling SELinux behavior.
- **Risks / caveats:** Silent no-op semantics can hide assumptions in cross-platform tests; behavior diverges significantly from Linux runtime.
- **Study notes:** Useful for portability, but any SELinux correctness/security validation must run on Linux paths, not stubbed builds.

