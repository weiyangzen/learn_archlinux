# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/debug_dragonfly.go

Source group: `group-034892-c1796ea0790c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/darwin.go`
- **Purpose:** Darwin-specific internal shims for fsnotify: error aliases, file-descriptor limit tuning, and FIFO/device-node helpers.
- **Key symbols/config:** `ErrSyscallEACCES`, `ErrUnixEACCES`; package-global `maxfiles`; `SetRlimit()`, `Maxfiles()`, `Mkfifo()`, `Mknod()`.
- **Dependencies:** `syscall` (`Getrlimit`, `Setrlimit`, `SysctlUint32`) and `golang.org/x/sys/unix`.
- **Integration role:** Supplies platform implementation behind shared internal API used by watcher setup/resource planning.
- **Risks:** `Setrlimit` errors are ignored; `maxfiles` is mutable global with no synchronization; relies on Darwin sysctl keys existing.
- **Study notes:** Darwin clamps `maxfiles` against `kern.maxfiles` and `kern.maxfilesperproc`, unlike generic Unix variants.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/debug_darwin.go`
- **Purpose:** Darwin kqueue debug flag dictionary (`names`) mapping NOTE_* bitmasks to labels.
- **Key symbols/config:** `var names []struct{ n string; m uint32 }` with many Darwin-only NOTE constants.
- **Dependencies:** `golang.org/x/sys/unix` NOTE constants.
- **Integration role:** Consumed by shared kqueue debug formatter (`debug_kqueue.go`) for readable event traces.
- **Risks:** Static table can drift from kernel/xsys additions; one excluded constant comment suggests portability oddity (`NOTE_PCTRLMASK`).
- **Study notes:** Includes process/vm pressure and timing-related NOTE variants not present on other BSDs.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/debug_dragonfly.go`
- **Purpose:** DragonFly BSD NOTE_* name table for kqueue debug output.
- **Key symbols/config:** `names` table with DragonFly-supported flags.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Plugged into `debug_kqueue.go` at compile time for DragonFly builds.
- **Risks:** Missing/changed constants reduce debug fidelity.
- **Study notes:** Smaller set than Darwin/FreeBSD; includes `NOTE_PCTRLMASK` unlike Darwin file.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/debug_freebsd.go`
- **Purpose:** FreeBSD-specific NOTE_* mapping for kqueue debug decoding.
- **Key symbols/config:** `names` includes FreeBSD extras (`NOTE_OPEN`, `NOTE_CLOSE*`, `NOTE_FILE_POLL`, time units).
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Used by common kqueue debug printer.
- **Risks:** Table completeness determines usefulness when triaging watch behavior.
- **Study notes:** Most feature-rich BSD mapping in this set.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/debug_kqueue.go`
- **Purpose:** Shared kqueue debug logger for BSD/macOS targets.
- **Key symbols/config:** Build tag `freebsd || openbsd || netbsd || dragonfly || darwin`; `Debug(name string, kevent *unix.Kevent_t)`.
- **Dependencies:** `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`, and per-OS `names` table.
- **Integration role:** Converts raw `Fflags` bitmask into human-readable list and prints `FSNOTIFY_DEBUG` lines to stderr.
- **Risks:** Uses XOR removal (`unknown ^= n.m`) which assumes non-overlapping matched bits; output is best-effort debug only.
- **Study notes:** Unknown bits are preserved as hex, helpful for kernel/version mismatches.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/debug_linux.go`
- **Purpose:** Linux inotify debug formatter.
- **Key symbols/config:** `Debug(name string, mask, cookie uint32)`; local `names` mapping for IN_* flags.
- **Dependencies:** `golang.org/x/sys/unix` plus stdlib formatting/time packages.
- **Integration role:** Emits parsed inotify events, including move-cookie correlation.
- **Risks:** Bitmask decode table is local to function (easy to forget updates); unknown bits only shown as hex.
- **Study notes:** Cookie output only when non-zero, matching rename-pair diagnostics.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/debug_netbsd.go`
- **Purpose:** NetBSD NOTE_* label map for kqueue debug path.
- **Key symbols/config:** `names` table.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** OS-specific data used by shared `Debug` in `debug_kqueue.go`.
- **Risks:** Limited map means less verbose interpretation if kernel adds flags.
- **Study notes:** Includes process control/data masks and tracking flags.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/debug_openbsd.go`
- **Purpose:** OpenBSD NOTE_* name map for kqueue debug.
- **Key symbols/config:** `names` with OpenBSD-specific entries (`NOTE_EOF`, `NOTE_TRUNCATE`), and commented `NOTE_CHANGE`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Provides platform decode table for shared kqueue debug printer.
- **Risks:** Comment indicates arch-specific constant availability concerns.
- **Study notes:** Demonstrates per-arch portability handling via selective constant inclusion.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/debug_solaris.go`
- **Purpose:** Solaris event-port debug formatter.
- **Key symbols/config:** `Debug(name string, mask int32)` with FILE_* and mount-related flags.
- **Dependencies:** `golang.org/x/sys/unix`, stdlib formatting/time.
- **Integration role:** Debug output layer for Solaris backend event masks.
- **Risks:** As with others, stale table limits decode quality; no structured logging hook.
- **Study notes:** Uses `int32` mask (not `uint32`), matching Solaris constants.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/debug_windows.go`
- **Purpose:** Windows filesystem action debug formatter.
- **Key symbols/config:** `Debug(name string, mask uint32)` with `FILE_ACTION_*` mappings; path normalized via `filepath.ToSlash`.
- **Dependencies:** `golang.org/x/sys/windows`, stdlib format/time/path/string packages.
- **Integration role:** Prints readable action names for Windows watcher events.
- **Risks:** Action codes are not classic bitflags semantically, yet code uses bitmask matching pattern; unknown codes fall back to hex.
- **Study notes:** Output formatting is aligned for wide action strings.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/freebsd.go`
- **Purpose:** FreeBSD implementation of internal OS helpers (errors, rlimit, mkfifo/mknod).
- **Key symbols/config:** Same API surface as Darwin/Unix files; `Mknod` casts `dev` to `uint64` (FreeBSD signature difference).
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`.
- **Integration role:** FreeBSD-selected backend via build tags.
- **Risks:** `Setrlimit`/`Getrlimit` failures ignored; global `maxfiles` unsynchronized.
- **Study notes:** No sysctl clamping here (contrast with Darwin behavior).

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/internal.go`
- **Purpose:** Package doc stub for `internal`.
- **Key symbols/config:** No runtime symbols.
- **Dependencies:** None.
- **Integration role:** Declares package intent (“helpers”) and anchors package docs.
- **Risks:** None.
- **Study notes:** Useful as entry point when navigating vendored internals.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/unix.go`
- **Purpose:** Default non-Windows/non-Darwin/non-FreeBSD/non-Plan9 Unix helper implementation.
- **Key symbols/config:** Build tag `!windows && !darwin && !freebsd && !plan9`; same exported internals as `freebsd.go`.
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`.
- **Integration role:** Fallback Unix backend for platforms like Linux and others matching tag.
- **Risks:** Silent rlimit failure handling; shared mutable `maxfiles`.
- **Study notes:** `Mknod` uses `dev int` directly (unlike FreeBSD cast variant).

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/unix2.go`
- **Purpose:** Non-Windows symlink privilege policy.
- **Key symbols/config:** Build tag `!windows`; `HasPrivilegesForSymlink() bool { return true }`.
- **Dependencies:** None.
- **Integration role:** Provides uniform API so callers can branch on symlink capability without per-OS checks.
- **Risks:** Assumes privilege sufficiency on all non-Windows targets; may over-approximate in constrained environments.
- **Study notes:** Windows has real privilege detection in separate file.

## `sources/virtualization-containers/podman/test/tools/vendor/github.com/fsnotify/fsnotify/internal/windows.go`
- **Purpose:** Windows-specific internal helpers and privilege probe.
- **Key symbols/config:** Build tag `windows`; dummy EACCES errors; no-op `SetRlimit`; `Maxfiles` returns max `uint64`; `Mkfifo`/`Mknod` return unsupported errors; `HasPrivilegesForSymlink()` checks admin SID membership or token elevation.
- **Dependencies:** `errors`, `golang.org/x/sys/windows`.
- **Integration role:** Windows backend conforming to same internal API as Unix variants.
- **Risks:** Dummy error sentinels are intentionally non-semantic; symlink check may not cover all modern Windows developer-mode cases.
- **Study notes:** `HasPrivilegesForSymlink` uses low-level token/SID APIs and fails closed (`false`) on any API error.

