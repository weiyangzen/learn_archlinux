# Research: sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/debug_dragonfly.go

Source group: `group-028858-84ef0543660d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/darwin.go`
- **Purpose:** Darwin-specific low-level helpers for fsnotify internals (resource limits, FIFO/node creation, common errno aliases).
- **Important symbols/config:** `SetRlimit()`, `Maxfiles()`, `Mkfifo()`, `Mknod()`, `ErrSyscallEACCES`, `ErrUnixEACCES`, package var `maxfiles`; build tag `//go:build darwin`.
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`; Darwin `sysctl` keys `kern.maxfiles` and `kern.maxfilesperproc`.
- **Integration role:** Called by higher fsnotify layers to raise/compute file descriptor capacity and provide OS-appropriate wrappers.
- **Risks:** `Setrlimit` errors are ignored; `maxfiles` is mutable global (no sync); behavior depends on kernel limits and permission context.
- **Study notes:** Darwin is the only variant here additionally capping by sysctl values after `RLIMIT_NOFILE`.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/debug_darwin.go`
- **Purpose:** Darwin event-flag name table for debug decoding.
- **Important symbols/config:** `var names []struct{ n string; m uint32 }` with many `unix.NOTE_*` constants; one commented-out `NOTE_PCTRLMASK` due to odd value.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Consumed by shared `debug_kqueue.go` to turn `kevent.Fflags` bits into readable labels.
- **Risks:** Constant set is kernel/arch-sensitive; commented constants indicate portability quirks.
- **Study notes:** This file is data-only; debug behavior is centralized elsewhere.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/debug_dragonfly.go`
- **Purpose:** DragonFly BSD kqueue flag name map for debugging.
- **Important symbols/config:** Package-level `names` slice of `NOTE_*` masks.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Plug-in table for `debug_kqueue.go`.
- **Risks:** Missing/changed flags in `x/sys/unix` can reduce debug fidelity.
- **Study notes:** Smaller flag surface than Darwin/FreeBSD.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/debug_freebsd.go`
- **Purpose:** FreeBSD-specific kqueue debug flag labels.
- **Important symbols/config:** `names` includes FreeBSD extras like `NOTE_CLOSE`, `NOTE_OPEN`, time unit flags.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Used by `debug_kqueue.go` for event stringification.
- **Risks:** Debug output depends on completeness of this static map.
- **Study notes:** Broadest set among BSD variants shown.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/debug_kqueue.go`
- **Purpose:** Shared debug printer for kqueue-based platforms.
- **Important symbols/config:** `Debug(name string, kevent *unix.Kevent_t)`; computes matched flag names plus unknown residue and logs `FSNOTIFY_DEBUG` line with timestamp.
- **Dependencies:** `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`; build tag for `freebsd|openbsd|netbsd|dragonfly|darwin`.
- **Integration role:** Central formatter; relies on per-OS `names` table from sibling files.
- **Risks:** Writes directly to `stderr`; unknown bits shown as hex but not interpreted; no gating logic here (assumed external).
- **Study notes:** Good entry point to understand kqueue debug output format.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/debug_linux.go`
- **Purpose:** Linux/inotify debug formatter.
- **Important symbols/config:** `Debug(name string, mask, cookie uint32)`; local `names` map for `IN_*`; includes optional move `cookie`.
- **Dependencies:** `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`.
- **Integration role:** Emits decoded inotify masks for troubleshooting watcher behavior.
- **Risks:** Unknown bits remain opaque hex; name list is local (not reusable by other files).
- **Study notes:** Includes combined flags (`IN_CLOSE`, `IN_MOVE`) and specific flags (`IN_CLOSE_WRITE`, etc.), so duplicates in output can occur by design.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/debug_netbsd.go`
- **Purpose:** NetBSD kqueue debug flag dictionary.
- **Important symbols/config:** Package-level `names` with NetBSD-supported `NOTE_*`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Input table for shared kqueue debug printer.
- **Risks:** Static table drift vs kernel definitions.
- **Study notes:** Minimal, data-only platform adapter.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/debug_openbsd.go`
- **Purpose:** OpenBSD kqueue debug flag labels.
- **Important symbols/config:** `names` includes OpenBSD-specific flags (`NOTE_EOF`, `NOTE_TRUNCATE`); `NOTE_CHANGE` commented due to arch inconsistency.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Feeds `debug_kqueue.go`.
- **Risks:** Architecture-dependent constants can cause omissions.
- **Study notes:** Comment highlights practical portability handling inside vendored code.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/debug_solaris.go`
- **Purpose:** Solaris file-event debug formatter.
- **Important symbols/config:** `Debug(name string, mask int32)`; local `names` for `FILE_*`, mount-related flags; unknown bits emitted as hex.
- **Dependencies:** `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`.
- **Integration role:** Debug bridge for Solaris backend event masks.
- **Risks:** Uses signed `int32` masks; bit handling still works but interpretation relies on constant correctness.
- **Study notes:** Similar structure to Linux debug, but Solaris event taxonomy.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/debug_windows.go`
- **Purpose:** Windows file action debug formatter.
- **Important symbols/config:** `Debug(name string, mask uint32)` with `windows.FILE_ACTION_*`; normalizes path separators via `filepath.ToSlash`.
- **Dependencies:** `fmt`, `os`, `path/filepath`, `strings`, `time`, `golang.org/x/sys/windows`.
- **Integration role:** Human-readable tracing for Windows backend events.
- **Risks:** Unknown action codes only shown as hex; action constants are not bitfields semantically, though code treats them with bit checks.
- **Study notes:** Path normalization improves cross-platform log readability.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/freebsd.go`
- **Purpose:** FreeBSD-specific core helpers matching the darwin/unix internal contract.
- **Important symbols/config:** `SetRlimit()`, `Maxfiles()`, `Mkfifo()`, `Mknod()`; `Err*EACCES`; build tag `freebsd`; note `Mknod` dev cast to `uint64`.
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`.
- **Integration role:** Supplies FreeBSD implementations for shared internal API.
- **Risks:** Silent failures in `Setrlimit`; global `maxfiles` unsynchronized.
- **Study notes:** Unlike Darwin, no sysctl post-capping logic.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/internal.go`
- **Purpose:** Package declaration/doc stub for `internal`.
- **Important symbols/config:** Only package comment and `package internal`.
- **Dependencies:** None.
- **Integration role:** Documents helper package intent.
- **Risks:** None functionally.
- **Study notes:** Anchor file for package-level documentation.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/unix.go`
- **Purpose:** Default Unix (non-Windows, non-Darwin, non-FreeBSD, non-Plan9) helper implementations.
- **Important symbols/config:** Build tag `!windows && !darwin && !freebsd && !plan9`; same API as other OS files: `SetRlimit`, `Maxfiles`, `Mkfifo`, `Mknod`, `Err*EACCES`.
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`.
- **Integration role:** Fallback Unix backend glue for shared internal calls.
- **Risks:** Same silent `Setrlimit` failure behavior; assumes `unix.Mknod` signature with `int dev`.
- **Study notes:** Establishes common contract parity across OS variants.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/unix2.go`
- **Purpose:** Non-Windows symlink-privilege policy helper.
- **Important symbols/config:** `HasPrivilegesForSymlink() bool { return true }`; build tag `!windows`.
- **Dependencies:** None.
- **Integration role:** Lets higher code branch around Windows-only symlink privilege restrictions.
- **Risks:** Coarse assumption; does not reflect per-filesystem/container policy nuances.
- **Study notes:** Paired with Windows-specific real privilege check.

## `sources/virtualization-containers/containerd/vendor/github.com/fsnotify/fsnotify/internal/windows.go`
- **Purpose:** Windows-specific internal helpers and stubs for unsupported Unix features.
- **Important symbols/config:** Dummy `ErrSyscallEACCES`/`ErrUnixEACCES`; no-op `SetRlimit`; `Maxfiles` returns max `uint64`; `Mkfifo`/`Mknod` return explicit unsupported errors; `HasPrivilegesForSymlink()` checks admin SID membership or token elevation.
- **Dependencies:** `errors`, `golang.org/x/sys/windows`.
- **Integration role:** Preserves cross-platform API shape while implementing Windows privilege logic.
- **Risks:** Dummy EACCES sentinels may not be semantically equivalent to real errno comparisons; symlink privilege check depends on token query behavior in current process context.
- **Study notes:** Key portability shim: many Unix concepts are intentionally stubbed rather than emulated.

