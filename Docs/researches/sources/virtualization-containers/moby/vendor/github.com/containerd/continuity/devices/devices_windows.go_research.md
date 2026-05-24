# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/devices/devices_windows.go

Source group: `group-033208-d53cd5bfb87b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/devices/devices.go`
- **Purpose:** Defines package-level sentinel error `ErrNotSupported` for unsupported device operations.
- **Important symbols/config:** `var ErrNotSupported = fmt.Errorf("not supported")`.
- **Dependencies:** Standard library `fmt`.
- **Integration role:** Shared error token used by OS-specific implementations (notably Windows) to wrap/standardize unsupported-path failures.
- **Risks:** It is not exported as a typed error; callers should use `errors.Is(err, ErrNotSupported)` when wrapped.
- **Study notes:** This file is intentionally minimal and acts as cross-platform glue.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/devices/devices_unix.go`
- **Purpose:** Unix implementation of device metadata extraction and node creation helpers.
- **Important symbols/config:**
  - `DeviceInfo(fi os.FileInfo) (major, minor uint64, err error)` extracts device major/minor from `*syscall.Stat_t.Rdev`.
  - `Mknod(p string, mode os.FileMode, major, minor int) error` maps Go file mode bits to Unix node types and calls internal `mknod`.
  - `syscallMode(i os.FileMode) uint32` translates permission/setuid/setgid/sticky bits.
  - Build tag: `//go:build !windows`.
- **Dependencies:** `os`, `syscall`, `fmt`, `golang.org/x/sys/unix`.
- **Integration role:** Core portability layer for creating block/char/FIFO nodes and reading device IDs in non-Windows builds; likely consumed by higher-level filesystem restore/apply logic in continuity.
- **Risks:**
  - `fi.Sys()` type assertion to `*syscall.Stat_t` can fail on non-standard `FileInfo` sources.
  - `Mknod` needs elevated privileges/capabilities; failures are environment-dependent.
  - Mode handling only covers device/FIFO + permission/special bits; regular file semantics are not handled here.
- **Study notes:** `unix.Major/Minor/Mkdev` centralize platform-specific encoding details; this file delegates final syscall signature differences to per-OS `mknod` shims.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/devices/devices_windows.go`
- **Purpose:** Windows stub for `DeviceInfo`.
- **Important symbols/config:** `DeviceInfo` always returns wrapped `ErrNotSupported`.
- **Dependencies:** `fmt`, `os`.
- **Integration role:** Keeps API surface for `DeviceInfo` present on Windows while explicitly signaling unsupported behavior.
- **Risks:** Any Windows caller expecting real major/minor values must branch by platform or handle `ErrNotSupported`.
- **Study notes:** No `Mknod` equivalent is provided in this file set for Windows; cross-platform code must guard calls to Unix-only functionality.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/devices/mknod_freebsd.go`
- **Purpose:** FreeBSD/DragonFly-specific `mknod` wrapper with native syscall signature.
- **Important symbols/config:**
  - Build tag: `//go:build freebsd || dragonfly`.
  - `mknod(path string, mode uint32, dev uint64) error` calls `unix.Mknod(path, mode, dev)`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Backend used by `Mknod` in `devices_unix.go` to absorb OS syscall ABI differences.
- **Risks:** Same privilege and filesystem policy constraints as any `mknod` call.
- **Study notes:** Signature differs from the generic Unix shim (`dev` remains `uint64` here), reflecting OS-specific `unix.Mknod` API.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/continuity/devices/mknod_unix.go`
- **Purpose:** Default non-FreeBSD, non-Windows Unix `mknod` wrapper.
- **Important symbols/config:**
  - Build tag: `//go:build !(freebsd || windows)`.
  - `mknod(path string, mode uint32, dev uint64) error` calls `unix.Mknod(path, mode, int(dev))`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Companion shim for Linux/macOS/other supported Unix targets, enabling shared higher-level `Mknod` logic.
- **Risks:** Cast `uint64 -> int` could be architecture-sensitive in theory; practical impact depends on platform `unix.Mknod` expectations and encoded `dev` width.
- **Study notes:** Together with `mknod_freebsd.go`, this isolates syscall signature variance behind one private function name.

