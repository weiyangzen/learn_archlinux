# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64le.go

Source group: `group-037157-b14de8b6a71e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `zsyscall_linux.go`
- **Purpose:** Main Linux syscall glue for `golang.org/x/sys/unix`; generated wrappers from Go to raw Linux syscalls.
- **Important symbols/config:** `//go:build linux`, heavy use of `Syscall/RawSyscall/Syscall6`, `errnoErr`, `BytePtrFromString`, `_zero` sentinel, many wrappers (`openat2`, `mountSetattr`, `Pidfd*`, `Statx`, `CloseRange`, `Mseal`, etc.).
- **Dependencies:** `syscall`, `unsafe`, and many unix package types (`Timespec`, `OpenHow`, `MountAttr`, `Siginfo`, `Iovec`, `Statx_t`, etc.).
- **Integration role:** Core portability layer used by higher-level unix/runc code so runtime logic calls Go functions, not raw syscall numbers directly.
- **Risks:** Generated file (manual edits lost), unsafe pointer/slice boundary handling, kernel-feature mismatch (`ENOSYS` on older kernels), and subtle behavior differences across syscalls.
- **Study notes:** Treat this as ABI contract code, not business logic; focus on call signatures and errno propagation paths.

### `zsyscall_linux_386.go`
- **Purpose:** Linux `386`-specific syscall wrappers with 32-bit ABI packing.
- **Important symbols/config:** `//go:build linux && 386`; uses `*_32` syscall variants (`SYS_FCHOWN32`, `SYS_GETUID32`, etc.), 64-bit args split into hi/lo words.
- **Dependencies:** Same syscall helpers plus 386-specific syscall constants.
- **Integration role:** Ensures runc/vendor code compiles and behaves on 32-bit x86 Linux.
- **Risks:** High chance of bugs if 64-bit split ordering is wrong; legacy syscall variants can diverge from newer arches.
- **Study notes:** Compare with `amd64` file to understand which wrappers differ only because of ABI.

### `zsyscall_linux_amd64.go`
- **Purpose:** Linux `amd64` syscall wrappers for x86_64 ABI.
- **Important symbols/config:** `//go:build linux && amd64`; includes socket ops (`accept4`, `bind`, `sendmsg`), file ops, `MemfdSecret`, `kexecFileLoad`.
- **Dependencies:** Shared unix helpers/types; amd64 syscall table naming (e.g., `SYS_NEWFSTATAT`).
- **Integration role:** Primary architecture path for most Linux container runtime deployments.
- **Risks:** Kernel-version dependent syscalls (`MemfdSecret`, `kexec_file_load`) may fail at runtime even though compile succeeds.
- **Study notes:** Good baseline reference when diffing other arch files.

### `zsyscall_linux_arm.go`
- **Purpose:** Linux `arm` (32-bit) wrappers with ARM ABI-specific argument layout.
- **Important symbols/config:** `//go:build linux && arm`; 64-bit arg splitting patterns, `armSyncFileRange`, `SYS_FSTAT64`/`SYS_LSTAT64` usage.
- **Dependencies:** Same shared helpers + ARM syscall constants.
- **Integration role:** Enables runc unix calls on 32-bit ARM systems.
- **Risks:** 64-bit split/order bugs and old syscall-number differences are common cross-arch pitfalls.
- **Study notes:** Check `pread/pwrite/truncate` forms carefully; they differ from amd64/arm64 calling shapes.

### `zsyscall_linux_arm64.go`
- **Purpose:** Linux `arm64` syscall wrappers.
- **Important symbols/config:** `//go:build linux && arm64`; notable `EpollWait` mapped to `SYS_EPOLL_PWAIT`, plus modern syscall set (`MemfdSecret`, `kexecFileLoad`).
- **Dependencies:** Shared unix syscall helpers/types and arm64 syscall constants.
- **Integration role:** Supports AArch64 container-runtime builds (common in cloud/edge ARM servers).
- **Risks:** Semantic mismatch risk where wrapper name (`EpollWait`) uses different underlying syscall than other arches.
- **Study notes:** When debugging epoll behavior on arm64, verify this mapping first.

### `zsyscall_linux_loong64.go`
- **Purpose:** Linux `loong64` syscall wrappers.
- **Important symbols/config:** `//go:build linux && loong64`; mostly follows 64-bit pattern similar to arm64/mips64.
- **Dependencies:** Standard unix helpers with loong64 syscall constants.
- **Integration role:** Extends vendor unix compatibility to LoongArch Linux.
- **Risks:** Less battle-tested ecosystem; syscall coverage or runtime-path testing may be thinner.
- **Study notes:** Use amd64 as conceptual baseline, then inspect loong64-specific deltas.

### `zsyscall_linux_mips.go`
- **Purpose:** Linux `mips` (32-bit) wrappers with MIPS-specific word ordering.
- **Important symbols/config:** `//go:build linux && mips`; many calls use `Syscall9`; big-endian style hi/lo ordering appears in 64-bit argument packing.
- **Dependencies:** Shared helpers + mips syscall table.
- **Integration role:** Compatibility path for 32-bit MIPS targets.
- **Risks:** Endianness and split-argument ordering errors are the key hazard.
- **Study notes:** For any data corruption/offset bug on mips, inspect these split argument wrappers first.

### `zsyscall_linux_mips64.go`
- **Purpose:** Linux `mips64` wrappers.
- **Important symbols/config:** `//go:build linux && mips64`; includes additional internal stat wrappers (`fstat`, `fstatat`, `lstat`, `stat` on `stat_t`), plus standard network/file wrappers.
- **Dependencies:** Shared helpers/types + mips64 syscall constants.
- **Integration role:** 64-bit MIPS compatibility for unix package consumers.
- **Risks:** Dual stat-wrapper families (`Stat_t` vs internal `stat_t`) can be confusing during maintenance/debugging.
- **Study notes:** Track exported vs internal stat conversion path in adjacent files when investigating stat bugs.

### `zsyscall_linux_mips64le.go`
- **Purpose:** Linux `mips64le` wrappers.
- **Important symbols/config:** `//go:build linux && mips64le`; similar surface to `mips64` but little-endian target; no trailing `Alarm` wrapper in this generated variant.
- **Dependencies:** Same shared unix helper stack.
- **Integration role:** Enables little-endian 64-bit MIPS support.
- **Risks:** Easy to assume parity with `mips64`; generation command/options can produce small but important API differences.
- **Study notes:** Always diff against sibling arch file before adding/changing syscall wrappers.

### `zsyscall_linux_mipsle.go`
- **Purpose:** Linux `mipsle` (32-bit little-endian) wrappers.
- **Important symbols/config:** `//go:build linux && mipsle`; `Syscall9` and 64-bit split argument patterns; includes `syncFileRange2`.
- **Dependencies:** Shared unix internals + mipsle syscall numbering.
- **Integration role:** 32-bit MIPS little-endian compatibility path.
- **Risks:** 32-bit offset packing and endian-sensitive ordering bugs remain primary concern.
- **Study notes:** Compare directly with `mips` for ordering differences; function names can look identical while arg layout differs.

### `zsyscall_linux_ppc.go`
- **Purpose:** Linux `ppc` (32-bit PowerPC) wrappers.
- **Important symbols/config:** `//go:build linux && ppc`; 64-bit args often split, uses `SYS_*64` variants for stat/truncate paths.
- **Dependencies:** Standard syscall helper stack plus ppc constants.
- **Integration role:** Supports legacy 32-bit PowerPC platforms.
- **Risks:** ABI split issues and older syscall variant behavior differences.
- **Study notes:** Validate offset/order in `pread/pwrite/truncate/ftruncate` during low-level debugging.

### `zsyscall_linux_ppc64.go`
- **Purpose:** Linux `ppc64` wrappers.
- **Important symbols/config:** `//go:build linux && ppc64`; 64-bit ABI, includes broad socket/file/sys wrappers, `Getrlimit` via `SYS_UGETRLIMIT`.
- **Dependencies:** Shared unix helpers/types.
- **Integration role:** PowerPC 64-bit support for unix-dependent runtime code.
- **Risks:** `UGETRLIMIT` vs `GETRLIMIT` differences can affect assumptions during cross-arch behavior comparisons.
- **Study notes:** If resource-limit behavior differs by arch, check this syscall mapping first.

### `zsyscall_linux_ppc64le.go`
- **Purpose:** Linux `ppc64le` wrappers.
- **Important symbols/config:** `//go:build linux && ppc64le`; very close to `ppc64`, including `SYS_UGETRLIMIT` and `syncFileRange2`.
- **Dependencies:** Same shared unix syscall helper ecosystem.
- **Integration role:** Little-endian PowerPC 64-bit support in vendored unix layer.
- **Risks:** Near-duplicate files can hide subtle divergence over time after regeneration updates.
- **Study notes:** Treat `ppc64`/`ppc64le` as paired files; review together during upgrades.

