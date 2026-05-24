# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_dragonfly_amd64.go

Source group: `group-035036-83d80f7091bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_darwin_amd64.go`
- **Purpose:** Generated Darwin/amd64 syscall wrapper layer for `golang.org/x/sys/unix`; exposes Go functions that invoke libc/syscall entrypoints.
- **Important symbols/config:** `//go:build darwin && amd64`; `//go:cgo_import_dynamic` bindings to `/usr/lib/libSystem.B.dylib`; per-call `libc_*_trampoline_addr` vars; helpers `syscall_syscall*`, `syscall_rawSyscall*`, `BytePtrFromString`, `errnoErr`, `_zero`.
- **API surface highlights:** Broad coverage across process/user, fs/path, sockets, mmap/mprotect, kqueue/poll/select, xattr, Darwin-specific calls (`connectx`, `clonefile*`, `renamex_np`, `pthread_*chdir_np`).
- **Dependencies:** Assembly trampoline file (`zsyscall_darwin_amd64.s`), shared unix package types (`Stat_t`, `RawSockaddrAny`, `Timespec`, etc.), and libc symbols in `libSystem`.
- **Integration role:** Platform backend used by higher-level unix helpers and any vendored Podman test tooling that needs direct Darwin syscalls without hand-written per-call glue.
- **Risks:** Generated file (manual edits lost); pointer/length correctness is critical (`unsafe.Pointer` + slice-to-pointer conversion); ABI/name mismatch with trampoline symbols breaks runtime linkage; amd64 uses `*64` stat-family libc names (`fstat64`, `stat64`, etc.) that differ from arm64.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_darwin_amd64.s`
- **Purpose:** Generated amd64 Go assembly trampoline table for Darwin libc entrypoints.
- **Important symbols/config:** `// go run mkasm.go darwin amd64`; `TEXT libc_*_trampoline<>(SB)` with `JMP libc_*(SB)`; exported `·libc_*_trampoline_addr` via `GLOBL` + `DATA`.
- **Dependencies:** `textflag.h`; symbol names imported dynamically in the Go file via `//go:cgo_import_dynamic`.
- **Integration role:** Supplies stable function-address symbols consumed by Go wrappers; this is the indirection layer enabling dynamic libc calls from Go syscall helpers.
- **Risks:** Any naming drift between `.s` symbol labels and `.go` `libc_*_trampoline_addr` vars causes link/runtime failure; architecture-specific file must stay paired with amd64 wrapper generation.
- **Study notes:** Pattern is mechanical and repetitive; when debugging missing symbol issues, verify triplet alignment: trampoline name, exported addr variable, and `cgo_import_dynamic` target.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_darwin_arm64.go`
- **Purpose:** Generated Darwin/arm64 syscall wrapper layer, parallel to amd64 but targeting Apple Silicon ABI/symbol set.
- **Important symbols/config:** `//go:build darwin && arm64`; same dynamic-import/trampoline pattern (`libc_*_trampoline_addr`, `//go:cgo_import_dynamic`, `errnoErr`, `BytePtrFromString`, `_zero`).
- **Notable differences vs amd64 file:** stat-family bindings use unsuffixed libc names (`fstat`, `stat`, `lstat`, `fstatat`, `statfs`, `getfsstat`) rather than `*64` variants.
- **Dependencies:** `zsyscall_darwin_arm64.s` trampoline definitions, unix package shared structs/types, and `libSystem.B.dylib`.
- **Integration role:** Arm64-specific backend ensuring same Go-level unix API works on Darwin ARM machines.
- **Risks:** Same generated/unsafe-pointer risks as amd64; cross-arch assumptions are dangerous because libc symbol names and some call plumbing differ even when Go function signatures look identical.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_darwin_arm64.s`
- **Purpose:** Generated arm64 Go assembly trampoline table for Darwin libc calls.
- **Important symbols/config:** Built by `mkasm.go darwin arm64`; each trampoline does a direct `JMP libc_*`; exports corresponding `·libc_*_trampoline_addr`.
- **Dependencies:** `textflag.h`; Go wrapper file imports matching libc symbols dynamically.
- **Integration role:** Address-export bridge between arm64 Go wrappers and dynamically linked libc functions.
- **Risks:** Requires exact symbol parity with `zsyscall_darwin_arm64.go`; mismatched additions/removals can silently break specific syscall wrappers.
- **Study notes:** Compare with amd64 `.s` mainly for symbol set drift; structure is otherwise intentionally identical.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_dragonfly_amd64.go`
- **Purpose:** Generated DragonFly BSD amd64 syscall wrappers using direct kernel syscall numbers (`SYS_*`), not Darwin-style libc trampolines.
- **Important symbols/config:** `//go:build dragonfly && amd64`; generation command includes `-dragonfly`; uses `Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`, `RawSyscall6`; converts string args via `BytePtrFromString`; maps errno via `errnoErr`.
- **API surface highlights:** Core fs/process/net/memory calls plus DragonFly-specific variants such as `extpread/extpwrite`, `pipe2`, `accept4`, `Setresuid/Setresgid`, `Getdents/Getdirentries`, `Mknodat`.
- **Dependencies:** `SYS_*` constants and unix structs/types from same package; no `libSystem`/cgo trampoline dependency.
- **Integration role:** Native DragonFly backend for the same high-level unix package API used by vendored tooling.
- **Risks:** Direct syscall-number coupling means kernel/ABI mismatches are high impact; 64-bit argument placement is subtle (`Seek`, `Truncate`, `Ftruncate`, `mmap` via `Syscall9`); generated code should be source-of-truth from templates, not edited directly.
- **Study notes:** Useful contrast to Darwin files: Darwin path is libc trampoline + dynamic symbol import, DragonFly path is direct `SYS_*` dispatch.

