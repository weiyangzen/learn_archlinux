# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/reflink_unsupported.go

Source group: `group-037571-d63db753761a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/exists_freebsd.go`
- **Purpose:** FreeBSD-specific existence checks with symlink-following (`Exists`) and symlink-aware (`Lexists`) behavior.
- **Important symbols/config:** Uses `unix.Faccessat(AT_FDCWD, path, F_OK, ...)`; `Lexists` uses `AT_SYMLINK_NOFOLLOW` and falls back to `os.Lstat` on `EINVAL` (pre-FreeBSD 15 behavior).
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `syscall`, `errors`.
- **Integration role:** Provides platform implementation for shared `fileutils.Exists/Lexists` API.
- **Risks:** Error-shape inconsistency: most errors are wrapped in `*os.PathError`, but FreeBSD fallback returns raw `os.Lstat` error; callers relying on exact error typing may see differences.
- **Study notes:** The `EINVAL` fallback is a deliberate compatibility shim for kernel/userspace flag support mismatch.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/exists_unix.go`
- **Purpose:** Non-Windows, non-FreeBSD existence checks using `faccessat`.
- **Important symbols/config:** Build tag `!windows && !freebsd`; `Exists` uses `AT_EACCESS`, `Lexists` uses `AT_SYMLINK_NOFOLLOW|AT_EACCESS`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`.
- **Integration role:** Default Unix implementation where FreeBSD quirks are not needed.
- **Risks:** `faccessat` can return permission-related failures, not only “not exists”; callers must interpret via `os.IsNotExist` etc.
- **Study notes:** Uses syscall path for speed versus `os.Stat` when only existence is needed.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/exists_windows.go`
- **Purpose:** Windows existence checks using standard library stat calls.
- **Important symbols/config:** `Exists` -> `os.Stat`; `Lexists` -> `os.Lstat`.
- **Dependencies:** `os`.
- **Integration role:** Platform-specific fallback where `faccessat` path is unavailable.
- **Risks:** Simpler but potentially slower than Unix faccessat path.
- **Study notes:** Behavior mirrors Unix semantics: `Stat` follows symlinks, `Lstat` does not.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/fileutils.go`
- **Purpose:** Core file/path utilities: pattern matching, copy, symlink resolution, conditional creation.
- **Important symbols/config:**
  - `PatternMatcher`, `Pattern`, `MatchResult`.
  - Exclusion syntax: pattern starting with `!`.
  - `Pattern.compile()` translates glob-like syntax (`*`, `**`, `?`) into regex.
  - `Matches` is deprecated in favor of `MatchesResult`.
- **Dependencies:** `filepath`, `regexp`, `text/scanner`, `os`, `io`, `strings`, `fmt`, `logrus`.
- **Integration role:** Shared utility layer for filtering file paths and basic filesystem operations across storage/packaging flows.
- **Risks:**
  - Matcher methods are explicitly **not concurrency-safe** (lazy regex compile mutates state).
  - `CreateIfNotExists` only acts on `os.IsNotExist`; other `Exists` errors are effectively ignored.
  - `CopyFile` removes destination before copy, so failures after removal can lose existing destination content.
  - Debug log text in match methods (“Skipping excluded path”) can be misleading when positive matches occurred.
- **Study notes:** Matching semantics are “last matching rule wins,” including exclusions; compiled regex suffix `(<sep>.*)?$` allows directory-prefix style matches.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/fileutils_darwin.go`
- **Purpose:** Darwin-specific FD usage count.
- **Important symbols/config:** `GetTotalUsedFds()` runs `lsof -p <pid>` and returns line count minus header.
- **Dependencies:** `os`, `os/exec`, `strconv`, `strings`; external `lsof` binary.
- **Integration role:** Supplies the same telemetry-style API as other OS files.
- **Risks:** Returns `-1` on command failure; depends on `lsof` availability and output format stability.
- **Study notes:** Operationally heavier than `/proc`-based approach.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/fileutils_solaris.go`
- **Purpose:** Solaris stub for FD count.
- **Important symbols/config:** `GetTotalUsedFds()` always returns `-1`.
- **Dependencies:** none.
- **Integration role:** Keeps API parity without implementation.
- **Risks:** No usable FD metric on Solaris through this path.
- **Study notes:** Comment indicates Solaris limits are per-process; implementation intentionally omitted.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/fileutils_unix.go`
- **Purpose:** Linux/FreeBSD FD usage count via procfs.
- **Important symbols/config:** Build tag `linux || freebsd`; reads `/proc/<pid>/fd`; logs error then returns `-1`.
- **Dependencies:** `os`, `fmt`, `logrus`.
- **Integration role:** Efficient Unix implementation for `GetTotalUsedFds`.
- **Risks:** Requires mounted/accessible `/proc`; failures are only logged.
- **Study notes:** Straight count of directory entries, not differentiated by FD type.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/fileutils_windows.go`
- **Purpose:** Windows stub for FD usage count.
- **Important symbols/config:** `GetTotalUsedFds()` returns `-1` (unsupported).
- **Dependencies:** none.
- **Integration role:** API compatibility on Windows.
- **Risks:** Any caller expecting nonnegative metric must handle unsupported sentinel.
- **Study notes:** Matches Solaris fallback pattern.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/reflink_linux.go`
- **Purpose:** Linux fast-copy helper: try CoW reflink, fallback to byte copy.
- **Important symbols/config:** `ReflinkOrCopy(src, dst)` uses `unix.IoctlFileClone(dstFd, srcFd)`, then `io.Copy` on failure.
- **Dependencies:** `golang.org/x/sys/unix`, `io`, `os`.
- **Integration role:** Optimizes copy-heavy workflows on filesystems supporting clone ioctls.
- **Risks:** Fallback copy uses current file offsets; caller must ensure correct seek/truncate state before calling.
- **Study notes:** No explicit detection of “unsupported vs transient” failure; all clone failures go to copy path.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/fileutils/reflink_unsupported.go`
- **Purpose:** Non-Linux implementation of `ReflinkOrCopy`.
- **Important symbols/config:** Build tag `!linux`; always performs `io.Copy`.
- **Dependencies:** `io`, `os`.
- **Integration role:** Maintains portable API where reflink ioctl is unavailable.
- **Risks:** No CoW optimization; same offset-state caveat as Linux fallback applies.
- **Study notes:** Clean compatibility shim with predictable behavior.

