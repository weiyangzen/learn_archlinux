# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/nofpu/libc_malloc_debug.abilist

Source group: `group-003153-0bd818cfbd94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/nofpu/Implies`
- **Purpose**: Declares that this sysdeps branch inherits from `powerpc/nofpu`.
- **Important config**: Single inheritance directive `powerpc/nofpu`.
- **Dependencies**: Glibc sysdeps resolution mechanism.
- **Integration role**: Ensures `powerpc32/nofpu` reuses shared no-FPU PowerPC definitions instead of duplicating them.
- **Risks**: If inherited `powerpc/nofpu` behavior changes, this subtree changes implicitly.
- **Study notes**: Treat as a layering marker, not executable logic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/nofpu/getcontext.S`
- **Purpose**: `getcontext` implementation wiring for 32-bit PowerPC without FPU/vector state.
- **Important symbols/config**:
  - `__CONTEXT_FUNC_NAME __getcontext`
  - `#undef __CONTEXT_ENABLE_FPRS` / `#undef __CONTEXT_ENABLE_VRS` (explicitly disables FP/Altivec save paths)
  - `versioned_symbol(... getcontext, GLIBC_2_3_4)`
  - compat aliases: `__novec_getcontext` for `GLIBC_2_3_3`, stub for `GLIBC_2_1` returning `ENOSYS`.
- **Dependencies**: `getcontext-common.S`, `ucontext_i.h`, `asm/ptrace.h`, `shlib-compat.h`, `sysdep.h`.
- **Integration role**: Architecture-specific front-end around common context-save template plus symbol-version ABI plumbing.
- **Risks**: Legacy symbol compatibility is delicate; wrong version wiring breaks old binaries. No-FPU build must never accidentally expose FP register handling assumptions.
- **Study notes**: Compare with FPU-enabled variant to see exactly what register classes are omitted.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/nofpu/libc.abilist`
- **Purpose**: ABI contract list for exported `libc.so` symbols/versions in this target.
- **Important symbols/config**:
  - Massive symbol-version map across `GLIBC_2.0` through newer tags (up to `GLIBC_2.44` entries shown).
  - Includes ucontext APIs (`getcontext`, `setcontext`, `swapcontext`) under multiple historical versions.
  - Contains soft-float helper exports (`__adddf3`, `__subsf3`, etc.), relevant for no-FPU.
- **Dependencies**: Glibc ABI checking/update tooling that validates produced symbol tables against this manifest.
- **Integration role**: Prevents accidental ABI drift during builds/patches for this architecture profile.
- **Risks**: Any symbol add/remove/version move is an ABI break unless intentionally managed; especially sensitive in long-lived stable distros.
- **Study notes**: For investigations, filter by symbol name across version tags to understand migration/compat story.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/nofpu/libc_malloc_debug.abilist`
- **Purpose**: ABI manifest for malloc debug-related library surface.
- **Important symbols/config**:
  - Legacy hooks: `__malloc_hook`, `__free_hook`, `__realloc_hook`, `__memalign_hook`.
  - Core alloc APIs plus debug/profiling helpers (`mcheck`, `mtrace`, `malloc_info`, `mallinfo2`, `free_sized`, etc.).
- **Dependencies**: malloc-debug build output and ABI checks.
- **Integration role**: Locks debug allocator symbol/version compatibility for this target.
- **Risks**: Hook-related symbols are historically fragile/deprecated territory; removing or changing versions can break tooling relying on old behavior.
- **Study notes**: Useful diff target when auditing allocator ABI transitions across glibc releases.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/nofpu/libm.abilist`
- **Purpose**: ABI contract for `libm.so` exports on no-FPU PowerPC32.
- **Important symbols/config**:
  - Full math surface from classic C89/C99 to newer TS/C2x-style additions (`exp10m1`, `sinpi`, `powr`, `rootn`, etc.).
  - Multi-precision families (`f32`, `f32x`, `f64`, `l`) and complex math symbols.
  - Version history spans old (`GLIBC_2.0`) to very recent tags (`GLIBC_2.44` shown).
- **Dependencies**: libm symbol generation and ABI test tooling.
- **Integration role**: Guarantees stable ABI despite internal libm implementation changes.
- **Risks**: High churn area; symbol version mistakes can silently break dynamically linked scientific apps.
- **Study notes**: Cross-reference with `localplt.data` for soft-float/long-double call paths that may stay external.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/nofpu/localplt.data`
- **Purpose**: Allow/track local PLT call expectations for this target.
- **Important symbols/config**:
  - `libc.so` entries include many compiler runtime soft-float helpers (`__adddf3`, `__divsf3`, etc.).
  - Also tracks allocator calls and a few libm symbols (`fabsl`, `matherr`, `copysignl`).
  - `?` markers indicate conditional/expected-optional references in this check format.
- **Dependencies**: localplt validation scripts used during glibc checks.
- **Integration role**: Documents acceptable PLT relocations so regressions/new unintended PLT calls are detectable.
- **Risks**: Incorrect whitelist can hide performance/security-relevant call indirections, or fail builds with false positives.
- **Study notes**: In no-FPU context, soft-float helper presence here is a key signal of runtime/compiler-rt coupling.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/nofpu/setcontext.S`
- **Purpose**: `setcontext` wiring for no-FPU/no-vector PowerPC32.
- **Important symbols/config**:
  - `__CONTEXT_FUNC_NAME __setcontext`
  - FP/vector handling disabled via `#undef __CONTEXT_ENABLE_FPRS` and `#undef __CONTEXT_ENABLE_VRS`.
  - `versioned_symbol(... setcontext, GLIBC_2_3_4)` with compat alias `__novec_setcontext` (`GLIBC_2_3_3`).
  - Older compat stub (`GLIBC_2_0`) returns `ENOSYS`.
- **Dependencies**: `setcontext-common.S`, ucontext headers, glibc symbol-compat macros.
- **Integration role**: Arch selector around shared context-restore template plus ABI-version bridge.
- **Risks**: Misaligned saved/restored context layout is catastrophic; compat symbol mistakes break old binaries.
- **Study notes**: Pair analysis with `getcontext.S` and common template for full save/restore contract.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc32/nofpu/swapcontext.S`
- **Purpose**: `swapcontext` wiring (save current + jump to new) for no-FPU/no-vector PowerPC32.
- **Important symbols/config**:
  - `__CONTEXT_FUNC_NAME __swapcontext`
  - FP/vector paths disabled (`__CONTEXT_ENABLE_FPRS`/`VRS` undefined).
  - `versioned_symbol(... swapcontext, GLIBC_2_3_4)` and compat alias `__novec_swapcontext` (`GLIBC_2_3_3`).
  - Old compat stub (`GLIBC_2_1`) returns `ENOSYS`.
- **Dependencies**: `swapcontext-common.S`, ptrace/ucontext headers, shlib-compat machinery.
- **Integration role**: Architecture-specific entrypoint layered over common swap logic with historical ABI continuity.
- **Risks**: Context switching correctness depends on strict ABI layout and signal-mask semantics in common code; this wrapper must match exactly.
- **Study notes**: Audit together with `getcontext`/`setcontext` to confirm consistent versioning and nofpu feature gating.

