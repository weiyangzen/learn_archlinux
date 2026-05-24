# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64le.go

Source group: `group-028122-9d08c922d626`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux.go`
- **Purpose:** Primary generated Linux syscall shim set for `golang.org/x/sys/unix`; exposes low-level wrappers used by higher-level Unix APIs.
- **Important symbols/config:** Linux-only build tag; wrappers around `Syscall/RawSyscall/Syscall6`; conversion helpers `BytePtrFromString`, `errnoErr`, `_zero`; broad coverage (fs/path, mount/ns, process, signal, keyring, xattr, memory, pidfd, io, timers).
- **Dependencies:** `syscall`, `unsafe`, syscall number constants (`SYS_*`), and package-local structs (`Timespec`, `OpenHow`, `Statx_t`, etc.).
- **Integration role:** Core portability layer for container/runtime operations (mount/unshare/setns/pidfd/statx/openat2) in vendored Buildah dependencies.
- **Risks:** Generated file should not be hand-edited; unsafe pointer use and slice-to-pointer patterns are sensitive; kernel-version gaps (`ENOSYS`) for newer syscalls (`openat2`, `mount_setattr`, `pidfd_*`, `mseal`, `cachestat`).
- **Study notes:** Treat as ABI contract code; focus analysis on caller-side validation, flags, and fallback behavior rather than logic here.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_386.go`
- **Purpose:** 32-bit x86 Linux syscall wrappers that handle 64-bit argument splitting/packing.
- **Important symbols/config:** Build tag `linux && 386`; uses `-l32` generation; explicit high/low word handling (`off>>32`, `len>>32`), 64-bit return reconstruction in `Tee`.
- **Dependencies:** Same syscall/unsafe base plus 386-specific syscall constants (`*_32`, `*64` variants).
- **Integration role:** Enables legacy 386 builds of the unix package with correct 32-bit ABI marshaling.
- **Risks:** Incorrect hi/lo ordering would corrupt offsets/lengths; old syscalls (`FCHOWN32`, `STAT64`) tie behavior to legacy kernel ABI.
- **Study notes:** Compare any 64-bit-sensitive wrappers against amd64 implementation when debugging cross-arch discrepancies.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_amd64.go`
- **Purpose:** amd64-specific syscall wrappers with native 64-bit argument passing.
- **Important symbols/config:** Build tag `linux && amd64`; includes socket syscalls and extras like `MemfdSecret`, `kexecFileLoad`, `Getrlimit`.
- **Dependencies:** `syscall`, `unsafe`, amd64 syscall table (`SYS_NEWFSTATAT`, `SYS_MMAP`, etc.).
- **Integration role:** Default path on most Buildah host environments; high-impact for networking, filesystems, and process control.
- **Risks:** Kernel feature variance still applies (`memfd_secret`, `kexec_file_load`); direct syscall usage bypasses libc safety layers.
- **Study notes:** Good baseline file for understanding intended Linux wrapper behavior before checking other arches.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_arm.go`
- **Purpose:** 32-bit ARM Linux syscall wrappers with ARM ABI-specific argument layouts.
- **Important symbols/config:** Build tag `linux && arm`; generated with `-l32 -arm`; 64-bit args often split with padding slot patterns (e.g., `pread/pwrite`).
- **Dependencies:** ARM syscall numbers and legacy `*_32`/`*64` forms.
- **Integration role:** Supports armv7-style container hosts/build targets.
- **Risks:** ABI calling-convention subtleties (argument alignment) can break large-offset IO if mismatched; older kernel syscall variants.
- **Study notes:** Validate offset/length packing patterns first when diagnosing ARM-only IO bugs.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_arm64.go`
- **Purpose:** arm64 syscall wrappers with native 64-bit conventions.
- **Important symbols/config:** Build tag `linux && arm64`; notable difference: `EpollWait` uses `SYS_EPOLL_PWAIT` syscall number.
- **Dependencies:** arm64 syscall table and common unix types.
- **Integration role:** Primary path for modern ARM servers/devices running container workloads.
- **Risks:** Semantic drift if syscall number differences are misunderstood (epoll variant mapping); kernel capability gaps for newer calls.
- **Study notes:** Check syscall-number mapping per arch before assuming identical implementation names mean identical kernel entry points.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_loong64.go`
- **Purpose:** loong64 Linux syscall wrappers.
- **Important symbols/config:** Build tag `linux && loong64`; mostly mirrors other 64-bit ports; includes standard fs/net/time wrappers.
- **Dependencies:** loong64 syscall constants and shared unix structs.
- **Integration role:** Extends vendored unix portability to LoongArch environments.
- **Risks:** Less common architecture may have lower test coverage in downstream projects; syscall support parity may lag.
- **Study notes:** Treat as parity port; verify feature availability in runtime via error handling rather than assumptions.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_mips.go`
- **Purpose:** 32-bit MIPS syscall wrappers with endianness/word-order-aware packing.
- **Important symbols/config:** Build tag `linux && mips`; uses `Syscall9` for some calls (`Fadvise`, `SyncFileRange`); high/low word order differs from little-endian ports.
- **Dependencies:** mips-specific syscall ABI and constants.
- **Integration role:** Supports big-endian 32-bit MIPS targets.
- **Risks:** Highest ABI fragility: word-order mistakes for 64-bit args/returns can silently misbehave; niche arch testing is typically sparse.
- **Study notes:** Always compare with `mipsle` to isolate endianness-driven argument ordering differences.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64.go`
- **Purpose:** 64-bit big-endian MIPS syscall wrappers.
- **Important symbols/config:** Build tag `linux && mips64`; includes both common wrappers and arch-specific `fstat/fstatat/lstat/stat` internal forms.
- **Dependencies:** mips64 syscall table, `unsafe`, shared unix types.
- **Integration role:** 64-bit MIPS support path in x/sys portability layer.
- **Risks:** Mixed use of exported vs internal stat wrapper names can confuse maintenance; endian-specific ABI assumptions remain relevant.
- **Study notes:** Distinguish public wrappers (`Fstat`) from lower-level internal ones (`fstat`) when tracing call chains.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_mips64le.go`
- **Purpose:** 64-bit little-endian MIPS syscall wrappers.
- **Important symbols/config:** Build tag `linux && mips64le`; largely parallel to `mips64` with LE ABI expectations.
- **Dependencies:** mips64le syscall constants and shared unix package types.
- **Integration role:** Enables MIPS64 LE platform compatibility.
- **Risks:** Cross-file confusion with `mips64` can introduce endianness regressions if regenerated incorrectly.
- **Study notes:** Review alongside `mips64` for parity; differences should be ABI-level, not semantic.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_mipsle.go`
- **Purpose:** 32-bit little-endian MIPS syscall wrappers.
- **Important symbols/config:** Build tag `linux && mipsle`; `Syscall9` used for packed 64-bit calls; LE hi/lo ordering differs from `mips`.
- **Dependencies:** mipsle syscall ABI and common helpers.
- **Integration role:** Completes 32-bit MIPS little-endian support.
- **Risks:** 64-bit parameter packing/order bugs are a key failure mode; niche platform testing risk remains high.
- **Study notes:** For file-range/sync bugs, inspect `syncFileRange2` and `pread/pwrite` argument layouts first.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc.go`
- **Purpose:** 32-bit PowerPC syscall wrappers.
- **Important symbols/config:** Build tag `linux && ppc`; extensive 64-bit split handling for offsets/lengths; uses older `*64` stat syscalls.
- **Dependencies:** ppc syscall constants and shared unix internals.
- **Integration role:** Legacy PowerPC support for filesystem/network/process primitives.
- **Risks:** ABI split logic and big-endian behavior can diverge from expectations built on amd64; older syscall variants.
- **Study notes:** Use as reference for big-endian 32-bit behavior when validating portability patches.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc64.go`
- **Purpose:** 64-bit PowerPC (big-endian) syscall wrappers.
- **Important symbols/config:** Build tag `linux && ppc64`; includes `syncFileRange2` and `kexecFileLoad`; uses `SYS_UGETRLIMIT`.
- **Dependencies:** ppc64 syscall table and common types.
- **Integration role:** 64-bit PPC backend for generic unix API calls.
- **Risks:** Big-endian data interpretation issues can still surface despite 64-bit ABI simplicity; kernel feature variability.
- **Study notes:** Check `UGETRLIMIT`/`syncFileRange2` specifics when comparing with amd64 behavior.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsyscall_linux_ppc64le.go`
- **Purpose:** 64-bit PowerPC little-endian syscall wrappers.
- **Important symbols/config:** Build tag `linux && ppc64le`; near-parity with `ppc64` but LE architecture target.
- **Dependencies:** ppc64le syscall constants and shared unix package machinery.
- **Integration role:** Supports modern little-endian PowerPC environments used in some enterprise/container platforms.
- **Risks:** Cross-arch parity drift between `ppc64` and `ppc64le` during regeneration; uncommon CI coverage.
- **Study notes:** Differences vs `ppc64` should remain ABI/arch-table level; semantic mismatches are likely regressions.

