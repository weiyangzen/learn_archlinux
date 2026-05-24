# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64le.go

Source group: `group-035861-299fa8afba5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux.go`
- **Purpose:** Core Linux syscall glue for `golang.org/x/sys/unix`; exposes a very broad set of wrappers (FS, process, namespace, mount, keyring, memory, polling, pidfd, xattr, etc.).
- **Important symbols/config:** Generated file (`mkmerge`), `//go:build linux`; heavy use of `Syscall`, `Syscall6`, `RawSyscall`, `errnoErr`, `BytePtrFromString`, `_zero`, and many Linux types (`Timespec`, `OpenHow`, `MountAttr`, `Siginfo`, etc.).
- **Dependencies:** `syscall`, `unsafe`, plus internal package constants/types (`SYS_*`, `_C_int`, structs).
- **Integration role:** Base implementation layer that higher-level `unix` APIs call; this is the main portability anchor used by Podman’s vendored syscall path.
- **Risks:** Unsafe pointer/length handling, kernel-version syscall availability (`ENOSYS`), privileged syscalls (mount, setns, unshare, keyctl, ptrace) with capability/LSM constraints, and generated-code drift if upstream `x/sys` updates.
- **Study notes:** Treat as ABI boundary, not business logic. Behavioral meaning usually lives in callers and kernel docs; compare with `syscall_linux*.go` source templates for intent.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_386.go`
- **Purpose:** 32-bit x86 Linux syscall wrappers needing 386 ABI argument packing.
- **Important symbols/config:** `//go:build linux && 386`; split 64-bit args/results across registers (`off>>32`, `len>>32`, `Tee` recombines `r1/r0`).
- **Dependencies:** Same syscall helper layer + 386-specific `SYS_*` constants (e.g., `*_32`, `*64` variants).
- **Integration role:** Ensures old/32-bit x86 builds can use the same `unix` API surface.
- **Risks:** High/low word ordering bugs are easy to introduce/regress; legacy syscalls may behave differently across kernels.
- **Study notes:** Cross-check against amd64 equivalents when debugging strange offset/length issues.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_amd64.go`
- **Purpose:** amd64-specific wrappers for calls requiring architecture-specific signatures.
- **Important symbols/config:** `//go:build linux && amd64`; straightforward 64-bit passing; includes networking primitives (`socket`, `recvmsg`, etc.), `mmap`, `kexecFileLoad`, `MemfdSecret`.
- **Dependencies:** `syscall`, `unsafe`, shared unix constants/types.
- **Integration role:** Primary fast-path syscall backend for most Linux container hosts.
- **Risks:** Privileged calls (`iopl`, `ioperm`, `kexec`) may fail in containers; direct syscall surface can expose subtle errno differences vs libc behavior.
- **Study notes:** Good baseline/reference implementation when comparing with 32-bit or exotic arch files.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_arm.go`
- **Purpose:** 32-bit ARM wrappers with ARM ABI-specific packing.
- **Important symbols/config:** `//go:build linux && arm`; split 64-bit offsets with ARM-specific argument slot positions; includes `armSyncFileRange`.
- **Dependencies:** Same helper stack, ARM `SYS_*` mappings.
- **Integration role:** Enables Podman/vendor code on ARMv7-class systems.
- **Risks:** ABI slot alignment differences can break pread/pwrite/truncate semantics if generated mappings are wrong.
- **Study notes:** Verify argument ordering against kernel ARM syscall ABI when diagnosing corrupt offsets.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_arm64.go`
- **Purpose:** arm64 syscall wrappers for Linux.
- **Important symbols/config:** `//go:build linux && arm64`; notable `EpollWait` uses `SYS_EPOLL_PWAIT` path; includes socket/mmap/kexec/memfd secret support.
- **Dependencies:** Shared unix syscall helpers and arm64 constants.
- **Integration role:** Main backend for modern ARM servers/edge nodes running container workloads.
- **Risks:** Feature skew across kernels (especially newer syscalls) and privilege-gated operations.
- **Study notes:** If epoll behavior differs from amd64, start with the `EPOLL_PWAIT` syscall mapping difference.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_loong64.go`
- **Purpose:** loong64 Linux wrappers, similar shape to other 64-bit ports.
- **Important symbols/config:** `//go:build linux && loong64`; uses `SYS_EPOLL_PWAIT` for `EpollWait`.
- **Dependencies:** Common helper symbols plus loong64 syscall numbers.
- **Integration role:** Extends x/sys portability to LoongArch targets.
- **Risks:** Less battle-tested architecture path; kernel/userspace maturity can expose corner-case errno/ABI issues.
- **Study notes:** Compare against arm64 for structure; differences are mostly syscall-number/arch coverage.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_mips.go`
- **Purpose:** 32-bit MIPS wrappers with endianness/ABI-aware packing.
- **Important symbols/config:** `//go:build linux && mips`; 64-bit args often passed as high/low in MIPS-specific order; uses `Syscall9` for some calls (`Fadvise`, `SyncFileRange`).
- **Dependencies:** Shared helpers + MIPS syscall constants.
- **Integration role:** Supports legacy/embedded MIPS targets.
- **Risks:** Highest ABI fragility: word-order differences (`mask>>32` first in places), `Syscall9` paths, and offset packing bugs.
- **Study notes:** Always inspect both mips and mipsle implementations when triaging data-offset anomalies.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64.go`
- **Purpose:** 64-bit MIPS wrappers.
- **Important symbols/config:** `//go:build linux && mips64`; mostly 64-bit direct passing; includes extra low-level `fstat/fstatat/lstat/stat` with internal `stat_t`.
- **Dependencies:** Common helpers/types + mips64 constants.
- **Integration role:** 64-bit MIPS portability layer for `unix` package.
- **Risks:** Dual stat wrapper sets (`Stat_t` vs internal `stat_t`) can confuse debugging/type expectations.
- **Study notes:** Distinguish exported-friendly wrappers from internal ABI adapters when reading call chains.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64le.go`
- **Purpose:** 64-bit little-endian MIPS variant of mips64 wrappers.
- **Important symbols/config:** `//go:build linux && mips64le`; structurally near-identical to mips64 with LE target build tag.
- **Dependencies:** Same core helper stack, LE syscall numbering.
- **Integration role:** Little-endian MIPS64 portability for vendored unix APIs.
- **Risks:** Endianness-specific kernel ABI assumptions; parity drift vs mips64 file during regeneration.
- **Study notes:** Diff against mips64 for any accidental divergence beyond build tag/syscall constants.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_mipsle.go`
- **Purpose:** 32-bit little-endian MIPS syscall wrappers.
- **Important symbols/config:** `//go:build linux && mipsle`; split 64-bit args with LE order (`offset`, `offset>>32`), includes `syncFileRange2`.
- **Dependencies:** Shared syscall helpers + mipsle constants.
- **Integration role:** Embedded/legacy mipsle support path.
- **Risks:** Same 32-bit packing hazards as mips, plus endianness-specific argument order bugs.
- **Study notes:** Validate with mips big-endian file to ensure intended hi/lo inversion is preserved.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc.go`
- **Purpose:** 32-bit PowerPC Linux wrappers.
- **Important symbols/config:** `//go:build linux && ppc`; explicit high/low splitting for many 64-bit args/results.
- **Dependencies:** Standard syscall helper primitives + ppc constants.
- **Integration role:** Keeps `unix` API usable on 32-bit PPC environments.
- **Risks:** 32-bit ABI packing mistakes, especially `pread/pwrite/truncate` and fanotify mask word order.
- **Study notes:** Use ppc64 as semantic reference; expect only ABI/constant differences.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc64.go`
- **Purpose:** 64-bit PowerPC wrappers.
- **Important symbols/config:** `//go:build linux && ppc64`; direct 64-bit argument paths; includes both FS/network/time families and `syncFileRange2`.
- **Dependencies:** Shared helpers with ppc64 syscall constants.
- **Integration role:** Primary PPC64 syscall adapter for vendored `x/sys/unix`.
- **Risks:** `Getrlimit` uses `SYS_UGETRLIMIT` on this arch; kernel compatibility details may differ from amd64 expectations.
- **Study notes:** Watch for arch-specific syscall IDs despite familiar function names.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc64le.go`
- **Purpose:** 64-bit little-endian PowerPC variant.
- **Important symbols/config:** `//go:build linux && ppc64le`; mostly mirrors ppc64 with LE target.
- **Dependencies:** Same helper layer + ppc64le syscall mapping.
- **Integration role:** Enables ppc64le container host support through identical `unix` APIs.
- **Risks:** Potential drift from ppc64 during generator/input changes; subtle endian-related struct layout assumptions in caller code.
- **Study notes:** For regressions, diff with ppc64 first, then with amd64 for expected semantics.

