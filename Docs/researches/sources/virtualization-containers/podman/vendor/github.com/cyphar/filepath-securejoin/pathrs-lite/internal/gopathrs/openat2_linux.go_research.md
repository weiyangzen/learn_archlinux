# Research: sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/openat2_linux.go

Source group: `group-035205-8f8d3b815674`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `doc.go`
- **Purpose:** Package doc stub for `gopathrs`; states this is a Linux-only, pure-Go, less-complete implementation of some `libpathrs` APIs.
- **Important symbols/config:** `//go:build linux`; package name `gopathrs`; MPL-2.0 licensing.
- **Dependencies:** No code deps; references external project `libpathrs` in docs.
- **Integration role:** Entry-point documentation for vendored `pathrs-lite/internal/gopathrs` used by `filepath-securejoin`.
- **Risks:** No runtime logic; only risk is expectation mismatch (“less complete”) vs callers assuming full `libpathrs` parity.
- **Study notes:** Treat this package as compatibility/security-path logic, not a full libpathrs reimplementation.

### `lookup_linux.go`
- **Purpose:** Core secure path-walk engine inside a root fd, with full lookup and partial lookup behavior mirroring `openat2(...RESOLVE_IN_ROOT...)`, including symlink edge-case emulation.
- **Important symbols/config:**
  - `PartialLookupInRoot`, `completeLookupInRoot`, internal `lookupInRoot`.
  - `symlinkStack`, `symlinkStackEntry` track symlink-resolution context for dangling-symlink semantics.
  - `consts.MaxSymlinkLimit` loop guard (`ELOOP`).
  - Fallback policy: prefer `lookupOpenat2`; only fallback to O_PATH walker when `openat2` unavailable (not when openat2 exists but fails).
- **Dependencies:** `x/sys/unix`; internal `fd`, `linux`, `procfs`, `gocompat`, `consts`; stdlib `os/path/filepath/strings/errors/fmt`.
- **Integration role:** Foundation for higher-level open/create operations (`OpenatInRoot`, `MkdirAllHandle`) by returning either fully resolved handle or deepest existing handle + remaining path.
- **Risks:**
  - Complex stateful symlink bookkeeping; bugs here could create security or semantic divergence from kernel `openat2`.
  - Partial-mode behavior around ENOENT/ENOTDIR and trailing slashes is subtle and regression-prone.
  - Correctness relies on `/proc/self/fd` checks for `..` escape and moved-root detection.
- **Study notes:** Read with two mental models: (1) kernel `openat2` parity goals, (2) fallback walker invariants (currentDir/currentPath/remainingPath + symlink stack).

### `mkdir_linux.go`
- **Purpose:** Secure recursive directory creation under a root fd, returning a handle to the created/final directory (`MkdirAllHandle`).
- **Important symbols/config:**
  - `ErrInvalidMode`, `modePermExt`, `toUnixMode`.
  - Rejects type bits/unknown mode bits; explicitly errors on suid/sgid for mkdir (Linux ignores them).
  - Uses `PartialLookupInRoot` to find deepest existing prefix, then creates remainder via `mkdirat`.
  - Refuses unresolved `..` in yet-to-create suffix.
- **Dependencies:** `lookup` path logic; internal `fd`, `linux`, `procfs`, `gocompat`; `x/sys/unix`.
- **Integration role:** Safer/more race-resistant alternative to plain `os.MkdirAll` in container/runtime path handling, while yielding reusable handle for subsequent operations.
- **Risks:**
  - Final component swap races are acknowledged as not fully preventable.
  - Behavior intentionally differs from permissive APIs (strict mode validation, `..` rejection), which may surprise callers.
  - Correctness depends on dead-inode detection and reopen checks.
- **Study notes:** Distinguish “secure enough for MkdirAll semantics” from “fully immutable path chain”; comments document practical tradeoffs.

### `open_linux.go`
- **Purpose:** Public wrapper `OpenatInRoot` for secure open-by-root-handle using complete lookup.
- **Important symbols/config:** `OpenatInRoot(root, unsafePath)` calls `completeLookupInRoot`; wraps errors as `os.PathError` with op `securejoin.OpenInRoot`.
- **Dependencies:** `lookup_linux.go` and stdlib `os`.
- **Integration role:** Thin API surface used by callers needing root-fd-based open with securejoin semantics.
- **Risks:** Minimal local logic; behavior/risk profile inherited from lookup implementation.
- **Study notes:** This file is mostly API shaping and error-context decoration.

### `openat2_linux.go`
- **Purpose:** `openat2`-based fast/safe path resolution helpers, including partial lookup implementation when kernel support exists.
- **Important symbols/config:**
  - `openat2(...)` wrapper around `fd.Openat2`; when `RESOLVE_IN_ROOT` is set, rewrites file name via `/proc/self/fd` readlink + `fd.DupWithName`.
  - `lookupOpenat2` chooses full vs partial flow.
  - `partialLookupOpenat2` linearly backs up path segments until an openable prefix is found.
  - Resolve flags: `RESOLVE_IN_ROOT`, `RESOLVE_NO_MAGICLINKS`; mkdir path walk also uses strict flags elsewhere.
- **Dependencies:** `x/sys/unix`; internal `fd`; package `pathrs-lite/procfs` (note: different import path from `internal/procfs` used in fallback walker).
- **Integration role:** Preferred lookup backend; fallback walker in `lookup_linux.go` is only for kernels lacking usable `openat2`.
- **Risks:**
  - Partial lookup currently linear scan (TODO notes binary-search optimization); potential performance hit on long paths.
  - Name-rewriting via fd duplication is subtle and tied to Go `*os.File` finalizer behavior.
  - Must preserve strict non-downgrade policy when openat2 exists.
- **Study notes:** Compare this path with fallback walker to understand semantic alignment goals and performance/security tradeoffs.

