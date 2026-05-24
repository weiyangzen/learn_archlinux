# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/libBrokenLocale.abilist

Source group: `group-003121-063827e2c61d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/Makefile`
- **Purpose:** Per-subdir build override for MIPS64 `sigaction.c` warning behavior.
- **Important symbols/config:** `CFLAGS-sigaction.c += -Wno-error` under `subdir=signal` and `subdir=nptl`.
- **Dependencies:** Glibc make fragment mechanism (`subdir`, per-file CFLAGS).
- **Integration role:** Prevents build break from `sigaction.c` static asm helper warning (`'restore_rt' used but never defined`) being promoted to error.
- **Risks:** Masks real issues in that file; warning remains but no hard fail.
- **Study notes:** Track whether upstream asm/C linkage warning is still needed on modern compilers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/configure`
- **Purpose:** Generated configure fragment for this sysdeps leaf.
- **Important symbols/config:** `ldd_rewrite_script=$dir/ldd-rewrite.sed`.
- **Dependencies:** Autoconf output from `configure.ac`.
- **Integration role:** Wires architecture-specific `ldd` rewrite behavior into build configuration.
- **Risks:** Generated file; manual edits are lost.
- **Study notes:** Real source of truth is `configure.ac`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/configure.ac`
- **Purpose:** Autoconf input fragment for MIPS64 Linux sysdeps.
- **Important symbols/config:** `GLIBC_PROVIDES`; `ldd_rewrite_script=$dir/ldd-rewrite.sed`.
- **Dependencies:** Top-level aclocal/autoconf macros.
- **Integration role:** Ensures configure sets the MIPS64-specific ldd rewrite script.
- **Risks:** Small fragment; breakage likely only via path/macro mismatch.
- **Study notes:** Changes here require regenerating `configure`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/fxstat64.c`
- **Purpose:** Implements `__fxstat64` via kernel `fstat` + conversion.
- **Important symbols/config:** `INLINE_SYSCALL_CALL(fstat, fd, &kbuf)`, `__xstat64_conv`.
- **Dependencies:** `kernel_stat.h`, `sysdep.h`, `xstatconv.h`.
- **Integration role:** ABI-facing stat wrapper translating kernel layout to libc `stat64`.
- **Risks:** Conversion/version mismatch can cause wrong field interpretation.
- **Study notes:** Compare with `xstat64`/`lxstat64` for shared pattern.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/fxstatat.c`
- **Purpose:** Implements `__fxstatat` using `newfstatat`.
- **Important symbols/config:** `INLINE_SYSCALL_CALL(newfstatat, ...)`, `__xstat_conv`.
- **Dependencies:** `fcntl.h` flags semantics; kernel stat conversion helpers.
- **Integration role:** Handles fd-relative stat path API with versioned conversion.
- **Risks:** Flag handling correctness depends entirely on syscall passthrough and converter behavior.
- **Study notes:** Non-64 variant uses `struct stat`, not `stat64`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/fxstatat64.c`
- **Purpose:** `__fxstatat64` implementation with explicit version gate.
- **Important symbols/config:** Accepts only `vers == _STAT_VER_LINUX`; otherwise `EINVAL`.
- **Dependencies:** `newfstatat` syscall and `__xstat64_conv`.
- **Integration role:** Enforces supported stat ABI version for 64-bit path.
- **Risks:** Caller using unexpected `vers` gets hard failure; compatibility-sensitive.
- **Study notes:** Double semicolon in syscall line is harmless style artifact.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/getdents64.c`
- **Purpose:** `__getdents64` with direct syscall and fallback emulation via `getdents`.
- **Important symbols/config:** `getdents64_supported` atomic cache; `INT_MAX` cap; fallback buffer `KBUF_SIZE=1024`; `ALIGN_UP`; `__lseek64` rewind.
- **Dependencies:** dirent layouts, syscall macros, atomics, `offsetof`, MIPS ABI width (`_MIPS_SIM`).
- **Integration role:** Shields userspace from kernel gap (MIPS n64 kernels before 3.10 lacking `getdents64`).
- **Risks:** Fallback path complexity: record-size translation, buffer overflow edge (`EINVAL`), offset rewind correctness, async-signal-safe constraints.
- **Study notes:** Key file for compatibility behavior and performance tradeoff on old kernels.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/ipc_priv.h`
- **Purpose:** MIPS64 specialization for old SysV IPC permission type widths.
- **Important symbols/config:** `__OLD_IPC_ID_TYPE int`, `__OLD_IPC_MODE_TYPE int`.
- **Dependencies:** Includes generic Linux IPC private header afterward.
- **Integration role:** Sets ABI-relevant legacy IPC struct field types before shared logic.
- **Risks:** Wrong type widths would break old IPC command compatibility.
- **Study notes:** Tiny but ABI-critical preprocessor shim.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/kstat_cp.h`
- **Purpose:** Inline conversion from `kernel_stat` to libc `stat`/`__stat64_t64`.
- **Important symbols/config:** `__cp_kstat_stat`, `__cp_kstat_stat64_t64`; range checks with `in_*_range`; returns `-EOVERFLOW`.
- **Dependencies:** `kernel_stat.h`, libc struct layouts/padding fields.
- **Integration role:** Central bridge from kernel ABI to user ABI for stat-family wrappers.
- **Risks:** Padding/field mapping drift can cause subtle ABI corruption; overflow checks must match type semantics.
- **Study notes:** Good place to audit Y2038/time64 and struct layout assumptions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/ldd-rewrite.sed`
- **Purpose:** Rewrites `RTLDLIST` for MIPS multilib dynamic loader paths.
- **Important symbols/config:** Sed substitution inserting reordered `...lib`, `...lib32`, `...lib64` forms.
- **Dependencies:** Consumed by `ldd` script generation via configure variable.
- **Integration role:** Ensures `ldd` probes loader variants correctly on MIPS64.
- **Risks:** Regex fragility if loader path format changes.
- **Study notes:** Encodes path precedence logic in compact, opaque sed syntax.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/libBrokenLocale.abilist`
- **Purpose:** ABI symbol/version manifest for `libBrokenLocale` on this target.
- **Important symbols/config:** `GLIBC_2.0 __ctype_get_mb_cur_max F`.
- **Dependencies:** Glibc ABI test/verification tooling.
- **Integration role:** Locks exported symbol set for compatibility checks.
- **Risks:** Any accidental symbol/version drift triggers ABI regression.
- **Study notes:** Minimal library surface here.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/libdl.abilist`
- **Purpose:** ABI manifest for `libdl`.
- **Important symbols/config:** Multiple versioned `__libdl_version_placeholder` entries.
- **Dependencies:** Symbol versioning scripts/tests.
- **Integration role:** Preserves historical version nodes even after libdl merge/refactor patterns.
- **Risks:** Removing placeholders can break old binaries expecting version nodes.
- **Study notes:** Placeholders are compatibility scaffolding, not functional APIs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/libm.abilist`
- **Purpose:** Large ABI contract for `libm` exports across many GLIBC versions.
- **Important symbols/config:** Versioned symbols from `GLIBC_2.0` through newer nodes (including `_FloatN` families and newer math APIs).
- **Dependencies:** libm symbol version map, architecture availability, ABI checker.
- **Integration role:** Canonical per-arch export list preventing accidental add/remove/reversion of math symbols.
- **Risks:** Very high regression sensitivity; any symbol/version mismatch impacts binary compatibility.
- **Study notes:** Treat as generated/maintained ABI ledger; inspect diffs by version blocks, not line-by-line function semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/libnsl.abilist`
- **Purpose:** ABI manifest for NIS/YP and RPC-related `libnsl` exports.
- **Important symbols/config:** `yp_*`, `nis_*`, `xdr_*` versioned mostly at `GLIBC_2.0/2.2`.
- **Dependencies:** Legacy network naming service components.
- **Integration role:** Maintains compatibility for legacy NIS/NIS+ consumers.
- **Risks:** Legacy API surface is broad; symbol churn would break older enterprise workloads.
- **Study notes:** Useful map of still-supported historical naming-service interfaces.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/libpthread.abilist`
- **Purpose:** ABI manifest for historical `libpthread` symbol versions.
- **Important symbols/config:** Versioned `__libpthread_version_placeholder`.
- **Dependencies:** NPTL/libpthread compatibility framework.
- **Integration role:** Preserves expected version nodes despite library consolidation changes.
- **Risks:** Version node removal is ABI-breaking.
- **Study notes:** Placeholder-only file indicates compatibility bookkeeping role.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/libthread_db.abilist`
- **Purpose:** ABI manifest for thread debugging library (`libthread_db`).
- **Important symbols/config:** `td_*` APIs (thread agent, register access, TLS lookup).
- **Dependencies:** GDB/thread debugger integrations.
- **Integration role:** Stabilizes debugger-facing interface across releases.
- **Risks:** ABI drift can break debugger attach/introspection behavior.
- **Study notes:** Good index of debugger integration points for threading internals.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/libutil.abilist`
- **Purpose:** ABI manifest for `libutil`.
- **Important symbols/config:** `GLIBC_2.0 __libutil_version_placeholder`.
- **Dependencies:** Version-node compatibility machinery.
- **Integration role:** Keeps historical libutil version presence.
- **Risks:** Small file but compatibility-significant.
- **Study notes:** Placeholder mirrors libdl/libpthread pattern.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/lxstat64.c`
- **Purpose:** Implements `__lxstat64` using `lstat` syscall + conversion.
- **Important symbols/config:** `INLINE_SYSCALL_CALL(lstat, name, &kbuf)`, `__xstat64_conv`.
- **Dependencies:** kernel stat layout/conversion stack.
- **Integration role:** Symlink-aware stat64 wrapper for MIPS64.
- **Risks:** Same converter-version correctness concerns as other xstat wrappers.
- **Study notes:** Part of triad with `xstat64`/`fxstat64`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/msgctl.c`
- **Purpose:** MIPS64 wrapper selecting SysV message-control implementation behavior.
- **Important symbols/config:** Forces `SHLIB_COMPAT(...) 0`; `DEFAULT_VERSION GLIBC_2_0`; includes shared `linux/msgctl.c`.
- **Dependencies:** Shared Linux SysV IPC implementation.
- **Integration role:** Arch-specific symbol-version policy override while reusing generic code.
- **Risks:** Mis-set defaults can alter exported symbol versioning.
- **Study notes:** Pattern repeated in `semctl.c`/`shmctl.c`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/semctl.c`
- **Purpose:** MIPS64 SysV semaphore-control wrapper with version policy override.
- **Important symbols/config:** Same `SHLIB_COMPAT` disable + `DEFAULT_VERSION GLIBC_2_0`.
- **Dependencies:** Shared `linux/semctl.c`.
- **Integration role:** Delegates logic to common file, pins MIPS64 ABI default version.
- **Risks:** Version macro policy mistakes propagate to exported ABI.
- **Study notes:** Straightforward dispatch wrapper.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/shmctl.c`
- **Purpose:** MIPS64 SysV shared-memory control wrapper.
- **Important symbols/config:** `SHLIB_COMPAT` forced off; `DEFAULT_VERSION GLIBC_2_0`; includes `sysdeps/unix/sysv/linux/shmctl.c`.
- **Dependencies:** Common Linux shmctl implementation.
- **Integration role:** Same ABI-version control pattern as msgctl/semctl.
- **Risks:** Include path oddity (`<./sysdeps/...>`) is unusual but resolves in glibc build; could confuse tooling.
- **Study notes:** Check consistency with sibling wrappers when refactoring includes.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/syscall.S`
- **Purpose:** Assembly implementation of variadic `syscall(2)` for MIPS64.
- **Important symbols/config:** Argument shifting (`a0..a7`), syscall number moved to `v0`, error branch on `a3 != 0` to `__syscall_error`.
- **Dependencies:** `sysdep.h`, MIPS asm macros (`NESTED`, `REG_S/REG_L`, GP setup helpers).
- **Integration role:** Core libc entry point for raw syscalls outside generated inline wrappers.
- **Risks:** ABI register/stack mistakes here are catastrophic; unwind/CFI correctness matters for tooling.
- **Study notes:** Understand MIPS convention: `a3` indicates syscall error, `v0` carries errno/result.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/syscall_cancel.S`
- **Purpose:** Cancellation-aware syscall backend `__syscall_cancel_arch`.
- **Important symbols/config:** Checks `TCB_CANCELED_BITMASK`; labeled start/end markers; syscall path + error normalization; tail to `__syscall_do_cancel`.
- **Dependencies:** Thread descriptor constants (`descr-const.h`), GP-relative calls, MIPS ISA conditional branch variants.
- **Integration role:** Used by cancellable libc operations to honor pthread cancellation around syscalls.
- **Risks:** Racy/corrupt cancellation handling can deadlock or miss cancellation points; arch-conditional branching must stay correct.
- **Study notes:** Markers likely used by higher-level cancellation machinery for restart boundaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/sysdep.h`
- **Purpose:** MIPS64/Linux syscall macro framework for C and asm.
- **Important symbols/config:** `SYS_ify -> __NR_*`; `INTERNAL_SYSCALL{0..6}` inline asm templates; `MOVE32`; `__SYSCALL_CLOBBERS`; micromips and old-kernel restart commentary.
- **Dependencies:** Shared MIPS/Linux sysdep headers, `syscall_types.h`, TLS.
- **Integration role:** Foundation used by many wrappers (`INLINE_SYSCALL_CALL` family) to issue syscalls with correct calling convention/error mapping.
- **Risks:** Centralized low-level contract; any register/clobber regression affects broad syscall surface.
- **Study notes:** Historical restart-convention note explains why `v0` init placement is carefully constrained.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips64/xstat64.c`
- **Purpose:** Implements `__xstat64` using `stat` syscall + conversion.
- **Important symbols/config:** `INLINE_SYSCALL_CALL(stat, name, &kbuf)`, `__xstat64_conv`.
- **Dependencies:** Kernel stat structure and conversion helpers.
- **Integration role:** Standard pathname stat64 wrapper in versioned stat API family.
- **Risks:** Converter/version handling must align with rest of stat ABI entry points.
- **Study notes:** Completes the `xstat64/lxstat64/fxstat64` set for path/symlink/fd cases.

