# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-preload-enforced-abort.c

Source group: `group-003063-f44232328a5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/Implies`
- **Purpose**: Declares inherited sysdeps for this port.
- **Key config**: Pulls in `aarch64/nptl` and `unix/sysv/linux/wordsize-64`.
- **Integration/Risk/Study**: This is the root of architecture layering; wrong ordering can select incorrect implementations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/Makefile`
- **Purpose**: AArch64-specific build/test wiring (elf/misc/stdlib subdirs), especially BTI/GCS test matrices.
- **Key config/symbols**: `have-test-bti`, `have-test-gcs`, many `tst-*` targets, `GLIBC_TUNABLES` (`glibc.cpu.aarch64_bti`, `glibc.cpu.aarch64_gcs`), BTI/GCS linker flags (`-mbranch-protection=none`, `-Wl,-z,gcs=...`), ABI variants `lp64` and `lp64_be`.
- **Dependencies/Integration**: Connects shell wrappers (`tst-bti-abort.sh`, `tst-gcs-abort.sh`), test DSOs, preload/audit paths, and loader debug scripts.
- **Risks/Study**: High combinatorial complexity; subtle dependency or tunables mistakes can cause false pass/fail and architecture regressions.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/Versions`
- **Purpose**: Version script additions for private VDSO symbols.
- **Key symbols**: `__vdso_clock_gettime`, `__vdso_clock_getres` in `GLIBC_PRIVATE`.
- **Integration/Risk/Study**: Affects dynamic linker symbol lookup of kernel VDSO hooks; mismatches break fast-time paths.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/arch-pkey.h`
- **Purpose**: Low-level AArch64 pkey register helpers and permission encoding.
- **Key symbols**: `S1POE_PERM_*`, `S1POE_BITS_PER_POI`, `pkey_read()`/`pkey_write()` using POR_EL0 system register.
- **Dependencies/Integration**: Used by `pkey_get.c`/`pkey_set.c`.
- **Risks/Study**: Inline asm/system-register correctness is critical; bit encoding errors silently misapply memory permissions.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/arch-syscall.h`
- **Purpose**: Auto-generated syscall number table for AArch64.
- **Key config**: `__NR_*` constants including newer syscalls (`clone3`, `openat2`, `mseal`, etc.).
- **Integration/Risk/Study**: Used by syscall wrappers/macros; stale generation causes wrong kernel ABI calls.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/c++-types.data`
- **Purpose**: Canonical C/C++ type encoding map for this ABI.
- **Key symbols**: Encodings for scalar/pthread/sys types (`size_t`, `pthread_t`, `off_t`, etc.).
- **Integration/Risk/Study**: Supports ABI checks/tooling; incorrect mapping can hide ABI drift.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/clone.S`
- **Purpose**: AArch64 `clone` wrapper with child trampoline.
- **Key symbols/flow**: `__clone`, argument validation, stack alignment, `CALL_LIBC_ARM_ZA_DISABLE`, syscall dispatch, `thread_start`, `exit`.
- **Dependencies/Integration**: Uses `sysdep.h` macros and `__syscall_error`.
- **Risks/Study**: Register mapping/order is delicate; bugs affect thread creation and child-start correctness.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/clone3.S`
- **Purpose**: AArch64 `clone3` wrapper with glibc function-pointer child entry.
- **Key symbols**: `__clone3`, `thread_start`, null-pointer checks, `CALL_LIBC_ARM_ZA_DISABLE`.
- **Dependencies/Integration**: Coordinates userland 4-arg API with kernel 2-arg syscall ABI.
- **Risks/Study**: Wrapper semantics must match cancellation/TLS/thread expectations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/configure`
- **Purpose**: Generated configure fragment for AArch64 Linux defaults.
- **Key config**: `arch_minimum_kernel=3.7.0`, `/usr` layout maps to `lib64` and loader in `/lib`.
- **Integration/Risk/Study**: Install/runtime path correctness depends on this.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/configure.ac`
- **Purpose**: Source autoconf fragment.
- **Key config**: same kernel floor and `LIBC_SLIBDIR_RTLDDIR([lib64],[lib])`.
- **Integration/Risk/Study**: Upstream source of generated `configure`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/cpu-features.c`
- **Purpose**: Initializes runtime CPU features and relevant tunables.
- **Key symbols/config**: MIDR resolution (`glibc.cpu.name`), ZVA size, BTI (`dl_aarch64_bti`), MTE setup via `prctl`, SVE/MOPS, GCS tunable (`dl_aarch64_gcs`).
- **Dependencies/Integration**: Uses auxv hwcaps, tunables, loader globals (`GLRO/GL`), `__prctl`.
- **Risks/Study**: Security feature state (BTI/MTE/GCS) is policy-sensitive; wrong init can cause crashes or weakened protections.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/dl-cache.h`
- **Purpose**: AArch64 ld.so cache flag checks and system-dir normalization.
- **Key symbols**: `_DL_CACHE_DEFAULT_ID`, `_dl_cache_check_flags`, `add_system_dir` logic for `/lib`/`/lib64`.
- **Integration/Risk/Study**: Impacts loader library search paths and cache acceptance.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/dl-procinfo.c`
- **Purpose**: Defines loader-visible AArch64 CPU feature globals.
- **Key symbols**: `_dl_aarch64_cpu_features`, `_dl_aarch64_bti` default `BTI_CHECK_PERMISSIVE`.
- **Integration/Risk/Study**: Shared/static/ldconfig conditional layout must stay consistent with other procinfo users.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/dl-procruntime.c`
- **Purpose**: Defines runtime loader global for GCS policy.
- **Key symbol**: `_dl_aarch64_gcs = 0`.
- **Integration/Risk/Study**: Basis for later compatibility checks and startup policy application.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/getcontext.S`
- **Purpose**: Saves synchronous execution context (`getcontext`).
- **Key symbols**: saves preserved GPRs/SIMD state, signal mask, optional GCS extension block.
- **Dependencies/Integration**: Pairs with `setcontext.S`/`swapcontext.S`; uses `ucontext_i.h`.
- **Risks/Study**: Context-extension layout compatibility is critical (FPSIMD/GCS magic/size fields).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/gettimeofday.c`
- **Purpose**: Enables IFUNC-based `gettimeofday` selection for AArch64.
- **Key config**: `#define USE_IFUNC_GETTIMEOFDAY`.
- **Integration/Risk/Study**: Delegates logic to generic Linux file; architecture hook only.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/hugepages.h`
- **Purpose**: Sets default THP page size for malloc tuning.
- **Key config**: `MALLOC_DEFAULT_THP_PAGESIZE (1UL << 21)` (2 MiB).
- **Integration/Risk/Study**: Affects allocator hugepage behavior and performance/memory tradeoffs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/ioctl.S`
- **Purpose**: Minimal AArch64 `ioctl` syscall wrapper.
- **Key symbols**: `__ioctl`, sign-extend fd (`sxtw`), error check via `cmn x0,#4095`.
- **Integration/Risk/Study**: Exports hidden/weak aliases; syscall ABI correctness required.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/kernel-features.h`
- **Purpose**: Kernel capability assumptions for this arch.
- **Key config**: disables `__ASSUME_CLONE_DEFAULT`, enables `__ASSUME_CLONE_BACKWARDS`.
- **Integration/Risk/Study**: Governs wrapper behavior for clone ABI variants.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/kernel_rt_sigframe.h`
- **Purpose**: Defines glibc-side struct matching kernel RT signal frame shape.
- **Key symbols**: `struct kernel_rt_sigframe { siginfo_t info; ucontext_t uc; }`.
- **Integration/Risk/Study**: Must track kernel layout exactly.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/ld.abilist`
- **Purpose**: ABI contract for dynamic loader exported symbols.
- **Key content**: versioned entries from `GLIBC_2.17` onward including `__tls_get_addr`, `_r_debug`, rseq fields.
- **Integration/Risk/Study**: Used by ABI checks; edits require intentional ABI review.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libBrokenLocale.abilist`
- **Purpose**: ABI list for `libBrokenLocale`.
- **Key symbol**: `__ctype_get_mb_cur_max`.
- **Integration/Risk/Study**: Stability guard for legacy library.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libanl.abilist`
- **Purpose**: ABI list for `libanl`.
- **Key symbol**: `__libanl_version_placeholder`.
- **Integration/Risk/Study**: Placeholder-only ABI pin.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libc-start.h`
- **Purpose**: AArch64 startup hooks for static libc, including GCS setup.
- **Key symbols/config**: `aarch64_libc_setup_tls`, PT_GNU_PROPERTY processing, `_rtld_main_check`, `PR_SET_SHADOW_STACK_STATUS`, optional lock via `PR_LOCK_SHADOW_STACK_STATUS`.
- **Dependencies/Integration**: Runs at process startup before `main`; ties loader policy (`dl_aarch64_gcs`) to kernel prctl.
- **Risks/Study**: Startup failure is fatal; lock policy distinguishes optional vs enforced modes.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libc.abilist`
- **Purpose**: Massive versioned ABI manifest for `libc.so` on AArch64.
- **Key content**: Baseline `GLIBC_2.17`, incremental symbol additions through newer versions, including pkey, spawn, C23/C2x helpers.
- **Integration/Risk/Study**: Primary ABI compatibility artifact; any symbol/version drift is release-critical.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libc_malloc_debug.abilist`
- **Purpose**: ABI manifest for malloc-debug interface library.
- **Key content**: hooks (`__malloc_hook`, etc.) plus allocator APIs/versioned additions (`mallinfo2`, sized free APIs).
- **Integration/Risk/Study**: Guardrail for debugging/compat tooling ABI.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libc_sigaction.c`
- **Purpose**: AArch64 sigaction adaptation for AArch32 compatibility semantics.
- **Key config**: `SA_RESTORER` handling macros before including generic `libc_sigaction.c`.
- **Integration/Risk/Study**: Ensures expected restorer propagation on mixed-compat paths.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libdl.abilist`
- **Purpose**: ABI placeholder for `libdl`.
- **Key symbol**: `__libdl_version_placeholder`.
- **Integration/Risk/Study**: Maintains legacy library versioning footprint.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libm.abilist`
- **Purpose**: ABI manifest for scalar math library on AArch64.
- **Key content**: Extensive versioned scalar/complex/fenv/math C extensions and newer TS/C23-style additions.
- **Integration/Risk/Study**: Critical for toolchain/runtime compatibility; symbol-version mistakes are high impact.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libmvec.abilist`
- **Purpose**: ABI manifest for vector math entry points (`libmvec`).
- **Key symbols**: `_ZGV*` vector ABI names (NEON/SVE variants), versioned feature growth.
- **Integration/Risk/Study**: Must remain aligned with compiler auto-vectorization expectations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libnsl.abilist`
- **Purpose**: ABI manifest for NIS/YP (`libnsl`) symbols.
- **Key content**: nis/yp/xdr helper exports at `GLIBC_2.17`.
- **Integration/Risk/Study**: Legacy networking/name-service compatibility.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libpthread.abilist`
- **Purpose**: ABI placeholder map for historical `libpthread` split versions.
- **Key symbols**: version placeholders at several GLIBC tags.
- **Integration/Risk/Study**: Important for post-2.34 merged-libc compatibility.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libresolv.abilist`
- **Purpose**: ABI manifest for resolver library.
- **Key content**: DNS parser/format helpers and resolver hooks.
- **Integration/Risk/Study**: Maintains ABI for DNS tooling and historical APIs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/librt.abilist`
- **Purpose**: ABI placeholder for `librt`.
- **Key symbol**: `__librt_version_placeholder`.
- **Integration/Risk/Study**: Legacy split-library ABI continuity.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libthread_db.abilist`
- **Purpose**: ABI manifest for thread debugging interface (`libthread_db`).
- **Key content**: `td_*` APIs for debugger integration.
- **Integration/Risk/Study**: GDB/profiler compatibility depends on exact exported set.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/libutil.abilist`
- **Purpose**: ABI placeholder for `libutil`.
- **Key symbol**: `__libutil_version_placeholder`.
- **Integration/Risk/Study**: Historical ABI continuity.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/localplt.data`
- **Purpose**: Whitelist of intentional PLT calls.
- **Key config**: allows PLT for malloc-family, `matherr`, and conditional `__getauxval`.
- **Integration/Risk/Study**: Used by localplt checks; catches accidental PLT regressions.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/makecontext.c`
- **Purpose**: Builds user context stack/register state for `makecontext`.
- **Key symbols**: argument placement (`x0..x7` + stack spill), `__startcontext`, optional GCS extension allocation via `__alloc_gcs`.
- **Dependencies/Integration**: tightly coupled with `setcontext`/`swapcontext` and kernel context extension layout.
- **Risks/Study**: Contains explicit TODO about GCS allocation lifetime leak; important follow-up area.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/pkey_get.c`
- **Purpose**: Implements `pkey_get` via POR_EL0 decode.
- **Key symbols**: range check `key 0..15`, mapping from `S1POE_PERM_*` to `PKEY_*` flags.
- **Dependencies/Integration**: uses `arch-pkey.h` and pkey userspace API semantics.
- **Risks/Study**: Mapping logic is security-sensitive and must stay consistent with `pkey_set`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/pkey_set.c`
- **Purpose**: Implements `pkey_set` by encoding restrictions into POR_EL0 nibble fields.
- **Key symbols/config**: `MAX_PKEY_RIGHTS`, detailed switch mapping of `PKEY_*` combinations to `S1POE_PERM_*`, validation cases.
- **Dependencies/Integration**: paired inverse behavior with `pkey_get`.
- **Risks/Study**: Invalid-combo handling (`EINVAL`) and edge mappings are subtle and test-dependent.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/pointer_guard.h`
- **Purpose**: Pointer mangling/demangling macros for hardening.
- **Key symbols**: `PTR_MANGLE`/`PTR_DEMANGLE`, local vs global guard symbol selection based on build context.
- **Dependencies/Integration**: used across rtld/libc/libpthread paths including asm and C.
- **Risks/Study**: Wrong guard source in shared/static contexts breaks ABI/security.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/readelflib.c`
- **Purpose**: Reuses ARM implementation for readelf helper logic.
- **Key integration**: `#include "../arm/readelflib.c"`.
- **Risks/Study**: Cross-arch reuse reduces duplication but requires compatibility auditing when ARM code changes.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/send.c`
- **Purpose**: `send` wrapper plus compat symbol fix for historic AArch64 libpthread case.
- **Key symbols**: `compat_symbol (libc, __libc_send, __send, GLIBC_2_17)`.
- **Integration/Risk/Study**: Prevents missing `__send` compat symbol in merged-lib era.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/setcontext.S`
- **Purpose**: Restores saved context for synchronous switching.
- **Key symbols/flow**: signal mask restore, SME ZA clear, preserved GPR/SIMD restore, optional GCS stack state restoration/switch logic, branch to saved PC; includes `__startcontext`.
- **Dependencies/Integration**: counterpart to `getcontext`/`swapcontext`/`makecontext`.
- **Risks/Study**: GCS restore algorithm is complex; correctness critical for control-flow integrity.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/shlib-versions`
- **Purpose**: Default symbol baseline and dynamic loader soname choice.
- **Key config**: `DEFAULT GLIBC_2.17`, loader `ld-linux-aarch64.so.1` or `_be` variant.
- **Integration/Risk/Study**: impacts runtime loader naming and compatibility.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/sigcontextinfo.h`
- **Purpose**: Tiny accessor for PC from `ucontext_t`.
- **Key symbol**: `sigcontext_get_pc`.
- **Integration/Risk/Study**: consumed by signal/backtrace logic; straightforward but foundational.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/single-thread.h`
- **Purpose**: Selects global single-thread tracking strategy.
- **Key config**: `#define SINGLE_THREAD_BY_GLOBAL`.
- **Integration/Risk/Study**: affects pthread fastpath assumptions.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/swapcontext.S`
- **Purpose**: Saves current context and switches to another.
- **Key symbols/flow**: save GPR/SIMD/GCS + mask, call `__setcontext`, GCS/BTI return path handling (`bti j` restore path).
- **Dependencies/Integration**: central to ucontext coroutine-like transitions.
- **Risks/Study**: return-address handling under BTI/GCS is subtle and security-relevant.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/syscall.S`
- **Purpose**: Generic variadic `syscall()` entry.
- **Key symbols**: register reshuffle from user ABI to kernel syscall ABI (`x8` nr, `x0..x6` args).
- **Integration/Risk/Study**: wrong register order breaks all indirect syscall users.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/syscall_cancel.S`
- **Purpose**: Cancellable syscall arch helper.
- **Key symbols**: `__syscall_cancel_arch`, canceled-bit check (`TCB_CANCELED_BIT`), syscall dispatch, `__syscall_do_cancel`.
- **Dependencies/Integration**: pthread cancellation machinery.
- **Risks/Study**: race-sensitive path; wrong semantics can deadlock/cancel incorrectly.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/sysconf.c`
- **Purpose**: AArch64 overrides for cache-line `sysconf` queries.
- **Key logic**: reads `ctr_el0` for `_SC_LEVEL1_I/DCACHE_LINESIZE`; falls back to generic Linux `sysconf`.
- **Integration/Risk/Study**: relies on architectural assumptions about CTR minimum line size.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/sysdep.c`
- **Purpose**: common syscall error handler.
- **Key symbol**: `__syscall_error` sets `errno = -err`, returns `-1`.
- **Integration/Risk/Study**: target of many asm stubs; must remain tiny and reliable.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/sysdep.h`
- **Purpose**: Core syscall/ABI macro layer for AArch64 Linux (asm + C).
- **Key config/symbols**: `SYS_ify`, `PSEUDO*` wrappers, error handlers (rtld/libc differences), `DO_CALL`, inline syscall register loaders, VDSO symbol names, SME ZA-clear helpers, clone wrapper hook.
- **Dependencies/Integration**: included widely; foundational for syscall wrappers and runtime linker behavior.
- **Risks/Study**: highest blast radius file; macro changes can silently impact all syscalls and error paths.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-aarch64-pkey.c`
- **Purpose**: End-to-end pkey behavior tests on AArch64.
- **Key checks**: allocation support handling, signal-handler POR reset behavior, `pkey_set`/`pkey_get` mapping table consistency, invalid restriction rejection.
- **Dependencies/Integration**: validates `pkey_get.c`/`pkey_set.c` semantics and kernel support.
- **Risks/Study**: includes platform-specific signal semantics (access revoked in handler for nonzero pkeys).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-abort-imm.c`
- Purpose: BTI enforced + immediate unprotected dependency should abort; uses shared BTI skeleton.
- Integration/Risk: behavior depends on loader diagnostics and tunables.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-abort-static.c`
- Purpose: Static binary BTI enforcement abort scenario availability check.
- Key check: verifies `HWCAP2_BTI`; unsupported if absent.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-abort-transitive.c`
- Purpose: BTI enforced + transitive unprotected dependency abort.
- Integration: skeleton-driven; configured by Makefile dependencies.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-abort-unprot-preload.c`
- Purpose: BTI enforced with unprotected `LD_PRELOAD` module should abort.
- Key symbol: defines `fun()` locally to satisfy skeleton call path.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-abort-unprot.c`
- Purpose: BTI enforced + unprotected executable abort case.
- Integration: shared skeleton.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-abort.sh`
- Purpose: Wrapper interpreting abort-test outcomes.
- Key logic: success if exit 127 with `"failed to turn on BTI protection"` or unsupported 77.
- Risk: tightly coupled to error string text.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-dep-prot-preload.c`
- Purpose: BTI enforced + protected preload module should work.
- Key config: weak `fun` via `FUN_ATTRIBUTE`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-dep-prot.c`
- Purpose: BTI enforced + protected immediate dependency should run.
- Integration: skeleton.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-dlopen-imm.c`
- Purpose: `dlopen` unprotected immediate module should fail under BTI enforcement.
- Key config: `TEST_BTI_DLOPEN_MODULE`, `TEST_BTI_EXPECT_DLOPEN=0`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-dlopen-prot.c`
- Purpose: `dlopen` protected module should succeed under BTI enforcement.
- Key config: module `tst-bti-mod-prot.so`, expect success.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-dlopen-transitive.c`
- Purpose: `dlopen` of module with unprotected dependency should fail when enforced.
- Integration: shared dlopen skeleton.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-ld-debug-both.c`
- Purpose: LD_DEBUG warning case: exe and dependency both unprotected.
- Integration: skeleton + Makefile LD_DEBUG harness.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-ld-debug-dlopen.c`
- Purpose: LD_DEBUG warning for unprotected module loaded via `dlopen` in permissive mode.
- Key config: expect `dlopen` success.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-ld-debug-exe.c`
- Purpose: simple non-BTI executable sanity for LD_DEBUG path.
- Key check: BTI hwcap presence gating.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-ld-debug-shared.c`
- Purpose: LD_DEBUG warning for unprotected shared dependency.
- Integration: skeleton.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-mod-audit-skeleton.c`
- Purpose: LD_AUDIT module skeleton intercepting `fun`.
- Key symbols: `la_version`, `la_objopen`, `la_symbind64` returns wrapper `42` for `fun`.
- Risk: depends on loader audit ABI and symbol names.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-mod-prot-audit.c`
- Purpose: BTI-marked audit module variant via shared skeleton include.
- Integration: build flags determine BTI marking.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-mod-prot-preload.c`
- Purpose: preload BTI-protected module reuse.
- Integration: includes `tst-bti-mod-prot.c`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-mod-prot.c`
- Purpose: protected DSO exposing `foo`/`fun`.
- Key behavior: prints/returns in simple call chain; used to validate dependency loading.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-mod-unprot-audit.c`
- Purpose: unprotected audit module variant for rejection/permissive tests.
- Integration: includes same audit skeleton.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-mod-unprot-preload.c`
- Purpose: unprotected preload module alias.
- Integration: includes `tst-bti-mod-unprot.c`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-mod-unprot.c`
- Purpose: intentionally unprotected DSO for negative BTI scenarios.
- Key behavior: same exported interface as protected module for controlled comparison.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-mod.c`
- Purpose: BTI test DSO depending on `foo()` from another module.
- Key role: creates transitive dependency chain (`fun -> foo`) for policy testing.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-permissive-audit.c`
- Purpose: permissive-mode audit test with unprotected audit module.
- Key config: expects `fun()==42`, no output noise.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-permissive-dlopen.c`
- Purpose: permissive-mode `dlopen` of unprotected module should succeed.
- Integration: dlopen skeleton.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-permissive-imm.c`
- Purpose: permissive immediate dependency run.
- Integration: basic skeleton.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-permissive-preload.c`
- Purpose: permissive preload case with weak `fun`.
- Key config: `FUN_ATTRIBUTE` weak override.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-permissive-transitive.c`
- Purpose: permissive transitive dependency case.
- Integration: skeleton.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-prot-audit.c`
- Purpose: enforced-mode audit with BTI-protected audit module.
- Key config: expects wrapped `fun()==42`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-skeleton-audit.c`
- **Purpose**: Generic BTI LD_AUDIT subprocess harness.
- **Key config**: restart mode, `LD_AUDIT`, `GLIBC_TUNABLES=glibc.cpu.aarch64_bti=1`, expected-output hooks.
- **Integration/Risk**: common test substrate; command-line/loader-path assumptions are strict.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-skeleton-dlopen.c`
- Purpose: common BTI `dlopen` test logic.
- Key checks: hwcap gate, `dlopen` success/failure expectation and BTI error-string match.
- Risk: error-message coupling.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-skeleton.c`
- Purpose: minimal BTI runtime skeleton invoking `fun` through function pointer.
- Key check: BTI support via `AT_HWCAP2`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-bti-unprot-audit.c`
- Purpose: enforced BTI should ignore unprotected audit module (not abort process).
- Key expected stderr: loader warning about audit object ignored.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-abort.sh`
- Purpose: wrapper for expected GCS-abort tests.
- Key logic: success on exit 127 with `"not GCS compatible"` or unsupported 77.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-audit-disabled.c`
- Purpose: audit module loads when GCS disabled mode (`0`).
- Key expectations: stdout `GCS not enabled`, wrapped `fun()==42`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-audit-enforced.c`
- Purpose: unmarked audit module ignored when GCS enforced (`1`).
- Key expectations: GCS enabled + specific stderr warning + `fun()==0`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-audit-optional.c`
- Purpose: optional mode (`2`) with unmarked audit module resulting in disabled GCS path.
- Key expectations: `GCS not enabled`, wrapper active (`fun()==42`).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-audit-override.c`
- Purpose: override mode (`3`) permits loading unmarked audit module with GCS enabled.
- Key expectations: `GCS enabled`, wrapper returns 42.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-audit-skeleton.c`
- **Purpose**: Shared subprocess harness for GCS audit tests.
- **Key config**: `LD_AUDIT`, `GLIBC_TUNABLES=glibc.cpu.aarch64_gcs=<mode>`, restart path with status print.
- **Integration/Risk**: central for audit test family; output checks encode policy semantics.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-audit1.c`
- Purpose: audit DSO for GCS tests; intercepts symbol `fun` -> returns 42.
- Key symbols: `la_version`, `la_objopen`, `la_symbind64`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-disabled-static.c`
- Purpose: static variant alias of disabled-mode skeleton test.
- Integration: includes `tst-gcs-disabled.c`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-disabled.c`
- Purpose: dynamic skeleton config expecting GCS disabled.
- Key config: `TEST_GCS_EXPECT_ENABLED 0`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-dlopen-disabled.c`
- Purpose: GCS disabled mode, dlopen unmarked dependency should succeed.
- Key config: expected enabled=0, dlopen=1.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-dlopen-enforced.c`
- Purpose: enforced mode, dlopen unmarked dependency should fail.
- Key config: enabled=1, dlopen=0.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-dlopen-optional-off.c`
- Purpose: optional mode with effective disabled GCS; unmarked dlopen allowed.
- Key config: enabled=0, dlopen=1.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-dlopen-optional-on.c`
- Purpose: optional mode with effective enabled GCS; unmarked dlopen blocked.
- Key config: enabled=1, dlopen=0.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-dlopen-override.c`
- Purpose: override mode; GCS enabled but unmarked dlopen permitted.
- Key config: enabled=1, dlopen=1.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-dlopen.c`
- **Purpose**: Common GCS `dlopen` behavior tester.
- **Key checks**: hwcap gate, expected `dlopen` result, expected error substring `"not GCS compatible"`, runtime GCS status.
- **Integration/Risk**: shared by many mode-specific wrappers; message coupling risk.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-enforced-abort.c`
- Purpose: enforced-mode skeleton expecting GCS enabled, used in abort harness.
- Key config: `TEST_GCS_EXPECT_ENABLED 1`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-enforced-static-abort.c`
- Purpose: static alias of enforced-abort test.
- Integration: includes prior file.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-enforced-static.c`
- Purpose: static alias of enforced non-abort status test.
- Integration: includes `tst-gcs-enforced.c`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-enforced.c`
- Purpose: skeleton config expecting GCS enabled.
- Integration: baseline enforced-policy sanity.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-execv.c`
- **Purpose**: Validates GCS behavior across `execv` and child startup locking semantics.
- **Key checks**: child observes GCS enabled and cannot disable (`prctl` fails `EBUSY`); handles direct and ld.so-invoked argv forms.
- **Risks/Study**: argument-shape handling is brittle; tests loader invocation paths explicitly.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-fork.c`
- **Purpose**: Validates GCS inheritance and child-local disable behavior after `fork`.
- **Key checks**: both start enabled; child can disable under optional policy; prints status via `PR_GET_SHADOW_STACK_STATUS`.
- **Integration/Risk**: depends on tunables policy from harness; process-control race handling is straightforward.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-helper.h`
- **Purpose**: Shared helpers/macros for GCS tests.
- **Key symbols**: fallback `prctl` constants, `__check_gcs_status()` via `CHKFEAT` hint.
- **Risk/Study**: footer comment typo (`#endif // POINTER_GUARD_H`) mismatches guard name (cosmetic but confusing).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-ld-debug-both.c`
- Purpose: LD_DEBUG warning scenario when exe+shared dep are unmarked under optional policy.
- Key checks: confirms runtime GCS disabled and executes `fun2()`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-ld-debug-dlopen.c`
- Purpose: LD_DEBUG warning scenario for unmarked dlopen target in optional mode.
- Key config: enabled=0, dlopen expected failure in this debug path.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-ld-debug-exe.c`
- Purpose: LD_DEBUG warning scenario for unmarked executable.
- Key config: expects GCS disabled.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-ld-debug-shared.c`
- Purpose: LD_DEBUG warning scenario for unmarked shared dependency.
- Integration: uses `tst-gcs-shared.c` with disabled expectation.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-lock-ptrace.c`
- **Purpose**: Uses `ptrace(PTRACE_GETREGSET, NT_ARM_GCS)` to verify GCS lock state across tunable modes.
- **Key checks**: for each `aarch64_gcs` mode 0..3, validates `enabled`, `locked`, and non-null `gcspr_el0` when applicable.
- **Risks/Study**: ptrace/stop-signal choreography is complex; relies on kernel exposing expected regset layout.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-lock-static.c`
- Purpose: static alias of GCS lock test.
- Integration: includes `tst-gcs-lock.c`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-lock.c`
- **Purpose**: Checks whether runtime can disable GCS depending on lock policy.
- **Key checks**: `prctl(PR_SET_SHADOW_STACK_STATUS,0)` success/failure (`EBUSY`) against `GCS_SHOULD_UNLOCK`.
- **Integration/Risk**: asserts policy consistency between loader setup and kernel locking behavior.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-mod1.c`
- Purpose: test DSO `fun1()` calling `fun2()` for dependency chains.
- Integration: supports shared/preload compatibility tests.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-mod2.c`
- Purpose: simple unmarked-marked toggle target DSO function `fun2`.
- Integration: commonly loaded directly for compatibility checks.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-mod3.c`
- Purpose: additional DSO endpoint `fun3` for multi-dependency scenarios.
- Integration: paired with mod1 in shared-dependency tests.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-mod4.c`
- Purpose: minimal DSO exporting `fun` for audit tests.
- Integration: used where symbol interception behavior is examined.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-noreturn.c`
- **Purpose**: Validates fault on returning to non-GCS-protected return path after enabling GCS at runtime.
- **Key logic**: installs `SIGSEGV` handler, enables GCS via `prctl`, expects fault, inspects `ucontext` extension for `GCS_MAGIC`.
- **Risks/Study**: signal/ucontext parsing assumptions are architecture- and kernel-layout-sensitive.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-optional-off.c`
- Purpose: optional mode case expecting GCS effectively disabled.
- Integration: wrapper around common skeleton.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-optional-on.c`
- Purpose: optional mode case expecting GCS enabled.
- Integration: wrapper around common skeleton.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-optional-static-off.c`
- Purpose: static alias of optional-off test.
- Integration: includes optional-off file.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-optional-static-on.c`
- Purpose: static alias of optional-on test.
- Integration: includes optional-on file.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-override-static.c`
- Purpose: static alias of override-mode test.
- Integration: includes override file.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-override.c`
- Purpose: override mode expecting GCS enabled despite compatibility overrides.
- Integration: common skeleton wrapper.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-preload-disabled.c`
- Purpose: preload unmarked module with default mode should lead to disabled GCS.
- Key config: `TEST_GCS_EXPECT_ENABLED 0`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-preload-enforced-abort.c`
- Purpose: enforced mode + unmarked preload should trigger startup abort path.
- Key config: expected enabled policy is on; outcome validated by abort wrapper.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/tst-gcs-preload-optional.c`
- Purpose: optional mode + unmarked preload should keep/force GCS disabled.
- Integration/Risk: validates compatibility fallback behavior for preload path.

**Cross-file study notes**
- BTI and GCS are implemented as policy + compatibility systems: tunables decide mode, ELF markings decide compatibility, loader enforces or downgrades.
- The `ucontext`/GCS work (`getcontext`/`setcontext`/`swapcontext`/`makecontext`) is a high-risk cluster due to custom extension blocks and control-flow state restoration.
- ABI list files are not “logic” but are release-critical contracts; changes require deliberate symbol-version review.

