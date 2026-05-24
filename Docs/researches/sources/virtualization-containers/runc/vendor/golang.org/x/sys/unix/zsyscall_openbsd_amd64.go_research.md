# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_openbsd_amd64.go

Source group: `group-037159-a0ceffc60cfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_openbsd_386.go`

- **Purpose:** Generated OpenBSD/386 Go syscall wrappers in `unix` package. Converts Go calls into libc-backed syscalls via trampoline addresses.
- **Important symbols/config:** `//go:build openbsd && 386`; `//go:cgo_import_dynamic ... "libc.so"` bindings; `libc_*_trampoline_addr` variables; wrapper families for fs/process/net/memory/time/security (`pledge`, `unveil`).
- **Dependencies:** Go `syscall`, `unsafe`; internal helpers like `errnoErr`, `BytePtrFromString`, `_zero`, structs/types (`Stat_t`, `Timespec`, `Rusage`, etc.); architecture-matched `.s` trampoline file.
- **Integration role:** Low-level ABI layer used by higher-level `golang.org/x/sys/unix` APIs, which runc transitively uses for OpenBSD runtime operations.
- **Risks:** Unsafe pointer/slice conversions; libc symbol drift; generated ABI assumptions; 32-bit argument splitting (e.g., `Seek`, `mmap`, `pread/pwrite`, `truncate/ftruncate`) is fragile if generator/runtime calling convention changes.
- **Study notes:** Pattern is consistent: marshal args, invoke `syscall_*`, map nonzero errno. Some functions intentionally ignore errno/return (`getresuid`, `getresgid`, `Exit`), reflecting syscall semantics.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_openbsd_386.s`

- **Purpose:** Generated OpenBSD/386 assembly trampolines mapping Go-visible addresses to dynamic libc symbols.
- **Important symbols/config:** Each syscall has `TEXT libc_*_trampoline<>(SB)` with `JMP libc_*(SB)` plus `GLOBL ·libc_*_trampoline_addr ... $4` and `DATA .../4`.
- **Dependencies:** Go assembler (`textflag.h`), linker-resolved libc symbols imported from the `.go` file’s `cgo_import_dynamic`.
- **Integration role:** Supplies callable function pointers consumed by `.go` wrappers (`libc_*_trampoline_addr`).
- **Risks:** Pointer-size correctness is critical (`$4` on 32-bit). Any mismatch with Go declarations breaks call targets.
- **Study notes:** Pure jump table; no syscall logic here. Behavior is entirely in libc + Go wrapper error handling.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_openbsd_amd64.go`

- **Purpose:** Generated OpenBSD/amd64 syscall wrappers equivalent to 386 file but for 64-bit ABI.
- **Important symbols/config:** `//go:build openbsd && amd64`; same `cgo_import_dynamic` + trampoline-address architecture; broad syscall coverage including `pledge/unveil`.
- **Dependencies:** Same core deps (`syscall`, `unsafe`, unix internal helpers/types) and corresponding amd64 `.s` trampoline table.
- **Integration role:** Primary OpenBSD x86_64 syscall backend for vendored `x/sys/unix` in runc.
- **Risks:** Unsafe marshaling remains; reliance on libc symbol names/version; subtle behavior differences if OpenBSD libc evolves.
- **Study notes:** Compared with 32-bit files, 64-bit argument passing is simpler (no hi/lo splitting for `lseek`, `truncate`, `pread/pwrite`, `mmap`).

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_openbsd_amd64.s`

- **Purpose:** Generated amd64 trampoline table from Go-callable labels to libc symbols.
- **Important symbols/config:** `GLOBL ... $8` and `DATA .../8` reflect 64-bit pointer width; one trampoline/address pair per syscall symbol.
- **Dependencies:** Go assembler/linker and dynamic symbol imports declared in companion `.go`.
- **Integration role:** Required indirection layer enabling wrappers to call dynamically imported libc entry points by address.
- **Risks:** Any divergence in symbol naming/order between generated `.go` and `.s` invalidates linkage.
- **Study notes:** Mechanically identical to 386/arm assembly except pointer-size constants (`$8` vs `$4`).

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_openbsd_arm.go`

- **Purpose:** Generated OpenBSD/ARM syscall wrappers with ARM-specific calling convention handling.
- **Important symbols/config:** `//go:build openbsd && arm`; same trampoline import model; notable ABI padding for 64-bit args in some calls (`Ftruncate`, `Truncate`, `Seek`, `pread/pwrite`, `mmap`) using inserted zero slots.
- **Dependencies:** Same `syscall`/`unsafe` + unix package internals/types and arm `.s` trampoline file.
- **Integration role:** Enables OpenBSD/ARM compatibility for the same higher-level unix APIs used by runc.
- **Risks:** Highest ABI fragility here due to ARM 64-bit argument alignment rules; manual-looking arg placement is generator-dependent and easy to break if regenerated incorrectly.
- **Study notes:** Function set mirrors other arches; differences are mostly syscall argument layout, not feature coverage.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_openbsd_arm.s`

- **Purpose:** Generated ARM trampoline assembly for libc syscall symbol jumps.
- **Important symbols/config:** Trampoline `TEXT` stubs with `JMP`; exported address vars with `GLOBL ... $4` and `DATA .../4` (32-bit pointers).
- **Dependencies:** Go asm/linker plus dynamic imports from arm `.go` wrapper file.
- **Integration role:** Provides actual addressable entry points required by arm wrapper calls.
- **Risks:** Incorrect pointer-size metadata or missing symbol parity with `.go` leads to runtime/link failures.
- **Study notes:** Straight dispatch layer; no business logic. Keep synchronized strictly via `mkasm.go` generation.

