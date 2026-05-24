# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/devices/devices_windows.go

Source group: `group-028749-26aa9a73253c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [devices.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/devices/devices.go)
- **Purpose:** Defines package-level sentinel `ErrNotSupported`.
- **Important symbols/config:** `var ErrNotSupported = fmt.Errorf("not supported")`.
- **Dependencies:** Standard `fmt` only.
- **Integration role:** Shared error value used by platform-specific implementations (notably Windows) to wrap unsupported operations.
- **Risks:** As a plain `error` var (not custom type), matching should use `errors.Is` only when wrapped correctly.
- **Study notes:** This file is the cross-platform anchor for unsupported-device behavior.

### [devices_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/devices/devices_unix.go)
- **Purpose:** Unix-side device introspection and node creation helpers (`DeviceInfo`, `Mknod`, `syscallMode`).
- **Important symbols/config:**
  - Build tag: `//go:build !windows`.
  - `DeviceInfo(fi os.FileInfo)` extracts major/minor from `fi.Sys().(*syscall.Stat_t).Rdev`.
  - `Mknod(p, mode, major, minor)` maps Go file mode to Unix mode bits and device type (`S_IFCHR`, `S_IFBLK`, `S_IFIFO`), then calls internal `mknod`.
  - `syscallMode` maps portable mode flags (`setuid`, `setgid`, sticky) to syscall flags.
- **Dependencies:** `os`, `syscall`, `fmt`, `golang.org/x/sys/unix`.
- **Integration role:** Core portability layer used by continuity code to recreate device/special files with correct metadata on Unix-like systems.
- **Risks:**
  - `DeviceInfo` fails if `fi.Sys()` is not `*syscall.Stat_t`.
  - `Mknod` requires privileges/capabilities; runtime failure likely in restricted/containerized contexts.
  - API asymmetry: `Mknod` exists only on non-Windows builds.
- **Study notes:** The exported `Mknod` defers ABI differences to per-OS `mknod` shims.

### [devices_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/devices/devices_windows.go)
- **Purpose:** Windows fallback for device info queries.
- **Important symbols/config:** `DeviceInfo` always returns error wrapping `ErrNotSupported`.
- **Dependencies:** `fmt`, `os`.
- **Integration role:** Explicitly signals unsupported device major/minor extraction on Windows.
- **Risks:** Any caller expecting device numbers must branch by platform or handle this error path.
- **Study notes:** Consistent unsupported contract via `%w` wrapping helps `errors.Is(err, ErrNotSupported)` checks.

### [mknod_freebsd.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/devices/mknod_freebsd.go)
- **Purpose:** FreeBSD/DragonFly-specific internal `mknod` implementation.
- **Important symbols/config:** Build tag `//go:build freebsd || dragonfly`; calls `unix.Mknod(path, mode, dev)` with `uint64` device argument.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Platform shim selected by build tags to satisfy `Mknod` flow from `devices_unix.go`.
- **Risks:** Behavior and argument ABI rely on `x/sys/unix` correctness for these kernels.
- **Study notes:** Exists because `unix.Mknod` signature differs across Unix targets.

### [mknod_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/devices/mknod_unix.go)
- **Purpose:** Default non-FreeBSD, non-Windows `mknod` shim.
- **Important symbols/config:** Build tag `//go:build !(freebsd || windows)`; converts `dev uint64` to `int` for `unix.Mknod`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Main Unix implementation path backing exported `Mknod`.
- **Risks:** `uint64 -> int` conversion could truncate on unusual large values (normally safe for encoded major/minor ranges used in practice).
- **Study notes:** This file plus `mknod_freebsd.go` isolates syscall-signature differences behind one internal function name.

