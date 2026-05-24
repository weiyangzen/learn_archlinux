# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_arm.go

Source group: `group-037629-060ac4e28212`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `syscall_freebsd.go`
- **Purpose:** Core FreeBSD syscall/wrapper layer for `x/sys/unix`; mixes handwritten wrappers with `//sys`-generated stubs.
- **Key symbols/config:** `supportsABI` (`kern.osreldate` cache), `nametomib`, `Uname`, `Getdirentries` 32/64-bit base handling, `Accept4`, ptrace helpers, `Dup3`, large `//sys` export list.
- **Dependencies/integration:** Relies on generated stubs (`mksyscall`), shared types (`RawSockaddr*`, `Stat_t`, `Ptrace*`), race hooks, and common helpers in other unix files.
- **Risks/study notes:** Heavy `unsafe`/ABI coupling; subtle ENOMEM compatibility in `Uname`; `Getdirentries` overflow path (`EIO`) is important for 32-bit correctness.

### `syscall_freebsd_386.go`
- **Purpose:** 386-specific FreeBSD struct sizing and syscall calling conventions.
- **Key symbols/config:** `setTimespec`, `setTimeval`, `SetLen` methods (32-bit fields), `sendfile` via `Syscall9` with split 64-bit offset, `PtraceGetFsBase`.
- **Dependencies/integration:** Overrides generic behavior selected by `//go:build 386 && freebsd`.
- **Risks/study notes:** Offset argument packing in `sendfile` is arch-sensitive; field-width mistakes here break wire/kernel ABI.

### `syscall_freebsd_amd64.go`
- **Purpose:** amd64 FreeBSD ABI bindings.
- **Key symbols/config:** 64-bit `Iovec`/`PtraceIoDesc` lengths, `sendfile` argument layout (different from 32-bit), `PtraceGetFsBase`.
- **Dependencies/integration:** Selected by `amd64 && freebsd`; complements common FreeBSD wrappers.
- **Risks/study notes:** `sendfile` argument order must match kernel ABI exactly.

### `syscall_freebsd_arm.go`
- **Purpose:** arm FreeBSD ABI specialization.
- **Key symbols/config:** mixed-width `Timespec/Timeval`, 32-bit `SetLen` methods, `sendfile` with split offset.
- **Dependencies/integration:** Build-tag gated arch override.
- **Risks/study notes:** 32-bit truncation risks if upper bits not handled carefully.

### `syscall_freebsd_arm64.go`
- **Purpose:** arm64 FreeBSD ABI specialization.
- **Key symbols/config:** 64-bit time/length fields, `sendfile` 64-bit call shape.
- **Dependencies/integration:** Arch-selected replacements for common helpers.
- **Risks/study notes:** Same ABI strictness concerns as other arch files.

### `syscall_freebsd_riscv64.go`
- **Purpose:** riscv64 FreeBSD ABI specialization.
- **Key symbols/config:** 64-bit field setters, `sendfile` call path via `Syscall9`.
- **Dependencies/integration:** RISC-V build target support.
- **Risks/study notes:** Primarily ABI mapping; low logic complexity but high compatibility sensitivity.

### `syscall_hurd.go`
- **Purpose:** GNU/Hurd `ioctl` wrappers via cgo.
- **Key symbols/config:** C `ioctl` import, `ioctl` and `ioctlPtr` wrappers.
- **Dependencies/integration:** Uses cgo instead of `//sys`; integrates with shared ioctl call sites.
- **Risks/study notes:** cgo boundary + errno handling; portability differs from pure-syscall paths.

### `syscall_hurd_386.go`
- **Purpose:** Hurd/386 terminal-related constants/structs.
- **Key symbols/config:** `TIOCGETA`, `Winsize`, `Termios`.
- **Dependencies/integration:** Supplies missing platform type definitions.
- **Risks/study notes:** Minimal logic; correctness depends on exact constant/layout match.

### `syscall_illumos.go`
- **Purpose:** illumos-only helpers not on Solaris baseline.
- **Key symbols/config:** vectored I/O wrappers (`Readv/Preadv/Writev/Pwritev`), `bytes2iovec`, `Accept4` via `libsocket.accept4`.
- **Dependencies/integration:** Shared socket conversion (`anyToSockaddr`), unsafe zero-byte fallback.
- **Risks/study notes:** Empty-buffer handling correctness is important for kernel expectations.

### `syscall_linux.go`
- **Purpose:** Main Linux syscall/wrapper hub; largest integration surface in this batch.
- **Key symbols/config:** POSIX-style wrappers (`Access`, `Open*`, `Utimes*`, etc.), rich `Sockaddr*` encode/decode, `anyToSockaddr`, `Accept/Accept4`, ptrace suite, keyctl API family, fsconfig/mount_setattr, vectored I/O race integration, compatibility fallbacks (`fchmodat2`, `faccessat2`, `utimensat`), `FileHandle` APIs, pidfd/process_vm APIs, signal/timer/sched/mempolicy helpers.
- **Dependencies/integration:** Central glue for generated `//sys` stubs, per-arch syscall files, Linux-specific constants/types, race detector hooks, and users of networking/filesystem/process APIs.
- **Risks/study notes:** Very high `unsafe` density and protocol-specific socket decoding; fallback semantics (`ENOSYS`, emulation paths) are critical; review for subtle behavior parity with glibc/kernel.

### `syscall_linux_386.go`
- **Purpose:** Linux/386 syscall mappings, legacy compat calls, and socketcall indirection.
- **Key symbols/config:** `SYS_*32` mappings, `mmap2` offset-page conversion, `Getrlimit` fallback conversion, `_SOCKETCALL` multiplexors (`socketcall`, `rawsocketcall` users), `Seek` via assembly helper.
- **Dependencies/integration:** Couples with `syscall_linux_gc_386.go` assembly declarations.
- **Risks/study notes:** 32/64 conversion and socketcall marshalling are common bug sources.

### `syscall_linux_alarm.go`
- **Purpose:** Declares `Alarm` syscall for Linux arches where `SYS_ALARM` exists.
- **Key symbols/config:** build-tag-constrained `//sys Alarm`.
- **Dependencies/integration:** Adds optional API on selected GOARCH set.
- **Risks/study notes:** Build tag list is the key maintenance point.

### `syscall_linux_amd64.go`
- **Purpose:** amd64 Linux syscall bindings and a few wrappers.
- **Key symbols/config:** direct `//sys` set, `Stat`/`Lstat` wrappers via `Fstatat`, `Select` via `pselect6`, fast `gettimeofday` use (`Time`), `KexecFileLoad` NUL-length fix.
- **Dependencies/integration:** Pairs with `syscall_linux_amd64_gc.go` and generic linux.go wrappers.
- **Risks/study notes:** Android/seccomp note in `Stat`; command-line length handling for kexec is subtle.

### `syscall_linux_amd64_gc.go`
- **Purpose:** GC toolchain-specific noescape declaration for fast `gettimeofday`.
- **Key symbols/config:** `gettimeofday(tv *Timeval) syscall.Errno`.
- **Dependencies/integration:** Used by amd64 `Gettimeofday/Time` wrappers.
- **Risks/study notes:** ABI/noescape mismatch would be severe; small but low-level.

### `syscall_linux_arm.go`
- **Purpose:** arm Linux syscall bindings and arm-specific fallback logic.
- **Key symbols/config:** 32-bit mappings, `Fadvise` via `SYS_ARM_FADVISE64_64`, `SyncFileRange` argument reorder, `mmap2`, `Getrlimit` fallback, `Seek` via helper.
- **Dependencies/integration:** Works with gc/gccgo arm seek declarations.
- **Risks/study notes:** Argument ordering and 32-bit conversion paths are high-risk points.

### `syscall_linux_arm64.go`
- **Purpose:** arm64 Linux syscall bindings with modernized wrappers.
- **Key symbols/config:** `Select` via `pselect6`, `futimesat/utimes` emulation through `utimensat`, `Pause` via `ppoll`, `Ustat` unsupported, `Getrlimit` prefers `Prlimit`.
- **Dependencies/integration:** Arch-specific override for common linux APIs.
- **Risks/study notes:** Emulated time-update behavior should stay aligned with generic expectations.

### `syscall_linux_gc.go`
- **Purpose:** Declares no-error syscall entry points for gc builds.
- **Key symbols/config:** `SyscallNoError`, `RawSyscallNoError`.
- **Dependencies/integration:** Used by low-level call sites that assume no errno.
- **Risks/study notes:** Must only be used where syscall truly cannot fail.

### `syscall_linux_gc_386.go`
- **Purpose:** gc/386 low-level declarations for assembly helpers.
- **Key symbols/config:** `seek`, `socketcall`, `rawsocketcall`.
- **Dependencies/integration:** Backing primitives for `syscall_linux_386.go`.
- **Risks/study notes:** Signature/assembly mismatch breaks fundamental syscall paths.

### `syscall_linux_gc_arm.go`
- **Purpose:** gc/arm declaration for assembly `seek`.
- **Key symbols/config:** `seek(fd, offset, whence)`.
- **Dependencies/integration:** Used by `syscall_linux_arm.go`.
- **Risks/study notes:** Same ABI fragility as other assembly entry points.

### `syscall_linux_gccgo_386.go`
- **Purpose:** gccgo/386 pure-Go replacements for assembly helpers.
- **Key symbols/config:** `seek` via `SYS__LLSEEK`, `socketcall`, `rawsocketcall`.
- **Dependencies/integration:** Mirrors gc helper behavior for gccgo toolchain.
- **Risks/study notes:** Must remain behaviorally equivalent to gc assembly paths.

### `syscall_linux_gccgo_arm.go`
- **Purpose:** gccgo/arm `seek` implementation.
- **Key symbols/config:** `seek` via `SYS__LLSEEK`.
- **Dependencies/integration:** Counterpart to gc arm declaration.
- **Risks/study notes:** Offset split correctness is key.

### `syscall_linux_loong64.go`
- **Purpose:** loong64 Linux syscall bindings with statx-based stat emulation.
- **Key symbols/config:** `Fstatat` implemented via `Statx` + conversion, `Ustat` unsupported, `Renameat` via `Renameat2`, `Pause` via `ppoll`.
- **Dependencies/integration:** Integrates with generic linux wrappers expecting `Stat/Fstat/Lstat`.
- **Risks/study notes:** Manual `Statx_t -> Stat_t` mapping can drift; watch signed/size conversions.

### `syscall_linux_mips64x.go`
- **Purpose:** Linux mips64/mips64le bindings plus custom stat layout translation.
- **Key symbols/config:** custom internal `stat_t`, `fillStat_t`, `fstat/fstatat/lstat/stat` wrappers, `Ioperm/Iopl` as `ENOSYS`.
- **Dependencies/integration:** Supplies arch-correct `Stat_t` data to generic callers.
- **Risks/study notes:** Struct translation accuracy is critical; timestamp/field mapping errors are easy.

### `syscall_linux_mipsx.go`
- **Purpose:** Linux mips/mipsle (32-bit) bindings including `Syscall9` and `mmap2`-style logic.
- **Key symbols/config:** many `SYS_*64` mappings, `Seek` via `_LLSEEK`, `Getrlimit` fallback conversion, 32-bit length setters.
- **Dependencies/integration:** Companion to generic linux wrappers for 32-bit MIPS.
- **Risks/study notes:** 32/64 boundaries and syscall numbering differences dominate risk.

### `syscall_linux_ppc.go`
- **Purpose:** Linux ppc bindings with arch-specific syscall argument ordering.
- **Key symbols/config:** `Fadvise` via `SYS_FADVISE64_64`, `Seek` helper, `syncFileRange2` reorder wrapper.
- **Dependencies/integration:** Provides ppc-specific ABI compliance for generic APIs.
- **Risks/study notes:** Reordered argument wrappers (`Fadvise`, `SyncFileRange`) are easy regression points.

### `syscall_linux_ppc64x.go`
- **Purpose:** Linux ppc64/ppc64le bindings.
- **Key symbols/config:** extensive `//sys` mappings, 64-bit setters, `syncFileRange2` reorder wrapper.
- **Dependencies/integration:** Standard arch file feeding generic linux logic.
- **Risks/study notes:** Mostly straightforward; maintain syscall constant/name correctness.

### `syscall_linux_riscv64.go`
- **Purpose:** Linux riscv64 bindings plus riscv-specific probe support.
- **Key symbols/config:** `RISCVHWProbe`, `Pause` via `ppoll`, `Renameat` via `Renameat2`, `Ustat` unsupported, time wrappers via `utimensat`.
- **Dependencies/integration:** Adds riscv-only capability probing while matching generic linux contract.
- **Risks/study notes:** `RISCVHWProbe` set-size handling and pointer passing deserve attention.

### `syscall_linux_s390x.go`
- **Purpose:** Linux s390x bindings with old-style mmap and socketcall multiplexing.
- **Key symbols/config:** custom `mmap` arg struct with `SYS_MMAP`; manual `SYS_SOCKETCALL` wrappers (`accept4`, `bind`, `sendmsg`, etc.).
- **Dependencies/integration:** Replaces standard socket syscall entry points for this arch.
- **Risks/study notes:** Multiplexed socketcall marshalling is brittle; high ABI sensitivity.

### `syscall_linux_sparc64.go`
- **Purpose:** Linux sparc64 syscall bindings.
- **Key symbols/config:** standard `//sys` mappings, unsupported `Ioperm/Iopl`, architecture-specific `setTimeval` (`Usec int32`), register PC helpers.
- **Dependencies/integration:** Arch implementation for generic linux interface.
- **Risks/study notes:** Mostly mapping-focused; watch time field width differences.

### `syscall_netbsd.go`
- **Purpose:** Core NetBSD syscall/wrapper file with dynamic sysctl name resolution.
- **Key symbols/config:** `sysctlNodes`, `nametomib` by traversing `CTL_QUERY`, `SysctlUvmexp`, `Getdirentries` via `Getdents+Seek`, `Uname`, `Getvfsstat`, stubbed `sendfile` (`ENOSYS`), large `//sys` list.
- **Dependencies/integration:** Uses generated stubs and shared helpers; parallels FreeBSD/OpenBSD patterns.
- **Risks/study notes:** Runtime sysctl-tree traversal may fail on unexpected nodes; `sendfile` intentionally unsupported.

### `syscall_netbsd_386.go`
- **Purpose:** NetBSD/386 ABI setters.
- **Key symbols/config:** `setTimespec/Timeval`, `SetKevent`, length setters for `Iovec/Msghdr/Cmsghdr`.
- **Dependencies/integration:** Build-tagged arch variant.
- **Risks/study notes:** Field-width correctness only; low logic complexity.

### `syscall_netbsd_amd64.go`
- **Purpose:** NetBSD/amd64 ABI setters.
- **Key symbols/config:** 64-bit `Ident/Iovec.Len`, 32-bit `Timeval.Usec`, msghdr/cmsg setters.
- **Dependencies/integration:** amd64 override.
- **Risks/study notes:** Keep in sync with NetBSD struct definitions.

### `syscall_netbsd_arm.go`
- **Purpose:** NetBSD/arm ABI setters.
- **Key symbols/config:** 32-bit fields for times/lengths/kevent.
- **Dependencies/integration:** arm-specific override.
- **Risks/study notes:** Similar 32-bit truncation considerations.

### `syscall_netbsd_arm64.go`
- **Purpose:** NetBSD/arm64 ABI setters.
- **Key symbols/config:** 64-bit `Ident/Iovec.Len`; `Timeval.Usec` remains int32.
- **Dependencies/integration:** arm64-specific override.
- **Risks/study notes:** Primarily layout consistency.

### `syscall_openbsd.go`
- **Purpose:** Core OpenBSD syscall/wrapper file.
- **Key symbols/config:** `nametomib` via sorted table (`sysctlMib`), `SysctlUvmexp` size check, `Getdirentries` via `Getdents+Seek`, `Getresuid/Getresgid`, `FcntlInt/FcntlFlock`, `Ppoll`, `Uname`, `Getfsstat`, pledge/unveil syscalls in exports.
- **Dependencies/integration:** Works with generated stubs + `openbsd_libc` syscall indirection.
- **Risks/study notes:** `sendfile` currently stubbed (`ENOSYS`); sysctl table dependency (`sysctlMib`) must stay complete/sorted.

### `syscall_openbsd_386.go`
- **Purpose:** OpenBSD/386 ABI setters and sysctl alias fix.
- **Key symbols/config:** struct setters + `const SYS___SYSCTL = SYS_SYSCTL`.
- **Dependencies/integration:** Supports shared BSD code expecting `SYS___SYSCTL`.
- **Risks/study notes:** Alias is compatibility-critical for shared paths.

### `syscall_openbsd_amd64.go`
- **Purpose:** OpenBSD/amd64 ABI setters and sysctl alias.
- **Key symbols/config:** 64-bit `Iovec.Len`, 32-bit `Msghdr` lengths, `SYS___SYSCTL` alias.
- **Dependencies/integration:** Same compatibility role as other OpenBSD arch files.
- **Risks/study notes:** Keep alias and field widths consistent across arches.

### `syscall_openbsd_arm.go`
- **Purpose:** OpenBSD/arm ABI setters and sysctl alias.
- **Key symbols/config:** 32-bit setters; `SYS___SYSCTL` alias.
- **Dependencies/integration:** arm-specific compatibility file.
- **Risks/study notes:** Same as other arch setter files.

### `syscall_openbsd_arm64.go`
- **Purpose:** OpenBSD/arm64 ABI setters and sysctl alias.
- **Key symbols/config:** 64-bit len/ident setters, `SYS___SYSCTL`.
- **Dependencies/integration:** arm64 equivalent.
- **Risks/study notes:** Comment typo mentions amd64; behavior still clear.

### `syscall_openbsd_libc.go`
- **Purpose:** Bridges `x/sys/unix` to OpenBSD runtime syscall entrypoints via linkname.
- **Key symbols/config:** linknamed `syscall.syscall*`/`rawSyscall*`, synthesized `syscall_syscall9` via syscall10.
- **Dependencies/integration:** Critical plumbing used by OpenBSD syscall wrappers.
- **Risks/study notes:** `go:linkname` is fragile across runtime/internal API changes.

### `syscall_openbsd_mips64.go`
- **Purpose:** OpenBSD/mips64 ABI setters + sysctl alias.
- **Key symbols/config:** 64-bit setters, `SYS___SYSCTL` alias.
- **Dependencies/integration:** Provides mips64 support for shared OpenBSD logic.
- **Risks/study notes:** No build tag shown in snippet; file naming/package likely drives inclusion expectations.

### `syscall_openbsd_ppc64.go`
- **Purpose:** OpenBSD/ppc64 ABI setters + sysctl alias.
- **Key symbols/config:** standard 64-bit setter set and alias.
- **Dependencies/integration:** ppc64 arch override.
- **Risks/study notes:** Mostly mechanical ABI mapping.

### `syscall_openbsd_riscv64.go`
- **Purpose:** OpenBSD/riscv64 ABI setters + sysctl alias.
- **Key symbols/config:** 64-bit setters, `SYS___SYSCTL`.
- **Dependencies/integration:** riscv64 support for shared OpenBSD syscall logic.
- **Risks/study notes:** Mechanical, but required for compile-time completeness.

### `syscall_solaris.go`
- **Purpose:** Core Solaris syscall layer with both direct syscall wrappers and richer high-level helpers (event ports, credentials, STREAMS, socket translation).
- **Key symbols/config:** syscall trampolines (`sysvicall6`), sockaddr conversions, `Pipe/Pipe2`, `Getwd`, groups wrappers, wait status, `Utimes/UtimesNano*`, fcntl/ioctl helpers, `EventPort` abstraction (`Associate*`, `Get*`, cookie lifecycle), `Ucred` wrappers with finalizers, extensive `//sys` map including libsocket/libsendfile symbols.
- **Dependencies/integration:** Depends on runtime syscall shims, libc/libsocket symbols, `unsafe`, `runtime`, `sync`; serves as Solaris portability backbone.
- **Risks/study notes:** High complexity and statefulness (EventPort cookie lifetime, finalizers); concurrency correctness and resource cleanup are key review targets.

### `syscall_solaris_amd64.go`
- **Purpose:** Solaris/amd64 ABI field setters.
- **Key symbols/config:** `setTimespec/Timeval`, `Iovec.SetLen`, `Msghdr.SetIovlen`, `Cmsghdr.SetLen`.
- **Dependencies/integration:** Arch-specific type-width adaptation for Solaris core code.
- **Risks/study notes:** Small file, high ABI importance; little runtime logic.

