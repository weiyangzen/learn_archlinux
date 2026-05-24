# Research: sources/base-system/systemd/src/include/override/sys/syscalls-loongarch64.txt

Source group: `group-008669-380a5ede9814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/include/override/sys/bpf.h`
- **Purpose:** Overrides `bpf()` declaration to always route through `bpf_shim`.
- **Important symbols/config:** `int bpf_shim(int cmd, union bpf_attr *attr, size_t size);` and `#define bpf bpf_shim`.
- **Dependencies/integration:** Pulls `linux/bpf.h`; expected to pair with shim implementation that likely does raw syscall fallback.
- **Risks/study notes:** Macro redirection is global for includers; verify no code depends on taking the libc symbol address directly.

## FILE: `sources/base-system/systemd/src/include/override/sys/epoll.h`
- **Purpose:** Makes `epoll_pwait2()` usable across libc versions by redirecting to a shim.
- **Important symbols/config:** `epoll_pwait2_shim(...)`, `#define epoll_pwait2 epoll_pwait2_shim`.
- **Dependencies/integration:** Includes next system `sys/epoll.h`; shim must detect runtime symbol availability and set `errno=ENOSYS` when absent.
- **Risks/study notes:** Behavioral contract is explicit ENOSYS fallback; callers must still handle kernel-side ENOSYS separately.

## FILE: `sources/base-system/systemd/src/include/override/sys/generate-syscall.py`
- **Purpose:** Generates override `sys/syscall.h` with architecture-specific numbers for a small curated syscall set.
- **Important symbols/config:** `SYSCALLS` list (`fchmodat2`, `kexec_file_load`, `open_tree_attr`, `quotactl_fd`, `removexattrat`, `setxattrat`), `DEF_TEMPLATE*`, `ARCH_CHECK`.
- **Dependencies/integration:** Consumes `syscalls-<arch>.txt` tables and writes header used by source-level overrides; wired from Meson run targets.
- **Risks/study notes:** Assumes strict input filename pattern and table format; missing/renamed arch files silently become missing mappings (`-1`) and can suppress syscall exposure.

## FILE: `sources/base-system/systemd/src/include/override/sys/ioprio.h`
- **Purpose:** Forces `ioprio_get/set` calls through compat shims.
- **Important symbols/config:** `ioprio_get_shim`, `ioprio_set_shim`, macro remaps.
- **Dependencies/integration:** Uses `linux/ioprio.h` constants/types.
- **Risks/study notes:** Macro replacement may affect third-party code included after this header.

## FILE: `sources/base-system/systemd/src/include/override/sys/kcmp.h`
- **Purpose:** Provides shimmed `kcmp()` declaration for kernels/libcs without direct wrapper support.
- **Important symbols/config:** `kcmp_shim(pid_t, pid_t, int, unsigned long, unsigned long)` and macro alias.
- **Dependencies/integration:** Depends on `linux/kcmp.h`, `sys/types.h`.
- **Risks/study notes:** Kernel support is version-gated; shim must propagate ENOSYS cleanly.

## FILE: `sources/base-system/systemd/src/include/override/sys/kexec.h`
- **Purpose:** Conditional exposure of `kexec_file_load` via shim when `__NR_kexec_file_load` exists.
- **Important symbols/config:** `HAVE_KEXEC_FILE_LOAD_SYSCALL` macro, `kexec_file_load_shim`, macro alias.
- **Dependencies/integration:** Includes `linux/kexec.h` and `sys/syscall.h` (the overridden one can supply missing `__NR_*`).
- **Risks/study notes:** Availability is architecture-dependent; code should gate on `HAVE_KEXEC_FILE_LOAD_SYSCALL`.

## FILE: `sources/base-system/systemd/src/include/override/sys/keyctl.h`
- **Purpose:** Routes key management APIs to syscall-backed shims.
- **Important symbols/config:** `keyctl_shim`, `add_key_shim`, `request_key_shim` plus macro aliases.
- **Dependencies/integration:** Uses `linux/keyctl.h` and key serial types.
- **Risks/study notes:** ABI uses unsigned long argument packing; shim correctness is architecture-sensitive.

## FILE: `sources/base-system/systemd/src/include/override/sys/mempolicy.h`
- **Purpose:** Shimmed access to NUMA mempolicy syscalls.
- **Important symbols/config:** `set_mempolicy_shim`, `get_mempolicy_shim`.
- **Dependencies/integration:** Uses `linux/mempolicy.h`.
- **Risks/study notes:** Nodemask/maxnode semantics are tricky; callers must align mask size with kernel expectations.

## FILE: `sources/base-system/systemd/src/include/override/sys/meson.build`
- **Purpose:** Build orchestration for syscall table refresh and header generation.
- **Important symbols/config:** `arch_list` (authoritative arch set), run targets `update-syscall-tables` and `update-syscall-header`.
- **Dependencies/integration:** Drives `generate-syscall.py` and external table download/update script.
- **Risks/study notes:** Arch additions require touching both `arch_list` and generator template; drift here causes incomplete header generation.

## FILE: `sources/base-system/systemd/src/include/override/sys/mman.h`
- **Purpose:** Backfills newer memfd/madvise constants on older libc headers with static_assert guards.
- **Important symbols/config:** `MFD_NOEXEC_SEAL`, `MFD_EXEC`, `MADV_GUARD_INSTALL`.
- **Dependencies/integration:** Includes next `sys/mman.h`; validates values when already defined.
- **Risks/study notes:** Wrong constant values would be caught at compile time; still requires runtime kernel support checks.

## FILE: `sources/base-system/systemd/src/include/override/sys/mount.h`
- **Purpose:** Replaces glibc `sys/mount.h` include path with a conflict-free minimal interface plus shimmed modern mount APIs.
- **Important symbols/config:** local `MNT_*` enum, declarations for `mount/umount/umount2`, shim aliases for `fsopen/fsmount/move_mount/fsconfig/open_tree/mount_setattr/open_tree_attr`.
- **Dependencies/integration:** Uses `linux/fs.h`, `linux/mount.h`, ioctl/fcntl headers; integrates new mount API regardless of libc age.
- **Risks/study notes:** This is high-impact because it redefines core mount interface; any divergence from glibc prototypes would be dangerous.

## FILE: `sources/base-system/systemd/src/include/override/sys/param.h`
- **Purpose:** Intentionally empty override to neutralize glibc `sys/param.h` macro pollution (`MIN/MAX`).
- **Important symbols/config:** No exported symbols; behavior is “include succeeds but defines nothing.”
- **Dependencies/integration:** Prevents transitive includes (e.g., from `resolv.h`) from clobbering project macros.
- **Risks/study notes:** If future libc consumers genuinely need `sys/param.h` content, this override could hide required definitions.

## FILE: `sources/base-system/systemd/src/include/override/sys/pidfd.h`
- **Purpose:** Shim coverage for pidfd syscalls and forward-compat definitions for new pidfd ioctls/structures.
- **Important symbols/config:** `pidfd_open_shim`, `pidfd_send_signal_shim`, `PIDFD_GET_*_NAMESPACE`, `struct pidfd_info`, `PIDFD_GET_INFO`.
- **Dependencies/integration:** Uses `linux/types.h`, `signal.h`, `sys/ioctl.h`; provides fallback UAPI constants when libc/kernel headers lag.
- **Risks/study notes:** Struct versioning is evolving (`SIZE_VER*` comments); any kernel/userspace layout drift is a serious ABI risk.

## FILE: `sources/base-system/systemd/src/include/override/sys/quota.h`
- **Purpose:** Adds shimmed `quotactl_fd()` for kernels supporting fd-based quota control.
- **Important symbols/config:** `quotactl_fd_shim`, macro alias.
- **Dependencies/integration:** Includes next `sys/quota.h`.
- **Risks/study notes:** Callers still need capability/fs support checks; syscall may exist but filesystem/backend may not.

## FILE: `sources/base-system/systemd/src/include/override/sys/socket.h`
- **Purpose:** Backfills newer socket options and ancillary constants absent in older libc headers.
- **Important symbols/config:** `SO_PASSPIDFD`, `SO_PEERPIDFD`, `SO_PASSRIGHTS`, `SOL_SCTP`, `SCM_SECURITY`, `SCM_PIDFD`, `SCM_MAX_FD`.
- **Dependencies/integration:** Extends next `sys/socket.h`.
- **Risks/study notes:** Numeric constants must stay synchronized with kernel UAPI; wrong values would cause subtle runtime misbehavior.

## FILE: `sources/base-system/systemd/src/include/override/sys/stat.h`
- **Purpose:** Makes `fchmodat2()` available through shim regardless of libc wrapper age.
- **Important symbols/config:** `fchmodat2_shim`, macro alias.
- **Dependencies/integration:** Extends next `sys/stat.h`.
- **Risks/study notes:** Requires syscall-number support from override `sys/syscall.h` on older libcs.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscall-list.txt`
- **Purpose:** Master syscall name corpus used as table keyspace for per-arch mapping files.
- **Important symbols/config:** One syscall name per line; no numbers here.
- **Dependencies/integration:** Used by syscall table update tooling and consistency of `syscalls-*.txt`.
- **Risks/study notes:** Name mismatches between this list and arch tables can silently yield “missing” entries in generated outputs.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscall.h`
- **Purpose:** Generated compatibility header that ensures selected `__NR_*` macros exist and match expected per-arch values.
- **Important symbols/config:** `systemd_NR_*` defines, architecture dispatch logic, `static_assert` checks, fallback `#define __NR_*`.
- **Dependencies/integration:** Included via override path ahead of system `sys/syscall.h`; central to shim implementations compiling on old toolchains.
- **Risks/study notes:** Generated content must be regenerated when tables change; stale header is a cross-arch correctness risk.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-alpha.txt`
- **Purpose:** Alpha syscall-name-to-number mapping source.
- **Important symbols/config:** Tab-separated `name number`; blank number means unavailable/unknown.
- **Dependencies/integration:** Consumed by `generate-syscall.py` for Alpha branches in generated header.
- **Risks/study notes:** Dense legacy namespace; missing values for modern calls (e.g., some variants) need deliberate handling.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-arc.txt`
- **Purpose:** ARC syscall mapping table.
- **Important symbols/config:** Contains ARC-specific syscalls (`arc_gettls`, etc.) plus generic Linux calls.
- **Dependencies/integration:** Input to generator for `nr_arc`.
- **Risks/study notes:** Mixed presence of time64 and legacy calls; blanks can hide unsupported wrappers if not audited.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-arm.txt`
- **Purpose:** 32-bit ARM syscall mapping table.
- **Important symbols/config:** Includes ARM-private entries (`breakpoint`, `cacheflush`, TLS syscalls) and modern additions.
- **Dependencies/integration:** Feeds `nr_arm` in generated compat header.
- **Risks/study notes:** EABI/OABI historical differences are implicit; verify numbers against target ABI assumptions.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-arm64.txt`
- **Purpose:** AArch64 syscall mapping table.
- **Important symbols/config:** Mostly aligned with other “new” arch layouts (e.g., many numbers match riscv64/loongarch64).
- **Dependencies/integration:** Feeds `nr_arm64`.
- **Risks/study notes:** Some entries intentionally blank; ensure generated fallback logic for targeted syscalls remains complete.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-i386.txt`
- **Purpose:** x86 32-bit syscall mapping table.
- **Important symbols/config:** Includes legacy x86-only interfaces (`socketcall`, `oldstat`, `vm86`, etc.).
- **Dependencies/integration:** Feeds `nr_i386` for generated `systemd_NR_*`.
- **Risks/study notes:** Legacy multiplexed syscalls and compat quirks make this table high-risk for mistaken assumptions from x86_64 behavior.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-ia64.txt`
- **Purpose:** IA-64 syscall mapping table.
- **Important symbols/config:** Very large numeric range and many IA-64/legacy unique entries.
- **Dependencies/integration:** Feeds `nr_ia64`; generator may output `-1` for unsupported targeted syscalls.
- **Risks/study notes:** Niche architecture; easiest place for untested regressions in generated header logic.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-loongarch64.txt`
- **Purpose:** LoongArch64 syscall mapping table.
- **Important symbols/config:** Closely tracks modern “new-arch” numbering pattern.
- **Dependencies/integration:** Feeds `nr_loongarch64`.
- **Risks/study notes:** Newer arch support means rapid kernel evolution; keep tables updated for recently added syscalls.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-m68k.txt`
- **Purpose:** m68k syscall mapping table.
- **Important symbols/config:** Contains classic 32-bit Linux numbering plus newer syscall additions.
- **Dependencies/integration:** Feeds `nr_m68k`.
- **Risks/study notes:** Sparse maintenance ecosystem; missing/incorrect modern syscall numbers can go unnoticed.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-mips64.txt`
- **Purpose:** MIPS64 ABI syscall mapping table.
- **Important symbols/config:** Uses 5xxx-style numbering namespace.
- **Dependencies/integration:** Feeds `nr_mips64` branch in generated header.
- **Risks/study notes:** Must be paired with correct `_MIPS_SIM` dispatch; wrong ABI branch yields incorrect syscall numbers.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-mips64n32.txt`
- **Purpose:** MIPS N32 ABI syscall mapping table.
- **Important symbols/config:** Uses 6xxx-style numbering; includes explicit time64 entries.
- **Dependencies/integration:** Feeds `nr_mips64n32`.
- **Risks/study notes:** N32 is especially easy to misconfigure; verify build flags and ABI detection macros.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-mipso32.txt`
- **Purpose:** MIPS O32 ABI syscall mapping table.
- **Important symbols/config:** Uses 4xxx-style numbering.
- **Dependencies/integration:** Feeds `nr_mipso32`.
- **Risks/study notes:** Old ABI with many compat-only interfaces; high chance of partial coverage for modern syscalls.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-parisc.txt`
- **Purpose:** PA-RISC syscall mapping table.
- **Important symbols/config:** Includes parisc-specific numbering and targeted modern syscalls.
- **Dependencies/integration:** Feeds `nr_parisc`.
- **Risks/study notes:** Architecture uncommon in CI; table correctness depends heavily on periodic refresh.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-powerpc.txt`
- **Purpose:** PowerPC 32-bit syscall mapping table.
- **Important symbols/config:** Contains PPC-specific historical entries (`rtas`, `subpage_prot`, etc.).
- **Dependencies/integration:** Feeds `nr_powerpc`.
- **Risks/study notes:** Divergence between ppc32 and ppc64 tables should be audited when adding syscalls.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-powerpc64.txt`
- **Purpose:** PowerPC64 syscall mapping table.
- **Important symbols/config:** Similar to ppc32 but with 64-bit ABI differences and some blank legacy slots.
- **Dependencies/integration:** Also feeds `nr_powerpc` in generator (shared branch for `__powerpc__`).
- **Risks/study notes:** Shared preprocessor branch means ABI distinctions rely on table values and libc/kernel headers, not separate macro branching.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-riscv32.txt`
- **Purpose:** RISC-V 32-bit syscall mapping table.
- **Important symbols/config:** Many legacy entries intentionally blank; includes explicit `riscv_flush_icache` and `riscv_hwprobe`.
- **Dependencies/integration:** Feeds `nr_riscv32`.
- **Risks/study notes:** Sparse legacy coverage is expected; confirm required modern syscalls exist for target features.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-riscv64.txt`
- **Purpose:** RISC-V 64-bit syscall mapping table.
- **Important symbols/config:** Similar structure to arm64/loongarch64 modern layout.
- **Dependencies/integration:** Feeds `nr_riscv64`.
- **Risks/study notes:** Keep aligned with kernel additions; this arch rapidly acquires new syscalls in recent kernels.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-s390.txt`
- **Purpose:** s390 (31-bit) syscall mapping table.
- **Important symbols/config:** Includes s390-specific calls (`s390_*`) and compat numbering.
- **Dependencies/integration:** Feeds `nr_s390`.
- **Risks/study notes:** Distinct from s390x; ensure correct target macro selects right table-generated values.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-s390x.txt`
- **Purpose:** s390x syscall mapping table.
- **Important symbols/config:** 64-bit s390 mapping with dedicated values for `set*id` family and others.
- **Dependencies/integration:** Also routed by generator under `__s390__` branch.
- **Risks/study notes:** Shared `__s390__` branch for both s390/s390x can mask ABI-specific edge cases if tables drift.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-sh.txt`
- **Purpose:** SuperH syscall mapping table.
- **Important symbols/config:** Includes SH-specific historical layout and newer syscall numbers.
- **Dependencies/integration:** Feeds `nr_sh`.
- **Risks/study notes:** Some calls blank (e.g., `clone3` absent); feature code should tolerate ENOSYS/unavailability.

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-sparc.txt`
- **Purpose:** SPARC syscall mapping table.
- **Important symbols/config:** Includes SPARC-specific legacy entries and nonuniform numbering.
- **Dependencies/integration:** Feeds `nr_sparc`.
- **Risks/study notes:** Legacy-heavy architecture; table freshness is important for newer syscalls (e.g., `open_tree_attr`, `setxattrat`).

## FILE: `sources/base-system/systemd/src/include/override/sys/syscalls-x86_64.txt`
- **Purpose:** x86_64 syscall mapping table (likely most commonly exercised).
- **Important symbols/config:** Modern syscall numbers for targeted shims (`fchmodat2=452`, `open_tree_attr=467`, `quotactl_fd=443`, etc.).
- **Dependencies/integration:** Feeds `nr_x86_64`; generated header adds x32 bit handling in `__ILP32__` mode.
- **Risks/study notes:** x32 compatibility path is easy to miss in testing; verify generated OR with `0x40000000` when relevant.

## FILE: `sources/base-system/systemd/src/include/override/sys/wait.h`
- **Purpose:** Backfills `P_PIDFD` for older libc.
- **Important symbols/config:** `#define P_PIDFD 3` with static_assert if pre-defined.
- **Dependencies/integration:** Extends next `sys/wait.h`; supports pidfd-aware wait APIs.
- **Risks/study notes:** Constant-value assertion protects against header mismatch.

## FILE: `sources/base-system/systemd/src/include/override/sys/xattr.h`
- **Purpose:** Ensures `struct xattr_args` availability and adds shimmed `setxattrat/removexattrat`.
- **Important symbols/config:** Include ordering (`linux/xattr.h` before `sys/xattr.h`), `setxattrat_shim`, `removexattrat_shim`.
- **Dependencies/integration:** Tied to kernel v6.13 syscalls and generated `__NR_setxattrat/__NR_removexattrat` support.
- **Risks/study notes:** Header include order is critical; reversing order can hide required struct definitions and break build.

