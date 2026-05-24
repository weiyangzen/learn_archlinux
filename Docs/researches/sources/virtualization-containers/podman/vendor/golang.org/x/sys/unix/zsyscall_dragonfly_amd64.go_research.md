# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_dragonfly_amd64.go

Source group: `group-035859-a8c822db483c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_darwin_amd64.go`
- **Purpose**: Generated Go syscall wrappers for `darwin && amd64` in `x/sys/unix`; exposes many low-level Unix APIs through Go functions.
- **Important symbols/config**:
  - Build tag: `//go:build darwin && amd64`
  - Generated marker + generator command (`mksyscall.go`)
  - Per-call `libc_*_trampoline_addr` globals and `//go:cgo_import_dynamic ... "/usr/lib/libSystem.B.dylib"`
  - Wrapper patterns: `syscall_syscall*`, `syscall_rawSyscall*`, `errnoErr`, `BytePtrFromString`, `_zero`
- **Dependencies**: Go `syscall`, `unsafe`, package-local syscall shims/types (`Timespec`, `Stat_t`, `Rusage`, `Iovec`, etc.), Darwin libc symbols.
- **Integration role**: OS/arch backend used by higher-level `unix` package APIs that Podman transitively depends on; this is the Darwin/amd64 implementation path selected at compile time.
- **Risks**:
  - Editing generated file causes regen drift/conflicts.
  - Heavy `unsafe.Pointer` use and manual slice-pointer fallback are ABI-sensitive.
  - Some APIs are legacy/sensitive (`readdir_r`, privilege-changing calls).
  - Darwin-specific symbol naming (`fstat64`, `stat64`, `statfs64`) differs from other targets.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_darwin_amd64.s`
- **Purpose**: Generated assembly trampolines for Darwin/amd64 that bridge Go wrapper calls to dynamically imported libc symbols.
- **Important symbols/config**:
  - Generated via `mkasm.go darwin amd64`
  - Repeated pattern: `TEXT libc_*_trampoline<>(SB) ... JMP libc_*(SB)` + `GLOBL`/`DATA` publishing `·libc_*_trampoline_addr`
- **Dependencies**: Go assembler, `textflag.h`, dynamic symbols imported in corresponding `.go` file.
- **Integration role**: Supplies concrete function-entry addresses consumed by `zsyscall_darwin_amd64.go` wrappers.
- **Risks**:
  - Must stay in lockstep with `.go` declarations of `libc_*_trampoline_addr`.
  - Any missing/mismatched trampoline breaks link/runtime syscall path.
- **Study notes**: This file is mostly mechanical glue; behavior lives in libc + Go wrapper error handling.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_darwin_arm64.go`
- **Purpose**: Same syscall wrapper layer as amd64 file, but for `darwin && arm64`.
- **Important symbols/config**:
  - Build tag: `//go:build darwin && arm64`
  - Same generated wrapper idioms (`errnoErr`, `BytePtrFromString`, `_zero`, `syscall_syscall*`)
  - Arch/ABI-specific libc symbol set differences (e.g., `fstat`/`stat`/`statfs` instead of `fstat64`/`stat64`/`statfs64`)
- **Dependencies**: Same as Darwin/amd64 path, but bound to arm64 build target and matching trampolines.
- **Integration role**: Darwin Apple Silicon backend selected by Go build constraints.
- **Risks**:
  - Subtle divergence from amd64 names can cause portability bugs if callers assume same underlying symbol variants.
  - Same generated/unsafe/ABI concerns as amd64.
- **Study notes**: Compare side-by-side with amd64 file to identify only meaningful platform deltas (mostly symbol naming and target binding).

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_darwin_arm64.s`
- **Purpose**: Darwin/arm64 assembly trampoline table mapping `libc_*_trampoline_addr` to libc entry jumps.
- **Important symbols/config**:
  - Generated via `mkasm.go darwin arm64`
  - Same `TEXT/JMP` + `GLOBL/DATA` publication pattern as amd64 assembly file
- **Dependencies**: Go assembler + symbol imports from paired arm64 `.go` wrapper file.
- **Integration role**: Provides addressable trampoline symbols required by arm64 syscall wrapper calls.
- **Risks**:
  - Any divergence from corresponding `.go` extern/address declarations causes broken syscall dispatch.
- **Study notes**: Treat as generated linkage metadata; not a hand-edit target.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_dragonfly_amd64.go`
- **Purpose**: Generated syscall wrappers for `dragonfly && amd64`, using direct kernel syscall numbers rather than Darwin-style dynamic libc trampolines.
- **Important symbols/config**:
  - Build tag: `//go:build dragonfly && amd64`
  - Uses `Syscall/RawSyscall/Syscall6/Syscall9` with `SYS_*` constants (`SYS_OPEN`, `SYS_KEVENT`, etc.)
  - Same wrapper helpers (`errnoErr`, `BytePtrFromString`, `_zero`)
  - Includes DragonFly-specific coverage (e.g., `accept4`, `extpread/extpwrite`, `pipe2`, `Setresuid/Setresgid`)
- **Dependencies**: Go `syscall`, `unsafe`, DragonFly syscall number constants/types defined in package `unix`.
- **Integration role**: DragonFly OS backend for vendored `x/sys/unix`; compile-time-selected alternative to Darwin/Linux backends.
- **Risks**:
  - Kernel syscall ABI/number assumptions are strict; wrong constants break semantics hard.
  - 64-bit argument placement patterns (`lseek`, `truncate`, `mmap`) are architecture-sensitive.
  - Same generated-file maintenance constraints apply.
- **Study notes**: Key contrast with Darwin files is syscall dispatch model: direct `SYS_*` invocations vs libc trampoline indirection.

