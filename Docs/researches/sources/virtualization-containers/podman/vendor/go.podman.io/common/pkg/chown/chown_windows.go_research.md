# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/chown/chown_windows.go

Source group: `group-035617-ab29eb0999fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/chown/chown.go`
- **Purpose:** Defines `DangerousHostPath(path)` to block ownership changes on critical host locations before any `chown` operation.
- **Important symbols/config:**
  - `excludePaths` hardcoded denylist of sensitive paths (`/`, `/etc`, `/usr`, `/var`, etc.).
  - Dynamically extends denylist with:
    - Current home from `homedir.Get()`.
    - `SUDO_USER` home via `os.Getenv` + `user.Lookup`.
  - Path normalization flow: `filepath.Abs` -> `filepath.EvalSymlinks`.
- **Dependencies:** `os`, `os/user`, `filepath`, and Podman storage helper `go.podman.io/storage/pkg/homedir`.
- **Integration role:** Safety gate used by ownership-changing code (notably volume `:U` behavior) to prevent destructive host-wide `chown`.
- **Risks/edge cases:**
  - Denylist match is **exact path equality**; descendants of blocked dirs are not automatically blocked.
  - `EvalSymlinks` requires resolvable existing paths; failures are treated as dangerous (returns `true` + error).
  - Security posture depends on completeness of static denylist.
- **Study notes:** Core safety policy lives here; any behavior change for host-path chown protection should start in this file.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/chown/chown_unix.go`
- **Purpose:** Unix implementation of `ChangeHostPathOwnership(path, recursive, uid, gid)` for host path ownership changes.
- **Important symbols/config:**
  - Build tag: `//go:build !windows`.
  - Calls `DangerousHostPath` first; aborts with manual `chown -R` guidance if blocked.
  - Recursive mode: `filepath.Walk` + per-entry `os.Lchown`.
  - Non-recursive mode: `os.Lstat` + single `os.Lchown`.
  - Uses `f.Sys().(*syscall.Stat_t)` to read current UID/GID and skips no-op chowns.
- **Dependencies:** `fmt`, `os`, `filepath`, `syscall`, and local safety function.
- **Integration role:** Operational path for Podman volume `:U` semantics on Unix hosts.
- **Risks/edge cases:**
  - Type assertion to `*syscall.Stat_t` assumes Unix stat layout; would panic if violated.
  - Uses `Lchown` (does not follow symlinks), which is intentional but important for behavior.
  - Recursive walk can partially apply before an error; caller gets failure after some entries may already be changed.
- **Study notes:** This file combines safety enforcement + execution logic; useful area for auditing permission/escalation behavior and partial-failure handling.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/chown/chown_windows.go`
- **Purpose:** Windows stub for `ChangeHostPathOwnership`.
- **Important symbols/config:** Always returns `errors.New("windows not supported")`.
- **Dependencies:** Standard `errors` only.
- **Integration role:** Platform-specific compatibility surface so callers can compile on Windows but receive explicit unsupported behavior.
- **Risks/edge cases:** No fallback behavior; callers must handle this error path gracefully on Windows.
- **Study notes:** Minimal by design; any future Windows support would be implemented here behind platform split.

