# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/reflink_unsupported.go

Source group: `group-028034-2999e499cbe7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/exists_freebsd.go`
- **Purpose:** FreeBSD-specific existence checks with symlink-aware and symlink-following variants.
- **Important symbols/config:**
  - `Exists(path)`: uses `unix.Faccessat(..., F_OK, 0)` (follows symlinks).
  - `Lexists(path)`: uses `AT_SYMLINK_NOFOLLOW`; falls back to `os.Lstat` on `EINVAL` (notably older FreeBSD behavior).
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `syscall`, `errors`.
- **Integration role:** Platform implementation of shared `Exists`/`Lexists` API used by higher-level helpers in `fileutils.go`.
- **Risks:**
  - FreeBSD version differences (`AT_SYMLINK_NOFOLLOW` support) require fallback path.
  - Error shape differs: `faccessat` path wraps with `*os.PathError`, fallback returns raw `os.Lstat` error.
- **Study notes:** Good example of defensive OS-compat behavior while preserving common API surface.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/exists_unix.go`
- **Purpose:** Default Unix (non-Windows, non-FreeBSD) existence checks.
- **Important symbols/config:**
  - Build tag: `!windows && !freebsd`.
  - `Exists`: `Faccessat` with `AT_EACCESS`.
  - `Lexists`: `Faccessat` with `AT_SYMLINK_NOFOLLOW|AT_EACCESS`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`.
- **Integration role:** Main Unix implementation for existence checks used across storage utilities.
- **Risks:**
  - Reliance on `faccessat` semantics (effective ID checks via `AT_EACCESS`) may differ from plain `stat` expectations.
- **Study notes:** Keeps behavior fast and consistent for “existence only” checks.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/exists_windows.go`
- **Purpose:** Windows existence checks.
- **Important symbols/config:**
  - `Exists`: `os.Stat` (follows symlinks).
  - `Lexists`: `os.Lstat` (does not resolve symlink).
- **Dependencies:** `os`.
- **Integration role:** Windows backend for shared API parity with Unix implementations.
- **Risks:** Slower than `faccessat` approach but straightforward and idiomatic on Windows.
- **Study notes:** Mirrors Unix API contract with standard library primitives.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/fileutils.go`
- **Purpose:** Core cross-platform file utility module: pattern matching, copy helper, symlink resolution helpers, and conditional creation.
- **Important symbols/config:**
  - `PatternMatcher` / `Pattern`:
    - Supports include/exclude patterns (`!` prefix for exclusions).
    - `Matches` (deprecated), `MatchesResult`, `IsMatch`, `Exclusions`, `Patterns`.
    - Pattern compilation translates glob-like syntax (`*`, `**`, `?`, escapes) into regex with path-separator awareness.
    - Not concurrency-safe (explicit in comments).
  - `MatchResult`: tracks final match state plus counts (`matches`, `excludes`).
  - `Matches(file, patterns)`: convenience constructor + matcher.
  - `CopyFile(src, dst)`: remove destination then recreate and `io.Copy`.
  - `ReadSymlinkedDirectory` / `ReadSymlinkedPath`: absolute path + symlink canonicalization + target validation.
  - `CreateIfNotExists(path, isDir)`: creates directory or file path lazily.
- **Dependencies:** `os`, `path/filepath`, `regexp`, `strings`, `text/scanner`, `io`, `fmt`, `errors`, `logrus`.
- **Integration role:** Central utility layer used broadly by storage/build tooling for filtering, safe file handling, and path normalization.
- **Risks:**
  - Matcher lazily compiles regex into mutable struct field (`p.regexp`), so concurrent use can race.
  - `CopyFile` removes destination before copy; interruption can leave no destination file.
  - `CreateIfNotExists` opens with `os.O_CREATE` only (no truncation/exclusive semantics), and ignores existing-non-notfound errors.
  - Debug log message text (“Skipping excluded path”) may be misleading when reporting positive matches.
- **Study notes:** Most behavior-critical file in this set; pattern semantics and exclusion ordering are key for caller correctness.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/fileutils_darwin.go`
- **Purpose:** macOS FD usage count.
- **Important symbols/config:**
  - `GetTotalUsedFds()`: runs `lsof -p <pid>`, counts output lines minus header.
- **Dependencies:** `os`, `os/exec`, `strconv`, `strings`.
- **Integration role:** Platform implementation of FD-count telemetry/helper.
- **Risks:**
  - Depends on external `lsof` availability and command success.
  - Returns `-1` on any failure; no structured error propagated.
  - Parsing assumes standard `lsof` output format.
- **Study notes:** Operationally convenient but less robust than `/proc`-based counting.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/fileutils_solaris.go`
- **Purpose:** Solaris stub for FD usage.
- **Important symbols/config:** `GetTotalUsedFds()` always returns `-1`.
- **Dependencies:** none beyond package.
- **Integration role:** Keeps API available on Solaris without unsupported implementation.
- **Risks:** No visibility into real FD usage on Solaris via this helper.
- **Study notes:** Explicitly documents unsupported behavior via sentinel value.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/fileutils_unix.go`
- **Purpose:** Linux/FreeBSD FD usage count through `/proc`.
- **Important symbols/config:**
  - Build tag: `linux || freebsd`.
  - `GetTotalUsedFds()`: reads `/proc/<pid>/fd`, returns entry count; logs and returns `-1` on error.
- **Dependencies:** `os`, `fmt`, `logrus`.
- **Integration role:** Native Unix implementation for FD telemetry where `/proc` is available.
- **Risks:**
  - Assumes mounted/accessible `/proc`; containerized or restricted envs may fail.
  - Error only logged, not returned.
- **Study notes:** Fast and simple for procfs-capable systems.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/fileutils_windows.go`
- **Purpose:** Windows stub for FD usage count.
- **Important symbols/config:** `GetTotalUsedFds()` returns `-1` (unsupported).
- **Dependencies:** none.
- **Integration role:** API compatibility for callers expecting this function cross-platform.
- **Risks:** Metrics/features depending on FD count must handle `-1`.
- **Study notes:** Minimal placeholder implementation.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/reflink_linux.go`
- **Purpose:** Linux optimized copy path using CoW reflink when possible.
- **Important symbols/config:**
  - `ReflinkOrCopy(src, dst)`: tries `unix.IoctlFileClone(dstFd, srcFd)`, falls back to `io.Copy`.
- **Dependencies:** `golang.org/x/sys/unix`, `io`, `os`.
- **Integration role:** Performance/storage optimization in file transfer workflows.
- **Risks:**
  - Reflink support is filesystem/kernel dependent; fallback path may be common.
  - Caller must manage file offsets/positioning before fallback `io.Copy`.
- **Study notes:** Good hybrid strategy: opportunistic optimization with transparent fallback.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/fileutils/reflink_unsupported.go`
- **Purpose:** Non-Linux fallback for `ReflinkOrCopy`.
- **Important symbols/config:**
  - Build tag: `!linux`.
  - Implementation always `io.Copy`.
- **Dependencies:** `io`, `os`.
- **Integration role:** Maintains identical API across platforms without reflink ioctl support.
- **Risks:** No CoW optimization outside Linux; potentially higher IO/storage cost.
- **Study notes:** Clean portability split via build tags.

