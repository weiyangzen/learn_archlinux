# Research: sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/debug_dragonfly.go

Source group: `group-033314-31f71eab47dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/darwin.go`
- Purpose: Darwin-specific portability helpers for fsnotify internals (error aliases, FD limit setup, FIFO/node wrappers).
- Important symbols/configuration: `SetRlimit()`, `maxfiles`, `Maxfiles()`, `ErrSyscallEACCES`, `ErrUnixEACCES`, `Mkfifo`, `Mknod`; build tag `//go:build darwin`.
- Dependencies: `syscall`, `golang.org/x/sys/unix`; Darwin sysctls `kern.maxfiles` and `kern.maxfilesperproc`.
- Integration role: Supplies OS-specific behavior expected by higher fsnotify code through a common `internal` API.
- Risks: `Setrlimit` errors are ignored; global `maxfiles` is mutable package state; relies on legacy syscall APIs.
- Study notes: Darwin path is stricter than generic Unix by clamping `maxfiles` using sysctl ceilings.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/debug_darwin.go`
- Purpose: Darwin event-flag name table for debug decoding.
- Important symbols/configuration: `var names []struct{ n string; m uint32 }` mapping many `NOTE_*` constants.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Consumed by `debug_kqueue.go` `Debug()` to print human-readable fflags.
- Risks: Constant availability can differ by arch/OS version (`NOTE_PCTRLMASK` intentionally commented).
- Study notes: This file is data-only; decoding logic lives elsewhere.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/debug_dragonfly.go`
- Purpose: DragonFlyBSD kqueue NOTE flag name table for debug output.
- Important symbols/configuration: `names` list of supported `NOTE_*` bits.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Shared decoding input for kqueue debug printer.
- Risks: Drift if upstream kernel adds/removes flags.
- Study notes: Similar structure across BSD variants, but per-OS constant set differs.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/debug_freebsd.go`
- Purpose: FreeBSD NOTE flag name table for debug decoding.
- Important symbols/configuration: Includes FreeBSD-specific bits like `NOTE_OPEN`, `NOTE_CLOSE`, `NOTE_FILE_POLL`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Used by common kqueue debug formatter.
- Risks: Incorrect/partial mappings degrade observability, not watcher correctness.
- Study notes: Richer than some BSD peers due to extra FreeBSD notes.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/debug_kqueue.go`
- Purpose: Generic debug formatter for kqueue-based platforms.
- Important symbols/configuration: `Debug(name string, kevent *unix.Kevent_t)`; build tag `freebsd || openbsd || netbsd || dragonfly || darwin`.
- Dependencies: `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`, plus per-OS `names` table.
- Integration role: Converts bitmasks to textual flags and emits `FSNOTIFY_DEBUG` lines to stderr.
- Risks: `unknown ^= n.m` assumes non-overlapping mask bits; output format is stable-text dependent for tooling.
- Study notes: Unknown bits are preserved and printed in hex, useful for kernel/version mismatches.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/debug_linux.go`
- Purpose: Linux inotify debug formatter.
- Important symbols/configuration: `Debug(name string, mask, cookie uint32)` with local `IN_*` name table.
- Dependencies: `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`.
- Integration role: Human-readable logging for inotify events, including move `cookie`.
- Risks: Local table must track kernel constants used by watcher path; formatting is ad hoc (no structured log).
- Study notes: `cookie` is conditionally shown, making move correlation easier in diagnostics.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/debug_netbsd.go`
- Purpose: NetBSD NOTE flag table for kqueue debug printing.
- Important symbols/configuration: `names` mapping selected `NOTE_*` constants.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Input to shared kqueue `Debug()` bit-decoder.
- Risks: Missing constants reduce debug completeness.
- Study notes: Smaller set than FreeBSD/Darwin, reflecting platform API surface.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/debug_openbsd.go`
- Purpose: OpenBSD NOTE flag table for kqueue debug output.
- Important symbols/configuration: Includes `NOTE_EOF`, `NOTE_TRUNCATE`; comments out `NOTE_CHANGE` due to arch inconsistency.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Powers readable event traces via shared kqueue formatter.
- Risks: Arch-conditional constants can break builds if not guarded as shown.
- Study notes: Inline comment documents portability hazard across OpenBSD targets.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/debug_solaris.go`
- Purpose: Solaris event-mask debug formatter.
- Important symbols/configuration: `Debug(name string, mask int32)` with `FILE_*`, `UNMOUNTED`, `MOUNTEDOVER` mapping.
- Dependencies: `fmt`, `os`, `strings`, `time`, `golang.org/x/sys/unix`.
- Integration role: Debug visibility for Solaris backend event stream.
- Risks: Like other debug paths, unknown/misaligned masks only visible via stderr text.
- Study notes: Uses signed `int32` mask type, unlike Linux/Windows uint32.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/debug_windows.go`
- Purpose: Windows action-code debug formatter.
- Important symbols/configuration: `Debug(name string, mask uint32)` mapping `FILE_ACTION_*`; normalizes path with `filepath.ToSlash`.
- Dependencies: `fmt`, `os`, `path/filepath`, `strings`, `time`, `golang.org/x/sys/windows`.
- Integration role: Converts Windows change notifications into readable debug lines.
- Risks: Treats action constants as bitmask-style decode even though actions are typically discrete codes.
- Study notes: Slash normalization helps cross-platform log readability.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/freebsd.go`
- Purpose: FreeBSD-specific implementation of shared internal OS hooks.
- Important symbols/configuration: `SetRlimit`, `maxfiles`, `Mknod` casts `dev` to `uint64`; build tag `freebsd`.
- Dependencies: `syscall`, `golang.org/x/sys/unix`.
- Integration role: Uniform API for watcher setup and special-file operations on FreeBSD.
- Risks: Silent `Setrlimit` failure handling; global mutable `maxfiles`.
- Study notes: FreeBSD path mirrors generic Unix, unlike Darwin’s extra sysctl clamp.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/internal.go`
- Purpose: Package marker and minimal doc for `internal` helpers.
- Important symbols/configuration: Package comment only.
- Dependencies: None.
- Integration role: Establishes package identity and documentation entry point.
- Risks: None functionally.
- Study notes: Indicates this directory is utility glue, not backend core logic itself.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/unix.go`
- Purpose: Generic Unix (non-Windows, non-Darwin, non-FreeBSD, non-Plan9) helper implementation.
- Important symbols/configuration: Build tag filter; provides `SetRlimit`, `Maxfiles`, `Mkfifo`, `Mknod`, and EACCES aliases.
- Dependencies: `syscall`, `golang.org/x/sys/unix`.
- Integration role: Default backend support layer for remaining Unix-like targets.
- Risks: Broad build-tag catch-all may include OSes with subtle syscall differences.
- Study notes: Same shape as FreeBSD file, enabling compile-time OS swapping with identical call sites.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/unix2.go`
- Purpose: Non-Windows symlink privilege check stub.
- Important symbols/configuration: `HasPrivilegesForSymlink() bool { return true }`; build tag `!windows`.
- Dependencies: None.
- Integration role: Cross-platform API compatibility with Windows-specific privilege logic.
- Risks: Assumes symlink capability universally on non-Windows, which may not hold in constrained environments.
- Study notes: This is a policy simplification, not a real capability probe.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/fsnotify/fsnotify/internal/windows.go`
- Purpose: Windows-specific internal hooks and privilege probe.
- Important symbols/configuration: Dummy EACCES errors; `SetRlimit` no-op; `Maxfiles` returns `^uint64(0)`; FIFO/Mknod unsupported; `HasPrivilegesForSymlink()` checks admin SID membership or elevated token.
- Dependencies: `errors`, `golang.org/x/sys/windows`.
- Integration role: Keeps shared internal API buildable on Windows while providing meaningful symlink-permission detection.
- Risks: Dummy EACCES placeholders can hide semantic differences; symlink privilege logic tied to admin/elevation model (may not reflect all Windows policy modes).
- Study notes: Strong example of API-shape preservation via platform stubs plus targeted real check where needed.

