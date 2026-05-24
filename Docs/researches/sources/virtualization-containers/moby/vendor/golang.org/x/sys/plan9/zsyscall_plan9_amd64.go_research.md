# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/zsyscall_plan9_amd64.go

Source group: `group-034297-5dc22a2e0c8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/asm.s`
- **Purpose:** Defines `use` as a no-op assembly symbol used to keep pointers live across syscall boundaries (`//go:noescape` declaration in Go).
- **Important symbols/config:** `TEXT ·use(SB),NOSPLIT,$0` + `RET`.
- **Dependencies:** Go assembler ABI (`textflag.h`), referenced from `syscall.go`.
- **Integration role:** GC/liveness helper for low-level wrappers that must prevent premature pointer collection.
- **Risks:** Minimal runtime risk; if removed, subtle pointer-liveness bugs could appear in unsafe/syscall paths.
- **Study notes:** Tiny but semantically important for compiler escape/liveness behavior.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/asm_plan9_386.s`
- **Purpose:** 386 Plan 9 syscall trampolines forwarding to `syscall` package implementations.
- **Important symbols/config:** `Syscall`, `Syscall6`, `RawSyscall`, `RawSyscall6`, `seek`, `exit`; all `NOSPLIT` and `JMP syscall·...`.
- **Dependencies:** Go runtime/syscall ABI and symbol names in stdlib `syscall`.
- **Integration role:** Connects x/sys/plan9 API signatures to architecture-specific kernel entry logic in stdlib.
- **Risks:** Tight coupling to exact syscall symbol names/stack signatures; ABI drift would break silently at runtime.
- **Study notes:** Pure jump shims; no logic here.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/asm_plan9_amd64.s`
- **Purpose:** amd64 equivalent of syscall trampoline layer.
- **Important symbols/config:** Same symbol set as 386, with amd64 frame arg sizes (`$0-64`, `$0-88`, etc.).
- **Dependencies:** stdlib `syscall` Plan 9 amd64 implementations.
- **Integration role:** Arch bridge between public x/sys API and stdlib syscall internals.
- **Risks:** Same ABI/signature coupling risk as 386 shims.
- **Study notes:** Mirrors 386 file with widened argument slots.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/asm_plan9_arm.s`
- **Purpose:** arm Plan 9 syscall trampoline layer.
- **Important symbols/config:** `Syscall*`, `RawSyscall*`, `seek`.
- **Dependencies:** stdlib `syscall` symbols.
- **Integration role:** Arm syscall forwarding.
- **Risks:** `seek` currently jumps to `syscall·exit(SB)` (not `syscall·seek(SB)` as in 386/amd64). This is a high-severity correctness hazard if exercised.
- **Study notes:** Compare against other arch files and upstream history; likely typo or stale vendored defect.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/const_plan9.go`
- **Purpose:** Defines Plan 9 constants (open flags, rfork flags, Qid/Dir mode bits, stat bounds, mount flags).
- **Important symbols/config:** `O_*`, `RF*`, `QT*`, `DM*`, `STATMAX/ERRMAX/STATFIXLEN`, `M*`.
- **Dependencies:** Used by syscall wrappers and Dir marshalling code.
- **Integration role:** Shared semantic constants for Plan 9 file/process/mount operations.
- **Risks:** Constant mismatch with kernel expectations would cause behavioral bugs across many APIs.
- **Study notes:** `STATFIXLEN` aligns with directory stat wire format logic in `dir_plan9.go`.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/dir_plan9.go`
- **Purpose:** 9P directory stat wire-format encode/decode (`intro(5)` style).
- **Important symbols/config:** `Qid`, `Dir`, `Null()`, `Marshal`, `UnmarshalDir`, helpers `pbit*`, `gbit*`, `pstring`, `gstring`; errors `ErrShortStat`, `ErrBadStat`, `ErrBadName`.
- **Dependencies:** `STATFIXLEN` and other constants; only stdlib `errors`.
- **Integration role:** Core serialization boundary for `Stat/Wstat/Fstat/Fwstat` workflows.
- **Risks:** Manual byte slicing with no bounds checks in helpers assumes validated lengths; callers must ensure buffer sizing and valid stat payloads.
- **Study notes:** `Marshal` forbids `/` in `Name`; `Null` sets sentinel all-ones fields for partial `Wstat`.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/env_plan9.go`
- **Purpose:** Environment-variable wrappers.
- **Important symbols/config:** `Getenv`, `Setenv`, `Clearenv`, `Environ`, `Unsetenv`.
- **Dependencies:** Direct stdlib `syscall` delegation.
- **Integration role:** Keeps x/sys/plan9 API parity while reusing runtime-backed env handling.
- **Risks:** Very low; behavior wholly inherited from stdlib syscall.
- **Study notes:** No extra validation or translation layer.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/errors_plan9.go`
- **Purpose:** Exposes errno-like variables and compatibility constants expected by higher-level Go packages.
- **Important symbols/config:** invented open/file-type constants (`O_CREAT`, `S_IF*`), vars like `EINVAL`, `ENOENT`, plus synthetic `EACCES`, `EAFNOSUPPORT`.
- **Dependencies:** `syscall.NewError`.
- **Integration role:** Normalizes Plan 9 error surface to what `os`/`net`-adjacent code expects.
- **Risks:** Invented mappings may not correspond to native Plan 9 kernel semantics; can hide portability differences.
- **Study notes:** Distinguish true Plan 9 strings vs compatibility-only errors.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/mkall.sh`
- **Purpose:** Documentation-style generator driver for Plan 9 `z*` files.
- **Important symbols/config:** selects per `GOOS_GOARCH`; emits commands for `mksyscall`, `mksysnum_plan9.sh`; `-n` dry-run mode; `-syscalls` regen path.
- **Dependencies:** shell tools, `go run mksyscall.go`, `gofmt`, Plan 9 syscall header path.
- **Integration role:** Maintainer workflow for regenerating vendored generated syscall/sysnum sources.
- **Risks:** Hardcoded Plan 9 source paths and placeholder `mktypes="XXX"` reduce reproducibility.
- **Study notes:** Script primarily prints commands; execution is intentionally manual/documentary.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/mkerrors.sh`
- **Purpose:** Generator for constants/error/signal tables via C preprocessor + `cgo -godefs` + helper C program.
- **Important symbols/config:** heavy `awk` filters for symbol selection; emits `const` blocks and `errors/signals` string tables.
- **Dependencies:** `gcc`/`CC`, `awk`, `sort`, `grep`, `go tool cgo`, `GORUN`.
- **Integration role:** Build-time source of platform constant maps where used (though Plan 9 path in `mkall.sh` disables it).
- **Risks:** Toolchain/environment sensitive; regex filters are complex and fragile across libc/platform variants.
- **Study notes:** Good reference for how x/sys derives portable constant snapshots.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/mksysnum_plan9.sh`
- **Purpose:** Converts Plan 9 `sys.h` defines into Go `SYS_*` constants.
- **Important symbols/config:** `sed` transform from `#define NAME NUM` to `SYS_NAME=NUM`, filtering `SYS__`.
- **Dependencies:** input header path, `sed`, `grep`.
- **Integration role:** Feeds `zsysnum_plan9.go` generation.
- **Risks:** Assumes numeric macro style and header formatting; nonconforming lines are skipped.
- **Study notes:** Minimal generator, easy to audit.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/pwd_plan9.go`
- **Purpose:** Working-directory helpers.
- **Important symbols/config:** `fixwd`, `Getwd`, `Chdir`; `fixwd` delegates to `syscall.Fixwd`.
- **Dependencies:** stdlib `syscall`.
- **Integration role:** Called by path-sensitive syscalls before kernel invocation (`Open/Create/Stat/...`).
- **Risks:** If `fixwd` behavior changes upstream, relative-path behavior here changes implicitly.
- **Study notes:** Wrapper is thin but central to pathname correctness.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/race.go`
- **Purpose:** Race-enabled instrumentation hooks for plan9 builds with `-race`.
- **Important symbols/config:** build tag `plan9 && race`, `raceenabled = true`, wrappers to `runtime.Race*`.
- **Dependencies:** `runtime` race APIs, `unsafe`.
- **Integration role:** Conditional synchronization/read/write range annotations.
- **Risks:** Must stay in sync with runtime race API availability/signatures.
- **Study notes:** Complements no-op fallback in `race0.go`.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/race0.go`
- **Purpose:** Non-race build stubs.
- **Important symbols/config:** build tag `plan9 && !race`, `raceenabled = false`, empty hook funcs.
- **Dependencies:** only `unsafe` type for signatures.
- **Integration role:** Keeps callsites uniform without build-flag conditionals.
- **Risks:** None beyond potential missed race diagnostics when race build unavailable.
- **Study notes:** Standard x/sys dual-file race pattern.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/str.go`
- **Purpose:** Local integer-to-string conversion without `fmt` dependency.
- **Important symbols/config:** `itoa(int) string`, recursive negative handling.
- **Dependencies:** none beyond language builtins.
- **Integration role:** lightweight internal formatting helper (typically for error/path text paths).
- **Risks:** Potential overflow edge on most-negative int during `-val` in two’s-complement.
- **Study notes:** Simplicity chosen to avoid dependency layering.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/syscall.go`
- **Purpose:** Core utility layer and shared types for Plan 9 syscall package.
- **Important symbols/config:** byte/string conversion helpers, `_zero` sentinel pointer, `Timespec/Timeval` conversion methods, `use` declaration.
- **Dependencies:** `bytes`, `strings`, `unsafe`; assembly `use`.
- **Integration role:** Foundation primitives used by generated syscall stubs and higher wrappers.
- **Risks:** `BytePtrToString` scans until NUL via unsafe pointer arithmetic; non-terminated memory can crash.
- **Study notes:** `_zero` is critical for safe empty-slice pointer passing in generated code.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/syscall_plan9.go`
- **Purpose:** Main handwritten Plan 9 syscall wrappers, adapters, and higher-level convenience functions; also input for `mksyscall` via `//sys`.
- **Important symbols/config:** raw declarations `Syscall*`; wrappers `Open/Create/Stat/...`; `Await` parser; `Seek` wrapper around assembly `seek`; `Unmount`, `Mkdir`, `Getpid/Getppid`, time helpers, `SocketDisableIPv6`.
- **Dependencies:** generated stubs (`zsyscall_*`), syscall numbers (`zsysnum_plan9.go`), stdlib `syscall`, `unsafe`, `bytes`.
- **Integration role:** Central behavior and policy layer above raw syscall entry points.
- **Risks:** string parsing in `Await` and proc-file parsing in `readnum` are format-sensitive; many wrappers depend on correct assembly trampolines (notably arm `seek` risk).
- **Study notes:** `//sys` lines define generation contract; manual edits must preserve these signatures.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/zsyscall_plan9_386.go`
- **Purpose:** Auto-generated syscall stubs for plan9/386.
- **Important symbols/config:** wrappers for `fd2path`, `pipe`, `await`, FS ops, fd ops, `Pread/Pwrite` with split 64-bit offset args.
- **Dependencies:** `Syscall/Syscall6`, `SYS_*` constants, `_zero`, conversion helpers.
- **Integration role:** Mechanically bridges Go calls to raw trap numbers.
- **Risks:** Regeneration drift if handwritten `//sys` signatures change without updating generated file.
- **Study notes:** Empty slices map to `_zero` pointer to avoid invalid `&slice[0]`.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/zsyscall_plan9_amd64.go`
- **Purpose:** Auto-generated syscall stubs for plan9/amd64.
- **Important symbols/config:** Same function set/pattern as 386 version.
- **Dependencies:** same as 386 generated stub.
- **Integration role:** Architecture-specific generated syscall glue.
- **Risks:** Same generation/ABI consistency risk.
- **Study notes:** Despite amd64, still uses 32-bit split pattern for `offset` in `Pread/Pwrite` due Plan 9 syscall ABI contract.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/zsyscall_plan9_arm.go`
- **Purpose:** Auto-generated syscall stubs for plan9/arm.
- **Important symbols/config:** Same syscall wrapper inventory and error mapping pattern.
- **Dependencies:** same generated framework.
- **Integration role:** Arm syscall glue generated from shared `//sys` declarations.
- **Risks:** Works only if assembly symbols and `SYS_*` map are correct (arm `seek` trampoline issue remains outside generated file).
- **Study notes:** Generated consistency makes cross-arch diffing useful for anomaly detection.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/plan9/zsysnum_plan9.go`
- **Purpose:** Generated numeric syscall identifiers (`SYS_*`).
- **Important symbols/config:** constants like `SYS_OPEN`, `SYS_PREAD`, `SYS_NSEC`, etc.
- **Dependencies:** generated from Plan 9 `sys.h` via `mksysnum_plan9.sh`.
- **Integration role:** Source of trap numbers used by all raw syscall invocations and generated stubs.
- **Risks:** Mismatch with target kernel header version causes wrong trap dispatch.
- **Study notes:** Header path comment indicates provenance; regenerate when kernel syscall table changes.

