# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_openbsd_riscv64.go

Source group: `group-037648-1fdb28372439`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_openbsd_riscv64.go`

- **Purpose:** Auto-generated OpenBSD/riscv64 syscall wrapper layer for `golang.org/x/sys/unix`, exposing Go-callable functions for file, process, memory, time, and socket operations.
- **Important symbols/config:** `//go:build openbsd && riscv64`; wrapper funcs like `Open`, `socket`, `recvfrom`, `fcntl`, `mmap`; trampoline address vars such as `libc_open_trampoline_addr`; `//go:cgo_import_dynamic ... "libc.so"`.
- **Call mechanics:** Wrappers call `syscall_syscall`, `syscall_syscall6`, `syscall_rawSyscall`, `syscall_rawSyscall6`, convert nonzero errno via `errnoErr`, and use `BytePtrFromString` for path args.
- **Memory/pointer handling pattern:** Uses `unsafe.Pointer`; for empty byte slices passes `_zero` sentinel to avoid invalid `&slice[0]`.
- **Dependencies:** Go `syscall`/`unsafe`, package-local types (`RawSockaddrAny`, `Rusage`, `Timespec`, etc.), and trampoline symbols implemented in the matching `.s` file.
- **Integration role:** OS/arch backend for higher-level Unix APIs in vendored `x/sys`; enables skopeo to compile and run on OpenBSD riscv64 without per-call platform conditionals.
- **Risks:** Generated file must stay synchronized with generator inputs and trampoline assembly; subtle ABI/errno issues if syscall signatures drift; unsafe pointer misuse would be hard to debug.
- **Study notes:** Read this together with `zsyscall_openbsd_riscv64.s`; most wrappers are repetitive templates, so focus on edge cases (string conversion, variadic/6-arg calls, raw vs non-raw syscall helpers).

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_openbsd_riscv64.s`

- **Purpose:** Auto-generated Go assembly trampoline table for OpenBSD/riscv64 dynamic libc calls.
- **Important symbols/config:** Repeated pattern per syscall: `TEXT libc_*_trampoline<>(SB)`, `JMP libc_*(SB)`, `GLOBL ·libc_*_trampoline_addr`, `DATA ... $libc_*_trampoline<>(SB)`.
- **Dependencies:** `textflag.h`, Go assembler/linker symbol conventions, and matching Go declarations in `zsyscall_openbsd_riscv64.go`.
- **Integration role:** Provides stable function-pointer addresses consumed by Go wrappers (`libc_*_trampoline_addr`) so wrappers can dispatch into dynamically imported libc symbols.
- **Risks:** Any missing/mismatched trampoline symbol breaks corresponding Go wrapper linkage; manual edits are fragile and will be overwritten by `mkasm.go`.
- **Study notes:** Treat as a generated symbol map, not business logic; verify one-to-one mapping with the Go file when debugging missing syscall symbols.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_solaris_amd64.go`

- **Purpose:** Auto-generated Solaris/amd64 syscall binding layer using SysV ABI call helpers.
- **Important symbols/config:** `//go:build solaris && amd64`; large `//go:cgo_import_dynamic` block (notably `libc.so`, `libsocket.so`, `libsendfile.so`); `//go:linkname` aliases to `proc*` vars; wrappers invoking `sysvicall6`/`rawSysvicall6`.
- **Call architecture:** Symbol import (`cgo_import_dynamic`) -> linkname alias (`procX`) -> `syscallFunc` variable -> wrapper function (with explicit arg-count parameter).
- **Dependencies:** package-local syscall helpers (`sysvicall6`, `rawSysvicall6`, `errnoErr`), `unsafe`, `syscall`, and Solaris-specific libraries/symbol names (`__xnet_*`, `ucred_*`, event ports APIs).
- **Integration role:** Solaris portability backend for `x/sys/unix`, including networking, filesystem, process control, credentials, STREAMS (`putmsg/getmsg`), and event ports.
- **Risks:** Tight coupling to symbol names and library placement; wrong arg counts to `sysvicall6` are catastrophic; Solaris-specific symbol variants (`__xnet_*`) can differ across environments.
- **Study notes:** Best way to understand is follow one syscall end-to-end (import dynamic -> linkname -> proc var -> wrapper); compare networking wrappers vs regular libc wrappers to see Solaris quirks.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_zos_s390x.go`

- **Purpose:** Auto-generated z/OS s390x syscall layer using LE (Language Environment) vector-based dispatch.
- **Important symbols/config:** `//go:build zos && s390x`; core dispatch via `CallLeFuncWithErr(GetZosLibVec()+SYS_*<<4, ...)`; dual-error handling through `errnoErr2(e1, e2)`; heavy use of `runtime.EnterSyscall/ExitSyscall`.
- **Dynamic feature probing pattern:** Many APIs are exposed as `var X = enter_X`; `enter_X` chooses `impl_X` or `error_X` based on `funcptrtest(...)`; `error_X` returns `ENOSYS`.
- **Dependencies:** `runtime`, `syscall`, `unsafe`, z/OS-specific helpers/types (`GetZosLibVec`, `funcptrtest`, `Stat_LE_t`, etc.).
- **Integration role:** Broad compatibility surface (POSIX core + Linux-like optional APIs such as epoll/inotify/openat2/setns/prctl) so higher layers can compile uniformly and degrade gracefully on unavailable z/OS entry points.
- **Risks:** Optional APIs may silently become `ENOSYS` at runtime; first-call lazy binding uses indirect function pointer mutation; syscall wrapper behavior depends on z/OS vector contents and ABI stability.
- **Study notes:** Separate functions into two buckets while reading: always-present direct wrappers vs `impl_/enter_/error_` optional wrappers; this is key to understanding runtime behavior differences.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsysctl_openbsd_386.go`

- **Purpose:** Auto-generated OpenBSD/386 sysctl name-to-MIB lookup table.
- **Important symbols/config:** `//go:build 386 && openbsd`; `type mibentry struct { ctlname string; ctloid []_C_int }`; `var sysctlMib = []mibentry{...}` containing `kern.*`, `hw.*`, `net.*`, `vm.*`, etc.
- **Dependencies:** `_C_int` type and package code that resolves sysctl names by scanning this table before invoking kernel `sysctl`.
- **Integration role:** Data registry enabling string-based sysctl access in `x/sys/unix` for this specific OS/arch combination.
- **Risks:** Table can become stale as kernel OIDs evolve; architecture/OS specificity means entries are not portable; generated data should not be hand-maintained.
- **Study notes:** Treat this as static metadata; if sysctl lookups fail unexpectedly, verify the name exists here and matches current OpenBSD OID definitions.

