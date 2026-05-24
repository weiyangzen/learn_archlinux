# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go

Source group: `group-037645-c2eaaec3e5fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_riscv64.go`
- **Purpose**: Generated Linux/riscv64 syscall bindings for `golang.org/x/sys/unix`; exposes low-level wrappers used by higher-level unix package APIs.
- **Key symbols/config**: `//go:build linux && riscv64`; wrappers around `Syscall`, `Syscall6`, `RawSyscall`; conversion helpers `BytePtrFromString`, `errnoErr`; buffer sentinel `_zero`.
- **Notable calls**: `EpollWait` uses `SYS_EPOLL_PWAIT`; includes `MemfdSecret` and RISC-V-specific `riscvHWProbe`; includes file, socket, splice/sendfile, mmap/time, and `kexecFileLoad`.
- **Dependencies**: `syscall`, `unsafe`, and package-local types (`Stat_t`, `Rlimit`, `CPUSet`, `Msghdr`, etc.) plus `SYS_*` constants.
- **Integration role**: Architecture backend for any vendored code path that reaches `x/sys/unix` on Linux/riscv64.
- **Risks**: Unsafe pointer marshalling and arch-specific syscall IDs; generated file can be stale vs kernel or overwritten on regen.
- **Study notes**: For syscall bugs, verify argument ordering and whether wrapper uses raw vs translated errno path.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_s390x.go`
- **Purpose**: Generated Linux/s390x syscall glue for `unix` package.
- **Key symbols/config**: `//go:build linux && s390x`; generated from `mksyscall.go` with `syscall_linux_alarm.go` included.
- **Notable calls**: `EpollWait` maps to `SYS_EPOLL_WAIT` (not `EPOLL_PWAIT`); includes legacy-ish wrappers like `Pause`, `Ustat`, `Utime`, `Alarm`; has `kexecFileLoad`.
- **Dependencies**: Same core syscall machinery (`Syscall*`, `RawSyscall*`, `errnoErr`, `BytePtrFromString`, `_zero`) and unix structs.
- **Integration role**: Enables portability for s390x Linux builds in vendored `x/sys/unix`.
- **Risks**: Arch divergence from other Linux files (different syscall names/availability) can cause behavior differences; generated code should not be hand-edited.
- **Study notes**: Compare with other Linux arch files when tracking missing APIs or different epoll/stat variants.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_linux_sparc64.go`
- **Purpose**: Generated Linux/sparc64 syscall wrappers for `unix`.
- **Key symbols/config**: `//go:build linux && sparc64`; generated with alarm support.
- **Notable calls**: `EpollWait -> SYS_EPOLL_WAIT`; includes `accept4`/socket family, `Shutdown`, `Alarm`, `futimesat`, memory/time wrappers; no RISC-V probe equivalents.
- **Dependencies**: `syscall`, `unsafe`, package-local syscall helpers/types/constants.
- **Integration role**: Backend implementation for sparc64 Linux portability through vendored `x/sys/unix`.
- **Risks**: Subtle ABI/syscall-number differences vs other Linux arches; pointer and slice-to-pointer paths rely on correct lifetime assumptions.
- **Study notes**: Treat as generated ABI map; debug by matching wrapper signatures to Linux sparc64 syscall table.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_netbsd_386.go`
- **Purpose**: Generated NetBSD/386 syscall layer, covering broad process/fs/net/memory/extattr APIs.
- **Key symbols/config**: `//go:build netbsd && 386`; generated with `-l32`, so 64-bit args are split across words.
- **Notable patterns**: `Syscall9` used for some 64-bit parameter syscalls (`Fadvise`, `mmap`); `Seek` reconstructs 64-bit offset from two return registers.
- **Dependencies**: NetBSD `SYS_*` constants, syscall trampolines, `unsafe`, and unix structs (`Statvfs_t`, `Rusage`, `Timespec`, etc.).
- **Integration role**: NetBSD i386 compatibility backend for vendored unix APIs.
- **Risks**: Highest risk area is 32-bit argument packing/unpacking correctness; generated code drift can break less-tested platforms.
- **Study notes**: When auditing 32-bit bugs, prioritize wrappers with split offsets/lengths and multiword returns.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_netbsd_amd64.go`
- **Purpose**: Generated NetBSD/amd64 syscall wrappers for the same broad API surface as 386.
- **Key symbols/config**: `//go:build netbsd && amd64`; no `-l32`, so fewer split-argument call forms.
- **Notable patterns**: Simpler 64-bit argument handling (`Seek`, `Ftruncate`, `pread/pwrite`) than 386/arm; includes kqueue/kevent, extattr, fs/process/socket/mmap helpers.
- **Dependencies**: Same unix internal helper set and NetBSD syscall constants.
- **Integration role**: Primary NetBSD 64-bit backend in this vendored tree.
- **Risks**: Generated file parity with other NetBSD arches must be maintained; unsafe pointer-based marshaling remains sensitive.
- **Study notes**: Good “reference” NetBSD variant to compare against 32-bit arch wrappers when debugging packing differences.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm.go`
- **Purpose**: Generated NetBSD/arm syscall bindings (32-bit).
- **Key symbols/config**: `//go:build netbsd && arm`; generated with `-l32 -arm`.
- **Notable patterns**: Like 386, uses split 64-bit argument conventions (`Fadvise`, `Truncate`, `mmap`), and `Seek` combines two registers.
- **Dependencies**: Standard `syscall`/`unsafe` plus package-local unix types/helpers.
- **Integration role**: ARM32 NetBSD portability path for vendored unix consumers.
- **Risks**: 32-bit ABI packing issues and less-common platform coverage can hide regressions.
- **Study notes**: Cross-check with `netbsd_386` for calling pattern consistency and with `netbsd_arm64` for semantic parity.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsyscall_netbsd_arm64.go`
- **Purpose**: Generated NetBSD/arm64 syscall wrappers.
- **Key symbols/config**: `//go:build netbsd && arm64`; 64-bit calling convention (no `-l32` packing).
- **Notable patterns**: Mirrors amd64 feature set: sockets, kqueue, extattr, full fs/process APIs, mmap/mremap helpers.
- **Dependencies**: Same generated helper ecosystem (`errnoErr`, `BytePtrFromString`, `_zero`, `Syscall*`) and NetBSD `SYS_*`.
- **Integration role**: 64-bit ARM NetBSD backend for vendored `x/sys/unix`.
- **Risks**: Architecture-specific syscall numbering/availability mismatches across NetBSD variants; generated files are not manually maintained.
- **Study notes**: Use as 64-bit ARM baseline; compare with `netbsd_arm` when investigating offset/length behavior differences.

