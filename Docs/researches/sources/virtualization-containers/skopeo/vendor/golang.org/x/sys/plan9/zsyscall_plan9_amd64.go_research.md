# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/zsyscall_plan9_amd64.go

Source group: `group-037627-558b1699e048`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/asm.s`
- **Purpose:** Declares `use` as a no-op assembly symbol used to keep pointers live across syscall boundaries.
- **Important symbols/config:** `TEXT ·use(SB),NOSPLIT,$0` and immediate `RET`; no stack growth.
- **Dependencies:** Referenced from Go (`syscall.go`) via `//go:noescape`.
- **Integration role:** GC/liveness helper for low-level code paths where compiler escape/liveness inference is insufficient.
- **Risks/study notes:** Minimal logic; correctness depends on call-site discipline (must be invoked where liveness matters).

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/asm_plan9_386.s`
- **Purpose:** 386 Plan 9 syscall entry shims.
- **Important symbols/config:** `Syscall`, `Syscall6`, `RawSyscall`, `RawSyscall6`, `seek`, `exit`; all `NOSPLIT`, all `JMP syscall·...`.
- **Dependencies:** Go stdlib `syscall` package provides real implementations.
- **Integration role:** Exposes package-local symbols while delegating actual ABI/system call mechanics to runtime-known stdlib entry points.
- **Risks/study notes:** Thin trampoline layer; ABI/signature drift with stdlib would break at runtime.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/asm_plan9_amd64.s`
- **Purpose:** amd64 variant of Plan 9 syscall trampolines.
- **Important symbols/config:** Same shim set as 386 with amd64 frame sizes.
- **Dependencies:** `syscall·*` targets in stdlib.
- **Integration role:** Architecture-specific linkage glue for package API to stdlib syscall backend.
- **Risks/study notes:** Same drift risk as 386; otherwise straightforward.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/asm_plan9_arm.s`
- **Purpose:** arm Plan 9 syscall trampolines.
- **Important symbols/config:** `Syscall`, `Syscall6`, `RawSyscall`, `RawSyscall6`, `seek`.
- **Dependencies:** stdlib `syscall`.
- **Integration role:** arm linkage glue for low-level calls.
- **Risks/study notes:** `seek` currently jumps to `syscall·exit(SB)` rather than `syscall·seek(SB)`, which looks inconsistent with 386/amd64 and is a high-risk correctness issue for `Seek`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/const_plan9.go`
- **Purpose:** Defines Plan 9 constants for open/mount/rfork modes and stat metadata bits.
- **Important symbols/config:** `O_*`, `RF*`, `QT*`, `DM*`, `STATMAX/ERRMAX/STATFIXLEN`, mount flags (`MREPL`, `MBEFORE`, etc.).
- **Dependencies:** Consumed by syscall wrappers and dir marshalling.
- **Integration role:** Canonical constant layer for platform-specific semantics.
- **Risks/study notes:** Must stay aligned with Plan 9 kernel/userland ABI; mismatches propagate widely.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/dir_plan9.go`
- **Purpose:** 9P `stat` message marshalling/unmarshalling (`Dir`, `Qid`).
- **Important symbols/config:** `ErrShortStat`, `ErrBadStat`, `ErrBadName`; `Dir.Null`; `Marshal`; `UnmarshalDir`; little-endian helpers `pbit*/gbit*`, `pstring/gstring`.
- **Dependencies:** Uses constants like `STATFIXLEN`; relies on exact Plan 9 stat binary layout.
- **Integration role:** Serialization boundary for `stat/wstat/fstat/fwstat` workflows.
- **Risks/study notes:** Buffer-length and format validation is manual; filename `/` rejection only for `Name`; malformed input defense is present but narrow.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/env_plan9.go`
- **Purpose:** Plan 9 environment API wrappers.
- **Important symbols/config:** `Getenv`, `Setenv`, `Clearenv`, `Environ`, `Unsetenv`.
- **Dependencies:** Direct passthrough to stdlib `syscall`.
- **Integration role:** Keeps `x/sys/plan9` API surface coherent without reimplementing env logic.
- **Risks/study notes:** Very low risk; behavior defined by underlying `syscall`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/errors_plan9.go`
- **Purpose:** Exposes expected error/flag constants for compatibility with `os`/portable callers.
- **Important symbols/config:** Invented `O_*`/`S_IF*` values; error vars from `syscall.NewError(...)` including synthetic `EACCES`, `EAFNOSUPPORT`, `EPLAN9`.
- **Dependencies:** stdlib `syscall`.
- **Integration role:** Bridges Plan 9-specific errors and Unix-like expectations from higher-level packages.
- **Risks/study notes:** “Invented” values are compatibility shims, not native kernel errno space; code assuming strict POSIX equivalence may misinterpret semantics.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/mkall.sh`
- **Purpose:** Build-generation driver for Plan 9 `z*` files (syscalls/sysnum/types/errors).
- **Important symbols/config:** Selects commands by `GOOS_GOARCH`; supports `-n` dry-run and `-syscalls` regeneration mode.
- **Dependencies:** `mksyscall.go`, `mksysnum_plan9.sh`, optional `mkerrors.sh`, `gofmt`, external Plan 9 headers (`/n/sources/...`).
- **Integration role:** Documents and orchestrates codegen pipeline for vendored syscall bindings.
- **Risks/study notes:** Not fully automated; relies on host paths/tools and contains placeholders (`mktypes="XXX"`), so reproducibility is environment-sensitive.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/mkerrors.sh`
- **Purpose:** Generates constant/error/signal tables by C-preprocessor introspection + `cgo -godefs`.
- **Important symbols/config:** Aggressive `awk` filters for wanted macros; emits typed const blocks and runtime-built error/signal string arrays.
- **Dependencies:** `gcc` (or `$CC`), shell tools (`awk/sed/grep/sort`), `go tool cgo`, `$GORUN`.
- **Integration role:** Source-of-truth generation for platform numeric constants and string tables.
- **Risks/study notes:** Highly toolchain/OS-dependent; filtering regex complexity risks accidental inclusion/exclusion drift.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/mksysnum_plan9.sh`
- **Purpose:** Converts Plan 9 `sys.h` `#define` syscall numbers into Go `SYS_*` consts.
- **Important symbols/config:** `sed` transform + `grep -v SYS__`; outputs generated-file header.
- **Dependencies:** Input header path argument (`sys.h`), POSIX shell utils.
- **Integration role:** Feeds syscall number map consumed by generated wrappers.
- **Risks/study notes:** Simple text transform assumes stable define format; formatting changes in header could silently drop symbols.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/pwd_plan9.go`
- **Purpose:** Working-directory helpers.
- **Important symbols/config:** `fixwd` (delegates `syscall.Fixwd`), `Getwd`, `Chdir`.
- **Dependencies:** stdlib `syscall`.
- **Integration role:** Centralizes cwd-fix behavior used before path-sensitive syscalls.
- **Risks/study notes:** Correctness depends on consistently calling wrappers that invoke `fixwd()`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/race.go`
- **Purpose:** Race-enabled hooks for Plan 9 builds with `-race`.
- **Important symbols/config:** Build tag `plan9 && race`; `raceenabled=true`; wrappers to `runtime.Race*`.
- **Dependencies:** `runtime`, `unsafe`.
- **Integration role:** Conditional instrumentation abstraction used by concurrent primitives in package.
- **Risks/study notes:** Build-tag gated; only valid when race runtime support exists.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/race0.go`
- **Purpose:** No-op race hooks when race detector is disabled.
- **Important symbols/config:** Build tag `plan9 && !race`; `raceenabled=false`.
- **Dependencies:** `unsafe` only.
- **Integration role:** Keeps callsites uniform without build-tag clutter elsewhere.
- **Risks/study notes:** Intended silent no-op behavior; very low complexity.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/str.go`
- **Purpose:** Tiny integer-to-string helper without pulling `fmt`.
- **Important symbols/config:** `itoa(int) string`, recursive negative handling, fixed buffer.
- **Dependencies:** None beyond basic language runtime.
- **Integration role:** Lightweight utility in low-level package to reduce dependency footprint.
- **Risks/study notes:** `-val` overflow edge on min-int is a theoretical portability caveat.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/syscall.go`
- **Purpose:** Core shared utilities/types for Plan 9 syscall layer.
- **Important symbols/config:** C-string conversion helpers, `_zero` sentinel pointer, `Timespec/Timeval` conversion methods, assembly-declared `use`.
- **Dependencies:** `bytes`, `strings`, `unsafe`; types implemented with generated/syscall files.
- **Integration role:** Common substrate used by generated wrappers and higher-level syscall helpers.
- **Risks/study notes:** `BytePtrToString` scans until NUL and may fault if pointer not NUL-terminated.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/syscall_plan9.go`
- **Purpose:** Main Plan 9 syscall API implementation plus `//sys` directives for codegen.
- **Important symbols/config:** syscall decls (`Syscall*`, `RawSyscall*`), wrappers (`Open/Create/Stat/...`), `Seek`, `Await`, `Unmount`, `Gettimeofday`, `NsecToTimeval`, `SocketDisableIPv6`, `Waitmsg`.
- **Dependencies:** Generated `zsyscall_*`, syscall numbers (`zsysnum_plan9.go`), assembly (`seek`, `exit`), stdlib `syscall`, `unsafe`.
- **Integration role:** High-level Plan 9 syscall facade used by consumers and by generated stubs.
- **Risks/study notes:** Manual parsing of await/readnum formats; `fixwd()` coupling is easy to bypass if calling raw generated stubs directly; contains architecture workaround in `nsec()` comment.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/zsyscall_plan9_386.go`
- **Purpose:** Generated 386 syscall stubs from `//sys` directives.
- **Important symbols/config:** Marshals Go args to `Syscall/Syscall6`; uses `_zero` for empty slices; checks `int32(r0)==-1` for errors.
- **Dependencies:** `Syscall` entry points, `BytePtrFromString`, syscall numbers.
- **Integration role:** Mechanical ABI bridge from typed Go API to raw trap calls.
- **Risks/study notes:** Regeneration required after `//sys` changes; manual edits must never be made.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/zsyscall_plan9_amd64.go`
- **Purpose:** Generated amd64 syscall stubs (same pattern as 386).
- **Important symbols/config:** Same function set and error convention.
- **Dependencies:** Same as 386 variant.
- **Integration role:** amd64-specific generated bridge layer.
- **Risks/study notes:** Consistency with `syscall_plan9.go` and syscall number table is critical.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/zsyscall_plan9_arm.go`
- **Purpose:** Generated arm syscall stubs.
- **Important symbols/config:** Same generated APIs and conversion logic.
- **Dependencies:** Same as other arches.
- **Integration role:** arm bridge from typed wrappers to trap layer.
- **Risks/study notes:** If arm assembly trampoline defects exist (notably `seek` shim), these wrappers inherit runtime breakage for affected calls.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/plan9/zsysnum_plan9.go`
- **Purpose:** Generated syscall number constants for Plan 9.
- **Important symbols/config:** `SYS_*` numeric IDs (e.g., `SYS_OPEN`, `SYS_PREAD`, `SYS_NSEC`).
- **Dependencies:** Generated by `mksysnum_plan9.sh` from Plan 9 `sys.h`.
- **Integration role:** Numeric contract used by all raw `Syscall/Syscall6` invocations.
- **Risks/study notes:** Kernel/header drift will break syscall dispatch silently if constants become stale.

