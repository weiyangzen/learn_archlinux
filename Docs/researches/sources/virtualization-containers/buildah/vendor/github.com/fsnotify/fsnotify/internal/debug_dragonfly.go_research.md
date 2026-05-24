# Research: sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/debug_dragonfly.go

Source group: `group-027690-dcc761ebe902`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/darwin.go`
- **Purpose:** Darwin-specific low-level helpers for fsnotify internals: permission error aliases, fd-limit tuning, FIFO/device node wrappers.
- **Important symbols/config:** `ErrSyscallEACCES`, `ErrUnixEACCES`, package-global `maxfiles`; `SetRlimit()` raises `RLIMIT_NOFILE` to max and then clamps using `kern.maxfiles` and `kern.maxfilesperproc`; `Maxfiles()`, `Mkfifo()`, `Mknod()`.
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`; Darwin `sysctl` keys.
- **Integration role:** Supplies OS-adapted primitives used by higher fsnotify code for watcher scaling and file-node operations.
- **Risks:** `Setrlimit` errors are ignored; `maxfiles` is mutable global with implicit init ordering assumptions; sysctl availability may vary.
- **Study notes:** Darwin path is stricter than generic Unix because of additional kernel caps.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/debug_darwin.go`
- **Purpose:** Darwin kqueue flag name table used for debug decoding.
- **Important symbols/config:** `names []struct{ n string; m uint32 }` mapping many `unix.NOTE_*` constants; one constant intentionally commented (`NOTE_PCTRLMASK`) due to odd value.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Data source consumed by shared `debug_kqueue.go` formatter.
- **Risks:** Constant-set drift across OS/arch revisions; commented-out entries show portability quirks.
- **Study notes:** Richest table among BSD variants, reflecting Darwin-specific NOTE flags.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/debug_dragonfly.go`
- **Purpose:** DragonFlyBSD kqueue flag name table for debugging.
- **Important symbols/config:** `names` map for DragonFly `NOTE_*` constants.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Plug-in data for shared kqueue debug printer.
- **Risks:** Missing/changed kernel flags will surface as unknown hex in output.
- **Study notes:** Similar structure across BSD files enables per-OS compile-time specialization.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/debug_freebsd.go`
- **Purpose:** FreeBSD kqueue flag name table for debug output.
- **Important symbols/config:** Includes FreeBSD-specific flags like `NOTE_CLOSE_WRITE`, `NOTE_FILE_POLL`, timing-unit flags.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Enables readable event diagnostics via shared kqueue debug path.
- **Risks:** If kernel/x/sys constants differ, decoded strings may be incomplete.
- **Study notes:** FreeBSD list is broader than some BSD peers.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/debug_kqueue.go`
- **Purpose:** Shared debug formatter for kqueue-based platforms.
- **Important symbols/config:** Build tag `freebsd || openbsd || netbsd || dragonfly || darwin`; `Debug(name string, kevent *unix.Kevent_t)` decodes `Fflags` against platform `names`, appends unknown mask bits, prints timestamped line to `stderr`.
- **Dependencies:** `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`, plus per-OS `names` variable.
- **Integration role:** Central debug sink for BSD/Darwin backends when fsnotify debug mode is active.
- **Risks:** Output is best-effort; unknown bits can hide semantic changes; no synchronization around stderr writes.
- **Study notes:** Clean separation: shared formatter + per-OS flag dictionaries.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/debug_linux.go`
- **Purpose:** Linux inotify event debug formatter.
- **Important symbols/config:** `Debug(name string, mask, cookie uint32)` with local `IN_*` table; prints decoded flags, unknown bits, and optional move `cookie`.
- **Dependencies:** `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`.
- **Integration role:** Linux-specific readable trace utility for watcher event troubleshooting.
- **Risks:** Table is static; new inotify bits appear as hex only.
- **Study notes:** Cookie handling is important for `IN_MOVED_FROM/TO` correlation.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/debug_netbsd.go`
- **Purpose:** NetBSD kqueue flag name mapping for debug decoding.
- **Important symbols/config:** `names` table of NetBSD-supported `NOTE_*`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Provides NetBSD decoding data to shared kqueue debugger.
- **Risks:** Partial table vs kernel reality leads to unknown-bit fallbacks.
- **Study notes:** Leaner set than Darwin/FreeBSD.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/debug_openbsd.go`
- **Purpose:** OpenBSD kqueue debug flag mapping.
- **Important symbols/config:** `names` includes OpenBSD-specific `NOTE_EOF`/`NOTE_TRUNCATE`; commented `NOTE_CHANGE` notes 386 inconsistency.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** OpenBSD variant for shared debug decoding.
- **Risks:** Arch-specific constant availability can break uniformity.
- **Study notes:** Inline comments document real portability caveats.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/debug_solaris.go`
- **Purpose:** Solaris/illumos file event debug formatter.
- **Important symbols/config:** `Debug(name string, mask int32)` decodes `FILE_*`, mount, and exception flags; prints timestamped decoded set.
- **Dependencies:** `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`.
- **Integration role:** Solaris-specific diagnostics equivalent to Linux/BSD debug helpers.
- **Risks:** Unknown/new event bits degrade readability to hex fallback.
- **Study notes:** Uses `int32` mask type, unlike most uint32 paths.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/debug_windows.go`
- **Purpose:** Windows file action debug formatter.
- **Important symbols/config:** `Debug(name string, mask uint32)` decodes `FILE_ACTION_*`; normalizes path with `filepath.ToSlash`; prints to stderr.
- **Dependencies:** `fmt`, `os`, `path/filepath`, `strings`, `time`, `golang.org/x/sys/windows`.
- **Integration role:** Human-readable event tracing for Windows backend.
- **Risks:** Only action codes listed; unknown actions show hex.
- **Study notes:** Path normalization helps cross-platform log readability.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/freebsd.go`
- **Purpose:** FreeBSD-specific internal syscall helpers.
- **Important symbols/config:** Same pattern as Darwin/Unix for EACCES aliases and `maxfiles`; `SetRlimit()` raises `RLIMIT_NOFILE`; `Mknod` casts `dev` to `uint64`.
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`.
- **Integration role:** FreeBSD backend compatibility layer for shared higher-level fsnotify code.
- **Risks:** Silent `Setrlimit` failure; global mutable `maxfiles`; type cast assumptions for device IDs.
- **Study notes:** Lacks Darwin sysctl clamping, so uses only rlimit-derived ceiling.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/internal.go`
- **Purpose:** Declares package intent (`internal` helpers).
- **Important symbols/config:** Only package comment and `package internal`.
- **Dependencies:** None.
- **Integration role:** Documentation anchor for the helper package.
- **Risks:** None directly.
- **Study notes:** Minimal file, useful for package-level discoverability.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/unix.go`
- **Purpose:** Generic Unix helpers for non-Windows/non-Darwin/non-FreeBSD/non-Plan9 targets.
- **Important symbols/config:** Build tag excludes specific OSes; defines EACCES aliases, `maxfiles`, `SetRlimit()`, `Maxfiles()`, `Mkfifo()`, `Mknod()`.
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`.
- **Integration role:** Default Unix implementation used by Linux and other supported Unix-like targets not overridden elsewhere.
- **Risks:** Same silent error handling and global state patterns.
- **Study notes:** Core fallback implementation; platform overrides exist where syscall signatures/caps differ.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/unix2.go`
- **Purpose:** Non-Windows symlink privilege policy.
- **Important symbols/config:** Build tag `!windows`; `HasPrivilegesForSymlink() bool` always returns `true`.
- **Dependencies:** None.
- **Integration role:** Abstracts privilege checks so callers can branch uniformly across OSes.
- **Risks:** Assumes Unix-like platforms do not need extra privilege gating for symlink creation.
- **Study notes:** Paired with Windows-specific real check.

### `sources/virtualization-containers/buildah/vendor/github.com/fsnotify/fsnotify/internal/windows.go`
- **Purpose:** Windows-specific internal compatibility helpers and symlink privilege detection.
- **Important symbols/config:** Dummy `ErrSyscallEACCES`/`ErrUnixEACCES`; no-op `SetRlimit`; `Maxfiles()` returns max `uint64`; `Mkfifo`/`Mknod` return unsupported errors; `HasPrivilegesForSymlink()` checks admin SID membership or token elevation.
- **Dependencies:** `errors`, `golang.org/x/sys/windows`.
- **Integration role:** Keeps cross-platform call sites compiling while enforcing Windows capability differences.
- **Risks:** Dummy EACCES sentinels are not real errno values; privilege check tied to token semantics (UAC/session nuances possible).
- **Study notes:** Explicitly models unsupported Unix filesystem primitives on Windows instead of emulating them.

