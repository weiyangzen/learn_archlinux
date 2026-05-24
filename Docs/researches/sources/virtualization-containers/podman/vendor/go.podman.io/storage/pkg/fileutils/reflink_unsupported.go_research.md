# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/reflink_unsupported.go

Source group: `group-035763-f6868cd73329`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/exists_freebsd.go`
- **Purpose:** FreeBSD-specific existence checks with symlink-aware (`Exists`) and symlink-literal (`Lexists`) behavior.
- **Important symbols/configuration:** `Exists()` uses `unix.Faccessat(..., F_OK, 0)`; `Lexists()` uses `AT_SYMLINK_NOFOLLOW` and falls back to `os.Lstat` on `EINVAL` (FreeBSD < 15 behavior).
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `syscall`, `errors`.
- **Integration role:** OS-specialized backend for the shared `fileutils.Exists/Lexists` API used by storage path validation.
- **Risks:** In `Lexists` fallback path, raw `os.Lstat` error is returned (not wrapped as `os.PathError` with `faccessat` op), so error shape differs by code path.
- **Study notes:** Explicit compatibility shim for older FreeBSD kernels is the key behavior in this file.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/exists_unix.go`
- **Purpose:** Non-Windows, non-FreeBSD existence checks using `faccessat`.
- **Important symbols/configuration:** Build tag `//go:build !windows && !freebsd`; `AT_EACCESS` used for effective-ID permission semantics; `AT_SYMLINK_NOFOLLOW` for `Lexists`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`.
- **Integration role:** Default Unix implementation for fast existence probes in storage code.
- **Risks:** `faccessat` checks access/existence, not full metadata; behavior can differ from `os.Stat` in corner permission cases.
- **Study notes:** Performance-driven choice (`faccessat` over `Stat`) is intentional and repeated across variants.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/exists_windows.go`
- **Purpose:** Windows existence checks.
- **Important symbols/configuration:** `Exists` uses `os.Stat` (follows symlinks), `Lexists` uses `os.Lstat` (no symlink resolution).
- **Dependencies:** `os`.
- **Integration role:** Windows backend matching the shared API contract.
- **Risks:** Returns raw errors directly (no wrapping), unlike Unix implementations wrapping with `os.PathError{Op:"faccessat"}`.
- **Study notes:** Simpler than Unix path due lack of `faccessat` usage.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/fileutils.go`
- **Purpose:** Core cross-platform file/path utilities plus glob-like pattern matching with inclusion/exclusion semantics.
- **Important symbols/configuration:**  
  - `PatternMatcher`, `Pattern`, `MatchResult` implement ordered pattern evaluation (`!` means exclusion, later rules override earlier).  
  - `Pattern.compile()` translates ignore-style syntax (`*`, `**`, `?`) into regex and anchors it to full path with optional trailing subpath.  
  - `Matches()` is deprecated in favor of `MatchesResult()`.  
  - Utilities: `CopyFile`, `ReadSymlinkedDirectory`, `ReadSymlinkedPath`, `CreateIfNotExists`.
- **Dependencies:** stdlib (`filepath`, `regexp`, `scanner`, `os`, `io`, etc.), `github.com/sirupsen/logrus`, plus package-local `Exists`.
- **Integration role:** Shared plumbing used by storage code for ignore-like filtering, safe-ish path canonicalization, and filesystem setup/copy operations.
- **Risks:**  
  - Matcher methods are explicitly not concurrency-safe (lazy regex compile mutates state).  
  - `CopyFile` removes destination before create (non-atomic replacement window).  
  - `CreateIfNotExists` creates files with mode `0o755` and `O_CREATE` only; unusual for regular files and does not enforce truncation/exclusivity.  
  - Logging text “Skipping excluded path” is emitted when matches occur, which can be semantically confusing.
- **Study notes:** Pattern semantics are order-sensitive and “last matching rule wins”; this is critical for debugging inclusion/exclusion outcomes.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/fileutils_darwin.go`
- **Purpose:** Darwin FD usage counting.
- **Important symbols/configuration:** `GetTotalUsedFds()` runs `lsof -p <pid>`, counts output lines minus header.
- **Dependencies:** `os`, `os/exec`, `strconv`, `strings`; external `lsof` binary.
- **Integration role:** Platform-specific telemetry/helper for FD usage monitoring.
- **Risks:** Requires `lsof` availability and shell-out cost; parsing is brittle to output format changes; returns `-1` on any command error.
- **Study notes:** Unlike Linux/FreeBSD implementation, this is subprocess-based, not procfs-based.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/fileutils_solaris.go`
- **Purpose:** Solaris stub for FD counting.
- **Important symbols/configuration:** `GetTotalUsedFds()` always returns `-1`.
- **Dependencies:** none.
- **Integration role:** Satisfies cross-platform API without implementation.
- **Risks:** No observability for FD count on Solaris callers.
- **Study notes:** Sentinel `-1` consistently means “unsupported/unavailable”.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/fileutils_unix.go`
- **Purpose:** Linux/FreeBSD FD usage counting via procfs.
- **Important symbols/configuration:** Build tag `//go:build linux || freebsd`; reads `/proc/<pid>/fd`; logs error and returns `-1` on failure.
- **Dependencies:** `os`, `fmt`, `github.com/sirupsen/logrus`.
- **Integration role:** Fast in-process FD count for Unix platforms with procfs.
- **Risks:** Assumes `/proc` availability/mount; containerized or restricted environments may fail and degrade to `-1`.
- **Study notes:** Behavior is best-effort telemetry, not strict contract.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/fileutils_windows.go`
- **Purpose:** Windows stub for FD counting.
- **Important symbols/configuration:** `GetTotalUsedFds()` always returns `-1`.
- **Dependencies:** none.
- **Integration role:** API parity across OS targets.
- **Risks:** No per-process FD visibility via this helper on Windows.
- **Study notes:** Caller logic should treat negative values as unsupported.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/reflink_linux.go`
- **Purpose:** Linux reflink optimization with copy fallback.
- **Important symbols/configuration:** `ReflinkOrCopy(src,dst)` tries `unix.IoctlFileClone(dstFd, srcFd)`; on failure uses `io.Copy`.
- **Dependencies:** `golang.org/x/sys/unix`, `io`, `os`.
- **Integration role:** Storage copy primitive that can leverage CoW cloning on supported filesystems.
- **Risks:** Any reflink failure silently degrades to full copy; file offsets are respected, so non-zero seek positions can yield partial copy; metadata/xattrs are not handled here.
- **Study notes:** Performance and space efficiency depend on underlying FS clone support (e.g., btrfs/xfs features).

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/fileutils/reflink_unsupported.go`
- **Purpose:** Non-Linux fallback implementation for `ReflinkOrCopy`.
- **Important symbols/configuration:** Build tag `//go:build !linux`; always performs `io.Copy`.
- **Dependencies:** `io`, `os`.
- **Integration role:** Keeps API consistent where reflink ioctl is unavailable.
- **Risks:** No CoW optimization; same offset/metadata caveats as plain copy.
- **Study notes:** Platform split is compile-time, so callers get identical function signature across OSes.

