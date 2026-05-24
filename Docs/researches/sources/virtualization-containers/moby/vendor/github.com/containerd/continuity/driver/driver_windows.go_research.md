# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/driver/driver_windows.go

Source group: `group-033209-a6f1077ebdd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/driver/driver.go`
- **Purpose:** Defines the core filesystem abstraction (`Driver`, `File`) used by continuity so higher layers can avoid direct `os` access and keep path/resource handling centralized.
- **Important symbols/configuration:**
  - `ErrNotSupported`: shared sentinel for unsupported operations.
  - `Driver` interface: open/stat/link/chown/symlink/remove/mkdir plus special node ops (`Mknod`, `Mkfifo`).
  - Optional capability interfaces: `XAttrDriver`, `LXAttrDriver`, `DeviceInfoDriver`.
  - `NewSystemDriver()` and `LocalDriver`: default concrete implementation (`driver`) backed by `os`.
- **Dependencies:** Go stdlib (`os`, `io`, `fmt`) only in this file.
- **Integration role:** Acts as contract boundary for filesystem operations across platforms; platform files extend `driver` with OS-specific behavior while callers depend on interfaces.
- **Risks/edge cases:**
  - `Lchown` casts `int64` UID/GID to `int` with TODO about width overflow.
  - Interface requires callers to pass full paths correctly; no enforcement in this file.
  - `Mknod`/`Mkfifo` are in base interface even when unsupported on some OSes.
- **Study notes:** This file is the architectural anchor; read it first to understand what platform files must implement and which capabilities are optional via type assertions.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/driver/driver_unix.go`
- **Purpose:** Unix-side implementation of advanced filesystem features: device node creation, fifo creation, xattrs (regular and symlink), and device metadata extraction.
- **Important symbols/configuration:**
  - `Mknod`, `Mkfifo` wrap lower-level errors into `*os.PathError`.
  - `Mkfifo` validates `os.ModeNamedPipe` bit before creating.
  - `Getxattr`/`LGetxattr`: list -> sort -> fetch each xattr -> copy bytes into map.
  - `Setxattr`/`LSetxattr`: apply all attrs without rollback semantics.
  - `DeviceInfo` delegates to devices helper.
- **Dependencies:** `github.com/containerd/continuity/devices`, `github.com/containerd/continuity/sysx`, plus stdlib `errors`, `fmt`, `os`, `sort`.
- **Integration role:** Supplies optional interfaces from `driver.go` (`XAttrDriver`, `LXAttrDriver`, `DeviceInfoDriver`) on Unix builds.
- **Risks/edge cases:**
  - Partial updates possible in `Setxattr`/`LSetxattr` if one attr fails mid-loop.
  - Sort stabilizes output ordering for deterministic behavior, but map iteration remains unordered when writing attrs.
  - Commented append/copy trick assumes unique xattr names.
- **Study notes:** Key file for metadata fidelity in snapshot/restore flows; examine callers for expectations around rollback and deterministic attribute application.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/driver/driver_windows.go`
- **Purpose:** Windows-specific handling for unsupported Unix node operations and fallback `Lchmod` behavior.
- **Important symbols/configuration:**
  - Build note documents Go 1.13 minimum rationale (`os.Readlink` bug in older versions).
  - `Mknod` and `Mkfifo` return `PathError` wrapping `ErrNotSupported`.
  - `Lchmod` currently calls `os.Chmod` and has TODO for true Windows equivalent.
- **Dependencies:** stdlib `os`.
- **Integration role:** Keeps interface conformance on Windows while making unsupported semantics explicit via errors.
- **Risks/edge cases:**
  - `Lchmod` does not truly guarantee “no symlink follow” semantics on Windows.
  - Callers must handle `ErrNotSupported` paths for cross-platform logic.
- **Study notes:** Important for portability audits; check whether callers degrade gracefully when special file operations are unavailable.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/driver/lchmod_linux.go`
- **Purpose:** Linux implementation of `Lchmod` with symlink-specific workaround.
- **Important symbols/configuration:**
  - If target is symlink, function returns `nil` (skip) because Linux symlink mode changes are not supported as needed.
  - Uses `unix.Fchmodat(AT_FDCWD, path, mode, 0)` for non-symlink targets.
  - Wraps syscall errors in `*os.PathError`.
- **Dependencies:** `golang.org/x/sys/unix`, stdlib `os`.
- **Integration role:** Overrides/fulfills `Lchmod` behavior for Linux builds with platform-accurate semantics.
- **Risks/edge cases:**
  - Uses `os.Stat` (follows symlinks) for symlink detection; this may miss intended `lstat`-style semantics.
  - Silent no-op on symlinks can hide permission-intent mismatches.
- **Study notes:** Compare with non-Linux Unix behavior (`AT_SYMLINK_NOFOLLOW`) to understand portability differences.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/driver/lchmod_unix.go`
- **Purpose:** Non-Linux Unix `Lchmod` using no-follow flag.
- **Important symbols/configuration:**
  - Build tags: `darwin`, `freebsd`, `netbsd`, `openbsd`, `dragonfly`, `solaris`.
  - Calls `unix.Fchmodat(..., unix.AT_SYMLINK_NOFOLLOW)` and wraps errors as `PathError`.
- **Dependencies:** `golang.org/x/sys/unix`, stdlib `os`.
- **Integration role:** Provides stronger “lchmod” semantics than Linux variant where supported by kernel/syscall behavior.
- **Risks/edge cases:**
  - Runtime behavior still depends on OS/filesystem syscall support.
- **Study notes:** This file plus Linux/windows variants show deliberate semantic divergence behind same method name.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/driver/utils.go`
- **Purpose:** Convenience helpers (`ReadFile`, `WriteFile`, `ReadDir`) that mirror `os` helpers but operate through `Driver`.
- **Important symbols/configuration:**
  - `ReadFile`: `Open` + `io.ReadAll`.
  - `WriteFile`: `OpenFile(O_WRONLY|O_CREATE|O_TRUNC)` + full-length write check (`io.ErrShortWrite`).
  - `ReadDir`: `Open` + `Readdir(-1)` + name sort via `fileInfos` sort.Interface.
- **Dependencies:** stdlib `io`, `os`, `sort`.
- **Integration role:** Reduces direct filesystem usage in higher layers and keeps deterministic directory ordering.
- **Risks/edge cases:**
  - `WriteFile` does not fsync; durability depends on caller/system.
  - Sorting by `Name()` only; no locale/case normalization.
- **Study notes:** These helpers are the likely entry points used by higher-level continuity code; useful for tracing common read/write behavior through the abstraction.

