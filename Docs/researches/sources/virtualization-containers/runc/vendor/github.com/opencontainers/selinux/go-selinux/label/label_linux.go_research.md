# Research: sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go

Source group: `group-037126-1b7647be7109`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/go-selinux/label/label.go`

- **Purpose**
  - Provides generic label formatting helpers used to construct SELinux mount option strings.
  - Contains a lightweight `Init()` that triggers SELinux enabled-state probing (`selinux.GetEnabled()`), likely for one-time library initialization side effects.

- **Important symbols / configuration**
  - `Init()`: calls `selinux.GetEnabled()` and discards result.
  - `FormatMountLabel(src, mountLabel)`: convenience wrapper using context type `"context"`.
  - `FormatMountLabelByType(src, mountLabel, contextType)`: appends `contextType="mountLabel"` to existing mount options.
  - Uses `%q` quoting, so produced mount option values are Go-quoted (escaped and wrapped).

- **Dependencies**
  - `fmt` for formatting.
  - `github.com/opencontainers/selinux/go-selinux` for SELinux enabled check.

- **Integration role**
  - Sits at the boundary between container runtime option assembly and kernel mount option parsing.
  - Shared utility likely called before performing mounts for container rootfs/volumes.

- **Risks / edge cases**
  - Behavior is string-based; invalid or unexpected `src` option strings are not validated here.
  - Quoting strategy must match downstream mount-option parsing expectations.
  - Empty `mountLabel` is a no-op; caller must ensure this is intended.

- **Study notes**
  - Compare `"context"` vs `"fscontext"` behavior in SELinux mount semantics; this file delegates policy choice to caller (`contextType`).
  - Track call sites to see which mount contexts are used for which storage paths.

---

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/go-selinux/label/label_linux.go`

- **Purpose**
  - Linux-specific SELinux label lifecycle helpers for container process labels, mount labels, relabeling, and label-option validation.

- **Important symbols / configuration**
  - `validOptions`: accepted keys for label opts: `disable`, `type`, `filetype`, `user`, `role`, `level`.
  - `ErrIncompatibleLabel`: error when both `z` and `Z` are present.
  - `InitLabels(options []string) (plabel, mlabel, err)`:
    - Early no-op if SELinux disabled.
    - Starts from `selinux.ContainerLabels()`.
    - Supports `disable` special option (returns privileged mount label via `selinux.PrivContainerMountLabel()` and empty process label).
    - Parses `k:v` options; `filetype` maps to mount-context `type`.
    - Propagates `level`/`user` changes to mount context.
    - Handles MCS reservation when process label changes level (`ReserveLabelV2`, ignoring `ErrMCSAlreadyExists`).
    - Cleans up reserved mount label on error via deferred `ReleaseLabel`.
  - `SetFileLabel`, `SetFileCreateLabel`, `Relabel`:
    - Guarded by SELinux enabled checks.
    - `Relabel(shared=true)` rewrites level to `s0` before recursive `Chcon`.
  - `Validate`, `RelabelNeeded`, `IsShared`:
    - Simple string containment checks for Docker-style `z`/`Z` relabel markers.

- **Dependencies**
  - `errors`, `fmt`, `strings`.
  - `github.com/opencontainers/selinux/go-selinux` for context parsing, reservation/release, relabel/chcon, and kernel label operations.

- **Integration role**
  - Central adapter translating runtime security options into concrete SELinux contexts.
  - Coordinates label uniqueness (MCS) and filesystem relabeling behavior expected by container engines.

- **Risks / edge cases**
  - `Validate`/`RelabelNeeded`/`IsShared` use substring matching; any string containing `z`/`Z` triggers behavior, not token-aware parsing.
  - `disable` path changes security posture significantly (unconfined process label behavior); misuse weakens isolation.
  - User-supplied `level` is reserved but not uniqueness-validated (documented), so operator errors can cause cross-container label collisions.
  - Recursive relabel (`Chcon(..., true)`) can be expensive and sensitive to path scope mistakes.

- **Study notes**
  - Review `selinux.ContainerLabels()`, `ReserveLabelV2`, `PrivContainerMountLabel()` implementations to understand allocation guarantees and cleanup semantics.
  - Check runtime call sites for exact option formats (`k:v` expectations) and where `disable` is allowed.

---

### FILE: `sources/virtualization-containers/runc/vendor/github.com/opencontainers/selinux/go-selinux/label/label_stub.go`

- **Purpose**
  - Non-Linux build stub (`//go:build !linux`) providing no-op implementations so callers compile cross-platform without SELinux support.

- **Important symbols / configuration**
  - Stubbed functions return neutral values:
    - `InitLabels` => empty labels, `nil` error.
    - `SetFileLabel`, `SetFileCreateLabel`, `Relabel`, `Validate` => `nil`.
    - `RelabelNeeded`, `IsShared` => `false`.
    - `DisableSecOpt` => `nil`.

- **Dependencies**
  - None beyond package declaration; intentionally avoids Linux/SELinux imports.

- **Integration role**
  - Preserves API surface across platforms while disabling SELinux behavior outside Linux.
  - Lets higher-level container code call label helpers unconditionally.

- **Risks / edge cases**
  - Silent no-op semantics can hide security expectation mismatches in cross-platform tests.
  - Code paths relying on relabel side effects will not be exercised on non-Linux environments.

- **Study notes**
  - For portability reviews, verify callers tolerate empty labels and false relabel flags.
  - Ensure platform-specific tests include real Linux SELinux coverage, since stubs mask operational behavior.

