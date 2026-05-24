# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/dl-minsigstacksize.h

Source group: `group-003202-71a05027ce0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/Implies`
- Purpose: Declares that Linux/x86 sysdeps layer implies `x86/nptl` (threading/NPTL-specific sysdeps are part of resolution order).
- Important symbols/config: `x86/nptl`.
- Dependencies: glibc sysdeps selection mechanism.
- Integration role: Pulls thread-library architecture overrides into this platform variant.
- Risks: Wrong implication order can silently select incorrect low-level implementations.
- Study notes: Track how `Implies` influences final file pickup during configure/build.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/Makefile`
- Purpose: x86 Linux sysdeps build metadata for ABI variants, headers, and tests.
- Important symbols/config: `abi-variants := 32 64 x32`, ABI conditions on `__x86_64__`, `__LP64__`, `__ILP32__`; `sysdep_headers`; `tst-saved_mask-1`.
- Dependencies: glibc subdir build system (`subdir`-gated behavior).
- Integration role: Controls multi-ABI generation and includes x86-only headers/test registration.
- Risks: ABI-condition mistakes can misbuild x32 vs LP64 paths.
- Study notes: Verify how these ABI selectors map to installed headers and test matrix.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/arch-pkey.h`
- Purpose: Inline assembly helpers to read/write PKRU (x86 memory protection keys register).
- Important symbols/config: `pkey_read`, `pkey_write`; raw opcodes for `RDPKRU`/`WRPKRU`.
- Dependencies: CPU support + kernel enablement for PKU usage path.
- Integration role: Shared primitive used by user-facing `pkey_*` wrappers.
- Risks: Direct asm is architecture-fragile; calling on unsupported CPUs would fault unless higher layers gate usage.
- Study notes: Confirm where feature checks happen before these helpers are reached.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/dl-hwcap2.h`
- Purpose: Maps Linux `AT_HWCAP2` bits to glibc CPU feature activation.
- Important symbols/config: `HWCAP2_RING3MWAIT`, `HWCAP2_FSGSBASE`, `dl_check_hwcap2`, `GLRO(dl_hwcap2)`.
- Dependencies: Kernel auxv contract (`asm/hwcap2.h`), `cpu_features` framework macros.
- Integration role: Dynamic loader early CPU capability activation path.
- Risks: Kernel/glibc bit mismatch would mis-detect features.
- Study notes: Only `FSGSBASE` is activated here; `RING3MWAIT` defined but not consumed in snippet.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/dl-minsigstacksize.h`
- Purpose: Emulates `AT_MINSIGSTKSZ` on x86 when kernel does not provide it.
- Important symbols/config: `dl_check_minsigstacksize`, `GLRO(dl_minsigstacksize)`, CPUID leaf `0xd`, `OSXSAVE`, `ALIGN_UP`.
- Dependencies: `cpu_features`, CPUID helper, ABI-specific frame size constants.
- Integration role: Loader computes runtime minimum signal altstack size for correctness with XSAVE state.
- Risks: Hardcoded kernel frame constants can drift; underestimation risks signal-handler stack overflow.
- Study notes: Fallback path enforces constant `MINSIGSTKSZ`; emulation path aligns for 16/64-byte constraints and adds XSAVE size.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/dl-sysdep.c`
- Purpose: x86 wrapper composition for dynamic linker OS support.
- Important symbols/config: includes `sysdeps/x86/cpu-tunables.c` then generic Linux `dl-sysdep.c`.
- Dependencies: x86 tunables implementation and generic Linux rtld sysdep file.
- Integration role: Injects x86 CPU tunables into loader sysdep build unit.
- Risks: Include-order coupling can create subtle initialization/override issues.
- Study notes: This is composition-by-include rather than standalone logic.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/elf-read-prop.h`
- Purpose: Parses x86 GNU property notes for `ldconfig` cache ISA-level metadata.
- Important symbols/config: `read_gnu_property`, `GNU_PROPERTY_X86_ISA_1_NEEDED`, `DL_CACHE_HWCAP_ISA_LEVEL_COUNT`, `bsr`.
- Dependencies: ELF note property ordering/format, `dl-cache.h`.
- Integration role: Extracts highest required ISA level for cache/hwcaps decisions.
- Risks: Assumes ascending property order; malformed notes short-circuit. Uses cast from `void*` to `unsigned int*` (alignment/endian assumptions).
- Study notes: `bsr` only executed when mask nonzero, avoiding undefined result on zero.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/gettimeofday.c`
- Purpose: Enables x86_64 IFUNC path for `gettimeofday` then reuses generic Linux implementation.
- Important symbols/config: `USE_IFUNC_GETTIMEOFDAY` under `__x86_64__`.
- Dependencies: generic `sysdeps/unix/sysv/linux/gettimeofday.c` IFUNC hooks.
- Integration role: Architecture-specific dispatch optimization knob.
- Risks: IFUNC resolver correctness/perf tradeoffs depend on CPU feature detection quality.
- Study notes: 32-bit/x32 do not define this macro in this file.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/jmp_buf-ssp.sym`
- Purpose: Emits symbolized offset for shadow stack pointer location inside `__jmp_buf_tag`.
- Important symbols/config: `SHADOW_STACK_POINTER_OFFSET` via `offsetof(... __saved_mask.__saved.__shadow_stack_pointer)`.
- Dependencies: internal `setjmpP.h` layout.
- Integration role: Feeds assembly/C ABI glue that needs stable offset constants.
- Risks: Any struct layout drift breaks unwind/cancellation machinery if offset not kept synchronized.
- Study notes: `.sym` files are generated-constant interfaces across language boundaries.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/longjmp.c`
- Purpose: Linux/x86 `__libc_siglongjmp` integration with shadow-stack-aware layout checks.
- Important symbols/config: includes `sysdeps/x86/longjmp.c`; `SHADOW_STACK_POINTER_SIZE`; `_Static_assert` on `pthread_unwind_buf.priv` coverage.
- Dependencies: `pthreadP.h`, `jmp_buf-ssp.h`, pthread cancellation unwind structures.
- Integration role: Ensures longjmp/cancellation metadata has room for shadow stack pointer across ABIs.
- Risks: ABI structure changes can fail compile-time assert or, worse, break if unchecked elsewhere.
- Study notes: Defensive compile-time contract between setjmp storage and pthread unwind private area.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/pkey_get.c`
- Purpose: Implements `pkey_get` by reading PKRU rights bits for a key.
- Important symbols/config: `__pkey_get`, key range `0..15`, bit extraction `(pkru >> (2*key)) & 3`, aliases.
- Dependencies: `arch-pkey.h`, errno handling, public `sys/mman.h` API surface.
- Integration role: User-facing per-thread PKU rights query in libc.
- Risks: Assumes 16 hardware keys model; unreachable trailing `return 0;` is dead code (maintainability smell).
- Study notes: Validation path sets `EINVAL` on invalid key.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/pkey_set.c`
- Purpose: Implements `pkey_set` by updating PKRU rights field for one key.
- Important symbols/config: `__pkey_set`, validates `key 0..15` and `rights <=3`, read-modify-write mask logic.
- Dependencies: `arch-pkey.h`, errno, `sys/mman.h`.
- Integration role: User-facing per-thread PKU rights setter.
- Risks: No explicit synchronization primitives; correctness relies on PKRU being thread-local architectural state.
- Study notes: Straightforward bitfield update; returns `EINVAL` on invalid args.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/setjmpP.h`
- Purpose: Internal ABI adapter for setjmp/sigset layout on Linux x86 family, including shadow stack storage.
- Important symbols/config: `_JUMP_BUF_SIGSET_NSIG=96`, custom `__jmp_buf_sigset_t`, union `__jmpbuf_arch_t`, macro remapping of `__sigset_t`/`__saved_mask`, size `_Static_assert`.
- Dependencies: `<setjmp.h>`, `<signal.h>`, pointer-arith/sigset ops internals, NPTL unwind layout assumptions.
- Integration role: Harmonizes signal-mask storage with architecture ABI differences and CET shadow stack needs.
- Risks: Highly layout-sensitive macro trickery; cross-ABI padding/alignment bugs can cause silent corruption.
- Study notes: Key contract is “enough room for real sigprocmask set + shadow stack pointer” across i386/x32/x86_64.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sysconf.c`
- Purpose: x86 override of `__sysconf` to route cache-related names to specialized cache query helper.
- Important symbols/config: `__sysconf`, range `_SC_LEVEL1_ICACHE_SIZE.._SC_LEVEL4_CACHE_LINESIZE`, `__cache_sysconf`, inclusion of generic `../sysconf.c`.
- Dependencies: generic Linux sysconf backend and x86 cache probing helper.
- Integration role: Fast-path/accurate handling for cache topology sysconf keys; generic fallback for others.
- Risks: Range-based dispatch must stay in sync with enum ordering.
- Study notes: Uses macro redefinition trick to compile generic Linux implementation as `linux_sysconf`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/time.c`
- Purpose: Enables x86_64 IFUNC path for `time` then includes generic Linux implementation.
- Important symbols/config: `USE_IFUNC_TIME` under `__x86_64__`.
- Dependencies: generic `sysdeps/unix/sysv/linux/time.c`.
- Integration role: Architecture-optimized symbol resolution for `time`.
- Risks: IFUNC resolver/selection bugs impact a very hot libc API.
- Study notes: Mirrors `gettimeofday.c` pattern.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/tst-saved_mask-1.c`
- Purpose: Regression test ensuring `sigprocmask` does not read beyond used `jmp_buf` sigset area.
- Important symbols/config: `SIZEOF_SIGSET_T` = `sizeof(__jmp_buf_sigset_t)`, `support_next_to_fault_allocate`, `sigsetjmp/siglongjmp`.
- Dependencies: internal `setjmpP.h`, glibc test support harness.
- Integration role: Guards against ABI/layout regressions in setjmp mask handling near page boundaries.
- Risks: Test is architecture/layout-coupled; may miss non-faulting out-of-bounds reads on some alloc patterns.
- Study notes: Places mask buffer next to fault boundary to make overread deterministic.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/xstatver.h`
- Purpose: Defines x86-specific legacy/current `stat`/`mknod` version constants for compatibility entry points.
- Important symbols/config: `_STAT_VER_*`, `_MKNOD_VER_*`, arch split on `__x86_64__`, canonical `_STAT_VER`/`_MKNOD_VER`.
- Dependencies: glibc compatibility syscall wrappers expecting these version tags.
- Integration role: Preserves ABI compatibility for old/new stat-family interfaces.
- Risks: Wrong version constants break binary compatibility with historical callers.
- Study notes: 32-bit has multiple historical variants; x86_64 is simplified.

