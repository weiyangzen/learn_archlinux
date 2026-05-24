# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_openbsd_riscv64.go

Source group: `group-034318-7780268d0cf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_openbsd_riscv64.go`
- Purpose: generated OpenBSD/riscv64 syscall wrapper layer for `golang.org/x/sys/unix`; exposes Go functions that marshal args and call libc-backed syscall entrypoints.
- Important symbols/config: build tag `openbsd && riscv64`; `//go:cgo_import_dynamic` bindings to `libc.so`; trampoline address vars like `libc_open_trampoline_addr`; wrappers use `syscall_syscall`, `syscall_syscall6`, `syscall_rawSyscall`, `syscall_rawSyscall6`.
- Dependencies: `syscall`, `unsafe`, package-local helpers/types (`errnoErr`, `BytePtrFromString`, `_zero`, `_Socklen`, `Timespec`, `Stat_t`, etc.); paired assembly trampoline file.
- Integration role: low-level portability substrate used by higher-level `unix` APIs consumed by Moby/container runtime code on OpenBSD/riscv64.
- Risks: unsafe pointer/slice conversions; empty-slice sentinel handling must stay correct; symbol/calling-convention mismatch with assembly breaks runtime; generated file drift if syscall definitions change.
- Study notes: pattern is uniform (`BytePtrFromString` for paths, errno conversion on nonzero `e1`); audit behavior by syscall family (fs, net, process, memory, OpenBSD-specific `pledge`/`unveil`).

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_openbsd_riscv64.s`
- Purpose: generated riscv64 assembly trampolines that bridge Go wrappers to dynamically imported libc symbols.
- Important symbols/config: one `TEXT ..._trampoline<>(SB)` + `JMP libc_*`; exported address globals via `GLOBL`/`DATA` (e.g., `·libc_open_trampoline_addr`).
- Dependencies: `textflag.h`; symbol names must match `//go:cgo_import_dynamic` and Go vars in the paired `.go` file.
- Integration role: provides callable function addresses consumed by Go wrappers, enabling dynamic libc dispatch without handwritten per-syscall assembly.
- Risks: any name/order mismatch between `.s` and `.go` causes unresolved symbols or wrong calls; architecture-specific ABI assumptions are concentrated here.
- Study notes: file is mechanical and exhaustive; correctness is mostly “consistency with generator outputs,” not algorithmic logic.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_solaris_amd64.go`
- Purpose: generated Solaris/amd64 syscall binding layer using SysV-style dynamic calls for a large libc/libsocket surface.
- Important symbols/config: build tag `solaris && amd64`; many `//go:cgo_import_dynamic` entries across `libc.so`, `libsocket.so`, `libsendfile.so`; `//go:linkname procX libc_symbol`; `proc... syscallFunc` table; wrappers call `sysvicall6` / `rawSysvicall6` with explicit arg count.
- Dependencies: `syscall`, `unsafe`, package-local syscall helpers/types; Solaris-specific symbol families (`__xnet_*`, event ports, ucred, STREAMS `putmsg/getmsg`).
- Integration role: canonical Unix backend for Solaris in x/sys; normalizes Solaris ABI quirks under familiar `unix.*` function names used by higher layers.
- Risks: dependency on legacy/alt symbols (`__xnet_*`) and correct library placement; wrong raw vs non-raw call choice can alter runtime behavior; very broad surface increases regeneration mismatch risk.
- Study notes: inspect wrappers by subsystem (socket, fs, process, ports) rather than linearly; `proc*` indirection is key to how dynamic symbols are invoked.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_zos_s390x.go`
- Purpose: generated z/OS s390x syscall layer targeting LE (Language Environment) vector calls, with runtime feature probing for optional APIs.
- Important symbols/config: build tag `zos && s390x`; core call path `CallLeFuncWithErr(GetZosLibVec()+SYS_*<<4, ...)`; frequent `runtime.EnterSyscall/ExitSyscall`; dual-error mapping via `errnoErr2(e1, e2)`.
- Dependencies: `runtime`, `syscall`, `unsafe`, z/OS-specific helpers (`GetZosLibVec`, `funcptrtest`, `get_*Addr` stubs, syscall number constants).
- Integration role: adapts x/sys/unix semantics onto z/OS, including Linux-like optional APIs (`epoll`, `inotify`, `openat2`, `setns`, etc.) behind runtime capability checks.
- Risks: optional syscall dispatch (`enter_*` -> `impl_*` or `error_*`) can mask portability gaps until runtime; generated function-pointer patching path is subtle; z/OS dual-error semantics require careful interpretation.
- Study notes: recurring pattern is lazy binding with ENOSYS fallback (`var Foo = enter_Foo`); prioritize understanding this dispatch model before individual syscall semantics.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsysctl_openbsd_386.go`
- Purpose: generated static sysctl name-to-MIB lookup table for OpenBSD/386.
- Important symbols/config: build tag `386 && openbsd`; `mibentry{ctlname, ctloid}`; large `sysctlMib` slice mapping dotted names (e.g., `kern.*`, `hw.*`, `net.*`, `vm.*`) to integer MIB paths.
- Dependencies: package-local `_C_int`; consumed by higher sysctl helper logic elsewhere in `unix` package.
- Integration role: translation data source enabling string-based sysctl queries/sets to resolve to kernel MIB integer vectors.
- Risks: table can become stale across OpenBSD releases; missing/renamed nodes lead to lookup failures despite compile success.
- Study notes: this is data-only; correctness work is version synchronization with OpenBSD sysctl namespace, not code-path debugging.

