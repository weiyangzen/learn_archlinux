# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64le.go

Source group: `group-035038-311285876e8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux.go`
- **Purpose**: Core Linux syscall wrapper surface for `golang.org/x/sys/unix`; provides many high-level Go-callable functions (fs, process, mount/ns, xattr, keyctl, pidfd, memory, timers, signals).
- **Important symbols/config**: `//go:build linux`; generated notice (`mkmerge`); wrappers around `Syscall/RawSyscall/Syscall6`; helpers `BytePtrFromString`, `_zero`, `errnoErr`.
- **Dependencies**: Go `syscall`, `unsafe`, plus package-local constants/types (`SYS_*`, `Timespec`, `OpenHow`, `Siginfo`, `Statx_t`, etc.).
- **Integration role**: Architecture-neutral Linux baseline used by arch-specific files to complete ABI differences; central source of container-relevant primitives (`mount`, `setns`, `unshare`, `openat2`, `pidfd*`, `statx`).
- **Risks**: Do not hand-edit generated code; wrong pointer/length handling or null-termination assumptions can cause kernel errors; syscall availability varies by kernel version (`ENOSYS` paths).
- **Study notes**: Best read as mapping layer from Go API names to exact kernel entry points; pair with `zerrors_linux*.go` and `syscall_linux*.go` for constants and higher-level helpers.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_386.go`
- **Purpose**: 32-bit x86 Linux overrides for ABI-sensitive syscalls.
- **Important symbols/config**: `//go:build linux && 386`; generated via `mksyscall.go -l32`; explicit 64-bit argument splitting (`off`, `len`, `mask`) across registers/words.
- **Dependencies**: Same syscall/unsafe stack plus 386-specific syscall numbers (`*_32`, `*64` variants like `SYS_FSTAT64`, `SYS_GETUID32`).
- **Integration role**: Ensures vendor unix package works on 386 builders/runners with correct calling convention.
- **Risks**: High risk of subtle breakage if regenerated with wrong templates: endian/word-order for 64-bit packing, especially in `Tee`, `Fallocate`, `pread/pwrite`.
- **Study notes**: Compare with `amd64` file to see which differences are ABI-only vs feature differences.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_amd64.go`
- **Purpose**: amd64 syscall implementations for Linux with native 64-bit calling convention.
- **Important symbols/config**: `//go:build linux && amd64`; includes socket/syscall wrappers (`socket`, `bind`, `recvmsg`, etc.), file ops, limits, `MemfdSecret`, `kexecFileLoad`.
- **Dependencies**: `syscall`, `unsafe`, package-local structs (`Msghdr`, `RawSockaddrAny`, `Stat_t`).
- **Integration role**: Primary path for most CI/runtime environments; likely the dominant execution path for Podman tooling on x86_64 Linux.
- **Risks**: Kernel-feature gating (`MemfdSecret`, `kexec_file_load`); direct syscall wrappers bypass higher-level safety checks.
- **Study notes**: Use this as the reference architecture when debugging behavior seen on mainstream hosts.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_arm.go`
- **Purpose**: ARM (32-bit) Linux wrappers with ARM-specific 32-bit ABI handling.
- **Important symbols/config**: `//go:build linux && arm`; generated with `-l32 -arm`; 64-bit offsets split in ARM register layout; includes `armSyncFileRange`.
- **Dependencies**: `syscall`, `unsafe`, ARM syscall constants (`*_32`, `*_64`, ARM-specific sync syscall).
- **Integration role**: Supports 32-bit ARM test/build targets; keeps API parity with other Linux arches.
- **Risks**: Register ordering bugs are easy to introduce during regen/template changes; syscall availability differs on older ARM kernels.
- **Study notes**: Compare `pread/pwrite` argument order against other 32-bit files to understand ABI template rules.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_arm64.go`
- **Purpose**: arm64 Linux syscall wrappers with 64-bit native ABI.
- **Important symbols/config**: `//go:build linux && arm64`; notable difference: `EpollWait` uses `SYS_EPOLL_PWAIT`; includes `MemfdSecret`.
- **Dependencies**: standard syscall wrapper stack and package structs.
- **Integration role**: Main path for ARM servers/Apple Linux VMs; important for multi-arch container stacks.
- **Risks**: Cross-arch behavioral drift (e.g., different syscall alias used for epoll wait); kernel feature mismatch on older distros.
- **Study notes**: Good comparison target against amd64 for “same API, different syscall constant” cases.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_loong64.go`
- **Purpose**: loong64 Linux syscall bindings.
- **Important symbols/config**: `//go:build linux && loong64`; mirrors modern 64-bit arch patterns (socket ops, file ops, `mmap`, `kexecFileLoad`).
- **Dependencies**: `syscall`, `unsafe`, loong64 syscall table constants.
- **Integration role**: Enables vendor package portability to newer Linux CPU architecture targets.
- **Risks**: Lower ecosystem test volume than amd64/arm64 can hide regressions in generated bindings.
- **Study notes**: Treat as template-conformance file; check for parity with arm64/amd64 when auditing missing wrappers.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_mips.go`
- **Purpose**: 32-bit big-endian MIPS syscall wrappers.
- **Important symbols/config**: `//go:build linux && mips`; generated with `-b32`; frequent `Syscall9` use for packed 64-bit args (`Fadvise`, `SyncFileRange`), endian-sensitive high/low word ordering.
- **Dependencies**: syscall/unsafe plus MIPS-specific syscall numbering/layout.
- **Integration role**: Compatibility layer for legacy/embedded MIPS Linux targets.
- **Risks**: Highest ABI fragility due to endianness + 32-bit packing; mistakes here can silently corrupt offsets/lengths.
- **Study notes**: Contrast with `mipsle` to isolate endian-driven argument placement differences.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64.go`
- **Purpose**: 64-bit big-endian MIPS syscall wrappers.
- **Important symbols/config**: `//go:build linux && mips64`; includes additional local `stat_t` wrappers (`fstat`, `lstat`, `stat`) alongside exported variants.
- **Dependencies**: `syscall`, `unsafe`, MIPS64 syscall constants/types.
- **Integration role**: 64-bit MIPS support with simpler 64-bit arg passing than 32-bit MIPS.
- **Risks**: Dual `Stat_t`/`stat_t` paths can confuse debugging if type conversion expectations are wrong.
- **Study notes**: Check how package-level higher APIs choose between exported and internal stat wrappers.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64le.go`
- **Purpose**: 64-bit little-endian MIPS syscall wrappers.
- **Important symbols/config**: `//go:build linux && mips64le`; generated from same template family as mips64; no `Alarm` wrapper in this file set.
- **Dependencies**: `syscall`, `unsafe`, mips64le syscall constants.
- **Integration role**: Little-endian MIPS64 portability path.
- **Risks**: Template/source divergence vs `mips64` (e.g., included wrapper set) can create subtle API surface inconsistencies across sibling arches.
- **Study notes**: Diff against `mips64` to see exactly which helpers are omitted/relocated by generation inputs.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_mipsle.go`
- **Purpose**: 32-bit little-endian MIPS syscall wrappers.
- **Important symbols/config**: `//go:build linux && mipsle`; 64-bit split argument order differs from big-endian MIPS; includes `syncFileRange2`.
- **Dependencies**: `syscall`, `unsafe`, mipsle syscall constants.
- **Integration role**: Embedded/legacy little-endian MIPS support.
- **Risks**: Endian-specific argument packing bugs are easy to miss in review; also includes many legacy syscalls (`mmap2`, `*_64` variants).
- **Study notes**: Verify word order carefully when auditing any regenerated output.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc.go`
- **Purpose**: 32-bit PowerPC Linux syscall wrappers.
- **Important symbols/config**: `//go:build linux && ppc`; 64-bit value packing style similar to other 32-bit big-endian targets; includes classic `*_64` stat/truncate syscalls.
- **Dependencies**: syscall/unsafe and PPC syscall constant set.
- **Integration role**: Keeps Go unix package available on 32-bit PPC systems.
- **Risks**: ABI details (high/low word positions) and legacy syscall numbers are common regression points.
- **Study notes**: Compare with `ppc64` to separate 32-bit ABI mechanics from architecture family behavior.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc64.go`
- **Purpose**: 64-bit PowerPC (big-endian) syscall wrappers.
- **Important symbols/config**: `//go:build linux && ppc64`; uses `SYS_UGETRLIMIT`; includes `syncFileRange2`, sockets, mmap, kexec wrappers.
- **Dependencies**: syscall/unsafe and PPC64 constants/types.
- **Integration role**: 64-bit PPC backend for the same unix API surface.
- **Risks**: Feature/syscall-name mismatches (`UGETRLIMIT` vs `GETRLIMIT`) can surprise cross-arch assumptions.
- **Study notes**: Useful case for understanding how x/sys smooths syscall naming inconsistencies across kernels/arches.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc64le.go`
- **Purpose**: 64-bit PowerPC little-endian syscall wrappers.
- **Important symbols/config**: `//go:build linux && ppc64le`; largely mirrors ppc64 including `SYS_UGETRLIMIT` and `syncFileRange2`.
- **Dependencies**: `syscall`, `unsafe`, ppc64le syscall constants.
- **Integration role**: LE variant support for modern Power systems while preserving common unix API.
- **Risks**: Low visibility architecture in many CI setups; generated drift can persist unnoticed.
- **Study notes**: Diff with `ppc64` should mostly be build-tag/endianness context, not API intent.

