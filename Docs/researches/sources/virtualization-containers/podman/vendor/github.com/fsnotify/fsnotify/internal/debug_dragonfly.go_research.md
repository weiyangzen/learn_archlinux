# Research: sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/debug_dragonfly.go

Source group: `group-035247-37fed01a89aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/darwin.go`
- **Purpose:** Darwin-specific syscall shim for `fsnotify/internal`; normalizes a few OS primitives behind package-level functions/vars.
- **Important symbols/config:** Build tag `//go:build darwin`; `ErrSyscallEACCES`, `ErrUnixEACCES`, `maxfiles`, `Maxfiles()`, `Mkfifo()`, `Mknod()`.
- **Dependencies:** `syscall` and `golang.org/x/sys/unix`.
- **Integration role:** Gives upper layers a common internal API while preserving Darwin syscall types/signatures.
- **Risks:** `maxfiles` is only declared here; if not set elsewhere it stays `0`. `Mknod`/`Mkfifo` behavior depends on runtime privileges and filesystem support.
- **Study notes:** Compare against `freebsd.go`/`unix.go` for subtle signature differences (`Mknod` dev arg handling).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/debug_darwin.go`
- **Purpose:** Darwin event-flag name table used by kqueue debug output.
- **Important symbols/config:** Global `names []struct{ n string; m uint32 }` mapping `NOTE_*` constants.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Consumed by `debug_kqueue.go` to decode `kevent.Fflags` into readable labels.
- **Risks:** Missing/changed kernel flags show up as unknown hex in debug output.
- **Study notes:** Table-driven design makes OS-specific flag coverage explicit.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/debug_dragonfly.go`
- **Purpose:** DragonFlyBSD kqueue flag-name mapping for debug.
- **Important symbols/config:** `names` table with `NOTE_ATTRIB/DELETE/EXTEND/LINK/RENAME/WRITE`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Shared decode input for `debug_kqueue.go`.
- **Risks:** Divergence from actual DragonFly flag set reduces debug fidelity.
- **Study notes:** Same shape as Darwin/NetBSD, enabling shared parser logic.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/debug_freebsd.go`
- **Purpose:** FreeBSD-specific debug flag mapping with broader event coverage.
- **Important symbols/config:** `names` includes extra `NOTE_REVOKE/OPEN/CLOSE/CLOSE_WRITE/READ`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Feeds `debug_kqueue.go` with FreeBSD-native kqueue semantics.
- **Risks:** More flags means more chance of version skew if constants evolve.
- **Study notes:** FreeBSD table shows richer event granularity than some BSD peers.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/debug_kqueue.go`
- **Purpose:** Shared kqueue debug formatter for BSD/macOS platforms.
- **Important symbols/config:** Build tag for `freebsd/openbsd/netbsd/dragonfly/darwin`; `Debug(name string, kevent *unix.Kevent_t)`.
- **Dependencies:** `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`, and OS-local `names` table.
- **Integration role:** Converts bitmask flags to readable text and emits `FSNOTIFY_DEBUG` lines to `stderr`.
- **Risks:** Uses XOR (`unknown ^= n.m`) to clear matched bits; works for distinct bits but can be fragile with overlapping masks. Debug logging can be noisy in high-event workloads.
- **Study notes:** Good reference for understanding per-OS kqueue flag interpretation path.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/debug_linux.go`
- **Purpose:** Linux inotify debug formatter.
- **Important symbols/config:** `Debug(name string, mask, cookie uint32)` with inline `IN_*` mapping table.
- **Dependencies:** `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`.
- **Integration role:** Decodes inotify masks and optional move `cookie` for traceability.
- **Risks:** Same XOR-clearing caveat for unknown bits; table is local to function, so extension requires code edit rather than shared data update.
- **Study notes:** Includes combined pseudo-flags (`IN_CLOSE`, `IN_MOVE`) plus concrete flags, useful when reading mixed inotify events.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/debug_netbsd.go`
- **Purpose:** NetBSD flag mapping for kqueue debug output.
- **Important symbols/config:** `names` with core `NOTE_*` entries.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Provider table for shared `debug_kqueue.go`.
- **Risks:** Limited flag list may leave valid bits as hex-unknown.
- **Study notes:** Structurally identical to Darwin/DragonFly mapping modules.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/debug_openbsd.go`
- **Purpose:** OpenBSD-specific kqueue debug mapping.
- **Important symbols/config:** `names` includes `NOTE_TRUNCATE` in addition to common `NOTE_*`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Supplies OpenBSD event labels to shared kqueue debug formatter.
- **Risks:** Any OpenBSD-specific flags not listed become opaque hex output.
- **Study notes:** Presence of `NOTE_TRUNCATE` highlights OS-level semantic differences.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/debug_solaris.go`
- **Purpose:** Solaris/FEN-style debug formatter.
- **Important symbols/config:** `Debug(name string, mask int32)` and local mapping (`FILE_*`, `UNMOUNTED`, `MOUNTEDOVER`, etc.).
- **Dependencies:** `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`.
- **Integration role:** Human-readable event decoding for Solaris backend diagnostics.
- **Risks:** Signed `int32` masks and XOR-clearing logic need careful constant compatibility.
- **Study notes:** Formatting mirrors other debug files for consistent `FSNOTIFY_DEBUG` output shape.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/debug_windows.go`
- **Purpose:** Windows filesystem action debug formatter.
- **Important symbols/config:** `Debug(name string, mask uint32)` with `FILE_ACTION_*` mapping; `filepath.ToSlash(name)` normalization.
- **Dependencies:** `fmt`, `os`, `path/filepath`, `strings`, `time`, `golang.org/x/sys/windows`.
- **Integration role:** Decodes Windows change notifications and prints normalized paths in debug traces.
- **Risks:** Action constants are not pure bit flags in all APIs; bitmask-style matching may over/under-report in edge cases. Unknown actions appear as hex.
- **Study notes:** Path slash normalization improves cross-platform log readability.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/freebsd.go`
- **Purpose:** FreeBSD syscall shim parallel to Darwin/unix variants.
- **Important symbols/config:** Build tag `freebsd`; same exported internal vars/functions as Darwin, but `Mknod` casts `dev` to `uint64`.
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`.
- **Integration role:** Adapts FreeBSD-specific syscall signature differences to shared internal API.
- **Risks:** `int`→`uint64` cast for `dev` can hide negative/overflow issues if callers misuse values.
- **Study notes:** Key portability detail is `unix.Mknod` parameter type divergence.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/internal.go`
- **Purpose:** Package marker/documentation file for `internal`.
- **Important symbols/config:** Only package comment and declaration.
- **Dependencies:** None.
- **Integration role:** Declares intent (“helpers”) and anchors package docs.
- **Risks:** None functionally.
- **Study notes:** Useful as minimal top-level package descriptor in vendored tree.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/unix.go`
- **Purpose:** Generic non-Windows/non-Darwin/non-FreeBSD/non-Plan9 Unix shim.
- **Important symbols/config:** Build tag `!windows && !darwin && !freebsd && !plan9`; same API surface as Darwin.
- **Dependencies:** `syscall`, `golang.org/x/sys/unix`.
- **Integration role:** Default Unix backend helper abstraction for supported remaining Unix-like OSes.
- **Risks:** Same `maxfiles` initialization dependency; `Mknod` signature assumes OS-compatible `int dev`.
- **Study notes:** Acts as fallback implementation where no specialized file exists.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/unix2.go`
- **Purpose:** Cross-platform (non-Windows) utility helpers.
- **Important symbols/config:** Build tag `!windows`; `HasPrivilegesForSymlink() bool` always `true`; generic `IgnoringEINTR[T any]`.
- **Dependencies:** `syscall`.
- **Integration role:** Centralizes EINTR retry behavior and non-Windows symlink privilege assumption.
- **Risks:** Infinite retry is possible if a function repeatedly returns `EINTR` permanently. Symlink privilege hardcoded `true` may not reflect restrictive Unix environments.
- **Study notes:** `IgnoringEINTR` is a reusable reliability primitive motivated by historical Go signal/EINTR issues.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/fsnotify/fsnotify/internal/windows.go`
- **Purpose:** Windows-specific replacements for Unix helpers plus symlink privilege check.
- **Important symbols/config:** Build tag `windows`; dummy `ErrSyscallEACCES`/`ErrUnixEACCES`; `Maxfiles()` returns max `uint64`; `Mkfifo`/`Mknod` return unsupported errors; `HasPrivilegesForSymlink()` checks admin group membership/elevation.
- **Dependencies:** `errors`, `golang.org/x/sys/windows`.
- **Integration role:** Keeps shared call sites compilable on Windows by providing semantic stubs and privilege probing.
- **Risks:** Dummy EACCES errors are placeholders and not comparable to real Unix errno semantics. Symlink privilege logic may differ from newer Windows developer-mode policies.
- **Study notes:** This file is the key compatibility layer where unsupported Unix concepts are intentionally no-ops/errors.

