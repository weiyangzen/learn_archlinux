# Research: sources/virtualization-containers/containerd/pkg/seccomp/seccomp_unsupported.go

Source group: `group-028545-85a471cf8e0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/pkg/seccomp/seccomp.go`

**Purpose**
- Public package entrypoint for seccomp capability detection via `IsEnabled()`.

**Important symbols / configuration**
- `IsEnabled() bool`: exported wrapper that delegates to platform-specific `isEnabled()`.

**Dependencies**
- No direct imports; relies on same-package build-selected implementation of `isEnabled()`.

**Integration role**
- Provides a stable API for callers elsewhere in containerd to gate seccomp-related behavior without caring about OS details.

**Risks / caveats**
- Behavior correctness fully depends on per-OS implementation files; this file itself is only a façade.

**Study notes**
- This pattern (`exported wrapper + internal OS-specific function`) is a common Go portability design using build tags and filename suffixes.

---

## `sources/virtualization-containers/containerd/pkg/seccomp/seccomp_linux.go`

**Purpose**
- Linux implementation of seccomp kernel-support probing, including `CONFIG_SECCOMP` and `CONFIG_SECCOMP_FILTER` detection semantics.

**Important symbols / configuration**
- `enabled bool`, `enabledOnce sync.Once`: cache probe result and make probe one-time/thread-safe.
- `isEnabled() bool`: runs `unix.Prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, ...)` and treats `EINVAL` as “not supported”; any other error as “supported”.
- Implicit kernel config checks are inferred from `prctl(2)` error behavior.

**Dependencies**
- `golang.org/x/sys/unix` for `Prctl`, constants (`PR_SET_SECCOMP`, `SECCOMP_MODE_FILTER`), and `EINVAL`.
- `sync.Once` for concurrency-safe lazy init.

**Integration role**
- Core runtime feature gate for Linux seccomp usage in containerd; avoids repeated syscalls and centralizes interpretation logic.

**Risks / caveats**
- Error-based inference is subtle: assumes `EINVAL` uniquely maps to missing seccomp/seccomp-filter support per documented kernel behavior.
- Probe intentionally uses invalid filter pointer (`arg3=0`), relying on expected non-`EINVAL` failures (`EFAULT`/`EACCES`) when supported.
- Cached result is process-lifetime static; no re-probe if environment/kernel behavior changes (usually acceptable).

**Study notes**
- Good example of capability detection by syscall error taxonomy rather than version checks.
- Comments are critical here; they encode contract with kernel docs and explain why “any non-`EINVAL` means enabled”.

---

## `sources/virtualization-containers/containerd/pkg/seccomp/seccomp_unsupported.go`

**Purpose**
- Non-Linux fallback implementation of seccomp detection.

**Important symbols / configuration**
- Build tag `//go:build !linux` selects this file outside Linux.
- `isEnabled() bool` always returns `false`.

**Dependencies**
- None.

**Integration role**
- Completes cross-platform API contract so `IsEnabled()` compiles everywhere and safely disables seccomp-dependent paths on unsupported OSes.

**Risks / caveats**
- Coarse-grained by OS: any non-Linux target is treated as unsupported, with no per-platform nuance.

**Study notes**
- Standard Go conditional-compilation fallback; keeps call sites simple by avoiding per-OS checks at higher layers.

