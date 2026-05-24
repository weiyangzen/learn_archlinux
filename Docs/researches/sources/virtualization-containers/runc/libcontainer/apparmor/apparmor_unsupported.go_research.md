# Research: sources/virtualization-containers/runc/libcontainer/apparmor/apparmor_unsupported.go

Source group: `group-037032-9e11febc101e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/libcontainer/apparmor/apparmor.go`
- **Purpose**: Public, platform-agnostic facade for AppArmor support in `libcontainer`.
- **Important symbols**:
  - `IsEnabled() bool`: Delegates to platform-specific `isEnabled`.
  - `ApplyProfile(name string) error`: Delegates to platform-specific `applyProfile`; intended to affect the next `exec`.
  - `ErrApparmorNotEnabled`: Shared sentinel error for unsupported/not-enabled cases.
- **Dependencies/config**: Only stdlib `errors`; no direct kernel/proc interaction here.
- **Integration role**: Defines stable API used by higher-level container setup code without exposing Linux-specific internals.
- **Risks**:
  - Behavior depends entirely on build-selected backend; callers must interpret `ErrApparmorNotEnabled` correctly.
- **Study notes**:
  - This file is intentionally thin; actual behavior is in `apparmor_linux.go` and `apparmor_unsupported.go`.

## FILE: `sources/virtualization-containers/runc/libcontainer/apparmor/apparmor_linux.go`
- **Purpose**: Linux implementation for AppArmor detection and profile switching-on-exec.
- **Important symbols/configuration**:
  - `isEnabled` (via `sync.OnceValue`): checks:
    - `/sys/kernel/security/apparmor` exists
    - `/sys/module/apparmor/parameters/enabled` starts with `'Y'`
  - `setProcAttr(attr, value)`: writes to `/proc/thread-self/attr/apparmor/<attr>` with fallback to `/proc/thread-self/attr/<attr>`.
  - `changeOnExec(name)`: equivalent of `aa_change_onexec` by writing `"exec <name>"` to `exec` attr.
  - `applyProfile(name)`: no-op for empty profile; otherwise calls `changeOnExec`.
- **Dependencies**:
  - stdlib: `os`, `sync`, `errors`, `fmt`
  - `golang.org/x/sys/unix` for open flags
  - `github.com/opencontainers/runc/internal/pathrs` for lexical path cleaning and `/proc/thread-self` open helper.
- **Integration role**: Applies AppArmor confinement transition before container process `exec`, matching runc’s security setup flow.
- **Risks**:
  - `isEnabled` is cached once; runtime AppArmor state changes after first call are not reflected.
  - No pre-validation of profile name existence/format; failures surface from procfs write.
  - Reliance on procfs layout and kernel AppArmor interfaces; compatibility quirks handled only by one fallback path.
- **Study notes**:
  - `/proc/thread-self` choice is deliberate (self-only attr changes under AppArmor).
  - `LexicallyCleanPath` reduces path-manipulation risk for `attr` input.

## FILE: `sources/virtualization-containers/runc/libcontainer/apparmor/apparmor_unsupported.go`
- **Purpose**: Non-Linux stub backend selected by build tag `//go:build !linux`.
- **Important symbols**:
  - `isEnabled() bool` always `false`.
  - `applyProfile(name)` returns `ErrApparmorNotEnabled` only when `name != ""`; empty profile is treated as no-op.
- **Dependencies/config**: Build-tag-driven behavior; no external deps.
- **Integration role**: Keeps cross-platform builds functional while clearly signaling unsupported AppArmor enforcement.
- **Risks**:
  - Silent success on empty profile may hide misconfiguration if callers assume profile application always occurs.
- **Study notes**:
  - Error semantics mirror Linux API shape, letting callers write platform-neutral logic.

