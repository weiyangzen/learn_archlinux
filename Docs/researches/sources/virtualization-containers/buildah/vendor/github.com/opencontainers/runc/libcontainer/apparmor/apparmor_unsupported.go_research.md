# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/libcontainer/apparmor/apparmor_unsupported.go

Source group: `group-027795-3afaea4f1e8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/libcontainer/apparmor/apparmor.go`

- **Purpose**
  - Public AppArmor facade for `libcontainer/apparmor`: exposes `IsEnabled()` and `ApplyProfile()` while hiding platform-specific implementations behind internal functions.
- **Important symbols / configuration**
  - `IsEnabled() bool` delegates to `isEnabled()` (OS-specific file).
  - `ApplyProfile(name string) error` delegates to `applyProfile(name)`.
  - `ErrApparmorNotEnabled`: canonical error for non-supported/non-enabled cases.
- **Dependencies**
  - Only stdlib `errors`; dependency surface intentionally minimal.
- **Integration role**
  - Stable cross-platform API used by higher container runtime code without build-tag branching at call sites.
- **Risks**
  - Behavior correctness depends entirely on platform-specific files; this layer does not validate profile names or host state itself.
- **Study notes**
  - This file is the contract; semantic differences are in `*_linux.go` vs `*_unsupported.go`.

---

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/libcontainer/apparmor/apparmor_linux.go`

- **Purpose**
  - Linux implementation for AppArmor detection and profile application-on-next-exec, reimplementing key libapparmor behavior in Go.
- **Important symbols / configuration**
  - `appArmorEnabled` + `checkAppArmor sync.Once`: one-time cached host capability detection.
  - `isEnabled()` checks:
    - existence of `/sys/kernel/security/apparmor`
    - `/sys/module/apparmor/parameters/enabled` starts with `'Y'`.
  - `setProcAttr(attr, value)`:
    - normalizes `attr` via `pathrs.LexicallyCleanPath`.
    - prefers `/proc/self/attr/apparmor/<attr>`, falls back to `/proc/self/attr/<attr>`.
    - writes via `pathrs.ProcThreadSelfOpen(..., O_WRONLY|O_CLOEXEC)`.
  - `changeOnExec(name)` writes `"exec <name>"` to proc attr.
  - `applyProfile(name)` no-ops on empty name, else calls `changeOnExec`.
- **Dependencies**
  - Stdlib: `errors`, `fmt`, `os`, `sync`.
  - External: `golang.org/x/sys/unix` (open flags), `github.com/opencontainers/runc/internal/pathrs` (path hardening + proc thread-self open).
- **Integration role**
  - Enforces profile transition at next `exec` for current thread/process context, fitting runtime setup flow before container init exec.
- **Risks**
  - `isEnabled()` caches first result permanently; runtime AppArmor state changes won’t be observed.
  - `applyProfile` does not call `isEnabled()`; failures surface only when writing proc attrs.
  - Kernel/interface variance handled by fallback path, but still sensitive to procfs/AppArmor ABI differences and permissions.
  - Empty profile silently no-ops, which can mask caller misconfiguration.
- **Study notes**
  - `pathrs` usage suggests deliberate defense against path traversal/symlink surprises in proc path handling.
  - Error wrapping in `changeOnExec` preserves root cause context for caller diagnostics.

---

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/libcontainer/apparmor/apparmor_unsupported.go`

- **Purpose**
  - Non-Linux stub implementation selected by build tag `!linux`.
- **Important symbols / configuration**
  - `isEnabled() -> false`.
  - `applyProfile(name)`:
    - returns `ErrApparmorNotEnabled` if non-empty profile requested.
    - returns `nil` for empty profile.
- **Dependencies**
  - No imports; relies on shared error symbol from base file.
- **Integration role**
  - Preserves API compatibility across platforms while making unsupported behavior explicit only when caller actively requests a profile.
- **Risks**
  - Silent success on empty profile may hide platform mismatch if callers expect strict enforcement.
- **Study notes**
  - Build-tag split keeps callers portable; enforcement semantics differ by whether profile string is set.

