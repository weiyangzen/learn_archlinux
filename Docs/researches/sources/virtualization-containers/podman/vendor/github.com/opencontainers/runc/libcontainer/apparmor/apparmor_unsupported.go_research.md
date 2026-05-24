# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/libcontainer/apparmor/apparmor_unsupported.go

Source group: `group-035425-c8bd418944f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/libcontainer/apparmor/apparmor.go`

- **Purpose**
  - Public, platform-agnostic API surface for AppArmor support in `libcontainer`.
  - Exposes wrappers (`IsEnabled`, `ApplyProfile`) and a shared sentinel error (`ErrApparmorNotEnabled`).

- **Important symbols / configuration**
  - `IsEnabled() bool`: delegates to platform-specific `isEnabled()`.
  - `ApplyProfile(name string) error`: delegates to platform-specific `applyProfile(name)`.
  - `ErrApparmorNotEnabled`: returned when a non-empty profile is requested on unsupported/non-enabled platforms.

- **Dependencies**
  - Only stdlib `errors`; no direct OS logic here.

- **Integration role**
  - Stable call site for higher-level runtime code; build-tagged files provide actual behavior.
  - Keeps caller logic simple by avoiding per-platform branching at call sites.

- **Risks**
  - Error semantics depend entirely on platform implementations; callers must not assume Linux behavior everywhere.

- **Study notes**
  - This file is an API shim; real behavior and security effects are in `apparmor_linux.go` / `apparmor_unsupported.go`.


### FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/libcontainer/apparmor/apparmor_linux.go`

- **Purpose**
  - Linux implementation for detecting AppArmor enablement and staging an AppArmor profile transition on next `exec`.

- **Important symbols / configuration**
  - `appArmorEnabled` + `checkAppArmor sync.Once`: one-time cached probe.
  - `isEnabled()` checks:
    - existence of `/sys/kernel/security/apparmor`
    - `/sys/module/apparmor/parameters/enabled` starts with `'Y'`.
  - `setProcAttr(attr, value)`:
    - sanitizes `attr` via `pathrs.LexicallyCleanPath`.
    - prefers `/proc/self/attr/apparmor/<attr>`, falls back to legacy `/proc/self/attr/<attr>`.
    - writes through `/proc/thread-self/...` opened via `pathrs.ProcThreadSelfOpen(..., O_WRONLY|O_CLOEXEC)`.
  - `changeOnExec(name)` writes `exec <name>` to `attr/exec`.
  - `applyProfile(name)` is no-op for empty profile, otherwise calls `changeOnExec`.

- **Dependencies**
  - Stdlib: `errors`, `fmt`, `os`, `sync`.
  - Syscall constants: `golang.org/x/sys/unix`.
  - Internal hardened path/proc helpers: `github.com/opencontainers/runc/internal/pathrs`.

- **Integration role**
  - Implements the runtime hook used before container process `exec` to apply security profile confinement.
  - Reimplements `aa_change_onexec` behavior in pure Go.

- **Risks**
  - `isEnabled` result is cached for process lifetime; runtime changes in host AppArmor state are not re-read.
  - `applyProfile` does not itself gate on `isEnabled`; failures surface from proc-attr write path.
  - Kernel/procfs path differences handled by fallback, but nonstandard environments may still fail.
  - Errors are wrapped only at `changeOnExec`; low-level failures depend on procfs/syscall behavior.

- **Study notes**
  - Key security-relevant path is `setProcAttr("exec", "exec "+name)`.
  - `pathrs` usage is important: mitigates path traversal/unsafe proc path handling.


### FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/libcontainer/apparmor/apparmor_unsupported.go`

- **Purpose**
  - Non-Linux fallback implementation selected by `//go:build !linux`.

- **Important symbols / configuration**
  - `isEnabled()` always `false`.
  - `applyProfile(name)`:
    - returns `ErrApparmorNotEnabled` if `name != ""`.
    - returns `nil` for empty profile (no-op).

- **Dependencies**
  - No imports; relies on shared error symbol from `apparmor.go`.

- **Integration role**
  - Preserves API compatibility across platforms while making unsupported behavior explicit.
  - Allows callers to pass empty profile safely on non-Linux targets.

- **Risks**
  - Silent success for empty profile may hide expectation mismatches if callers assume enforcement occurred.
  - Any non-empty profile request fails uniformly; no platform-specific nuance.

- **Study notes**
  - Behavior is intentionally minimal and deterministic; useful for cross-platform builds/tests.

