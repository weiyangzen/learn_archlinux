# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_dragonfly_amd64.go

Source group: `group-028120-6749034a1788`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_darwin_amd64.go`
- **Purpose:** Generated Darwin/amd64 syscall wrapper layer for `golang.org/x/sys/unix`, exposing Go functions that call libc entry points.
- **Important symbols/configuration:** `//go:build darwin && amd64`; many wrappers (`Open`, `Fstat`, `Kqueue`, `ioctl`, etc.); `libc_*_trampoline_addr` vars; `//go:cgo_import_dynamic ... "/usr/lib/libSystem.B.dylib"`.
- **Dependencies:** `syscall`, `unsafe`, package helpers (`errnoErr`, `BytePtrFromString`, `_zero`, `syscall_syscall*`/`syscall_rawSyscall*`), package types (`Stat_t`, `Rusage`, `Timespec`, `RawSockaddrAny`, etc.).
- **Integration role:** OS/arch-specific backend used by higher-level `unix` APIs in vendored Buildah dependencies.
- **Risks:** Generated file (manual edits will be lost); heavy `unsafe.Pointer` use; string-to-C conversion failures; ABI/name coupling to Darwin libc symbols; mixed raw vs non-raw syscall paths can have subtle behavior differences.
- **Study notes:** amd64 uses libc symbols like `fstat64/fstatat64/stat64/statfs64`; zero-length slices are mapped to `_zero` to avoid invalid `&slice[0]`; error handling is standardized via `errnoErr`.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_darwin_amd64.s`
- **Purpose:** Generated trampoline assembly for Darwin/amd64 that bridges Go-callable symbols to libc symbols.
- **Important symbols/configuration:** `TEXT libc_*_trampoline<>(SB)` with `JMP libc_*(SB)`; exported pointer storage via `GLOBL ·libc_*_trampoline_addr` + `DATA`.
- **Dependencies:** Go assembler (`textflag.h`), external libc symbol resolution at link/load time, paired Go file variables/import directives.
- **Integration role:** Provides concrete function addresses consumed by `zsyscall_darwin_amd64.go` wrappers.
- **Risks:** Must stay in lockstep with generated Go wrappers and libc symbol set; symbol drift breaks runtime calls.
- **Study notes:** Contains mechanical one-to-one trampoline definitions; includes symbols (for example `fdopendir`) that may be used from other generated Go files.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_darwin_arm64.go`
- **Purpose:** Generated Darwin/arm64 syscall wrapper layer equivalent to amd64 version.
- **Important symbols/configuration:** `//go:build darwin && arm64`; same wrapper pattern and `cgo_import_dynamic` to `/usr/lib/libSystem.B.dylib`.
- **Dependencies:** Same helper/runtime dependencies as amd64 variant (`errnoErr`, `BytePtrFromString`, `_zero`, syscall helper stubs, `unsafe`).
- **Integration role:** Apple Silicon backend for `unix` package APIs.
- **Risks:** Same generated/unsafe/ABI-coupling risks; architecture-specific symbol names must match arm64 libc exports.
- **Study notes:** Compared with amd64, several libc names are unsuffixed (`fstat`, `stat`, `statfs`, etc.) rather than `*64`; behavior surface is otherwise largely parallel.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_darwin_arm64.s`
- **Purpose:** Generated trampoline assembly for Darwin/arm64, analogous to the amd64 `.s` file.
- **Important symbols/configuration:** Repeated `TEXT/JMP` trampolines and `GLOBL/DATA` trampoline address exports for each libc function.
- **Dependencies:** Go assembler/linker symbol plumbing, Darwin libc symbol availability, matching Go wrapper declarations.
- **Integration role:** Supplies callable addresses for arm64 Go wrappers in `zsyscall_darwin_arm64.go`.
- **Risks:** Wrapper/trampoline mismatch or libc symbol changes cause link/runtime failures.
- **Study notes:** Pure glue code; correctness is structural consistency, not algorithmic logic.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_dragonfly_amd64.go`
- **Purpose:** Generated DragonFly BSD/amd64 syscall wrappers using direct syscall numbers (no libc trampoline indirection).
- **Important symbols/configuration:** `//go:build dragonfly && amd64`; calls `Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`, `RawSyscall6`; `SYS_*` constants (`SYS_OPEN`, `SYS_KQUEUE`, etc.).
- **Dependencies:** Package syscall shims + syscall-number constants, `unsafe`, `BytePtrFromString`, `errnoErr`, OS-specific types.
- **Integration role:** DragonFly backend for the same `unix` API surface; selected via build tags in multi-OS vendor tree.
- **Risks:** Tight coupling to kernel syscall numbers/ABI; many pointer/length conversions; some wrappers have non-obvious calling conventions (`Seek`, `mmap`, `pipe`/`pipe2` return registers).
- **Study notes:** Includes DragonFly-specific coverage not shown in Darwin files (`accept4`, `pipe2`, `extpread/extpwrite`, `Getdents`, `Setresuid/Setresgid`); uses `_zero` sentinel pattern similarly for empty slices.

