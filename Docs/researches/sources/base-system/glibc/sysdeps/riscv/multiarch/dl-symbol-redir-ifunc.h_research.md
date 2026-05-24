# Research: sources/base-system/glibc/sysdeps/riscv/multiarch/dl-symbol-redir-ifunc.h

Source group: `group-002986-3de3535d0975`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/dl-symbol-redir-ifunc.h`
- Purpose: Forces loader/static-init code to bind `memcpy`, `memset`, and `strlen` to generic implementations.
- Important symbols/config: `#ifndef SHARED` gates redirection; inline asm aliases `memcpy = __memcpy_generic`, `memset = __memset_generic`, `strlen = __strlen_generic`.
- Dependencies: Requires matching `__*_generic` symbols to exist in libc build.
- Integration role: Prevents IFUNC/vector paths from being used too early (dynamic loader / static startup safety).
- Risks: Symbol-level redirection is global and subtle; wrong build-mode assumptions (`SHARED`) can cause unexpected binding behavior.
- Study notes: Check where this header is included in rtld/static init paths to confirm exact scope.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/memcpy-generic.c`
- Purpose: Builds a generic `memcpy` variant under a private symbol.
- Important symbols/config: `MEMCPY` renamed to `__memcpy_generic`; `libc_hidden_builtin_def` neutralized before including core source.
- Dependencies: `<string/memcpy.c>` macro contract; `IS_IN(libc)` build partitioning.
- Integration role: Baseline implementation used by resolver/early-init fallback.
- Risks: Wrapper relies on internals of included source file; macro drift can silently break symbol/export behavior.
- Study notes: Compare with resolver selection logic to see when generic is chosen over vector/noalignment.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/memcpy-vector.S`
- Purpose: Builds RVV-optimized `memcpy` as `__memcpy_vector`.
- Important symbols/config: `MEMCPY` macro rename; hidden-def macro disabled; includes `sysdeps/riscv/rvv/memcpy.S`.
- Dependencies: RVV assembly implementation and toolchain support.
- Integration role: High-performance backend candidate for IFUNC dispatch.
- Risks: Must be selected only on RVV-capable hardware/runtime; correctness depends on external resolver/hwcap checks.
- Study notes: Inspect RVV resolver conditions and ABI constraints for vector register use.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/memcpy_noalignment.S`
- Purpose: Specialized `memcpy` for CPUs with fast unaligned accesses.
- Important symbols/config: Defines `__memcpy_noalignment`; `BLOCK_SIZE = 16 * SZREG`; `.attribute unaligned_access, 1`; uses `REG_L/REG_S`, `SZREG`.
- Dependencies: `sysdep.h`, `sys/asm.h`, register-width-dependent macros (RV32 vs RV64).
- Integration role: Mid-path optimized backend likely chosen when hwprobe reports fast misaligned access.
- Risks: Performance-sensitive branch/layout complexity; any ABI/macro mismatch can cause subtle corruption. Assumes unaligned access is efficient/safe on selected CPUs.
- Study notes: Algorithm split: small tail (`<SZREG`), word-copy (`<BLOCK_SIZE`), pipelined block loop (`BLOCK_SIZE` chunks), then branchless tail handling. Verify against resolver condition `RISCV_HWPROBE_MISALIGNED_FAST`.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/memset-generic.c`
- Purpose: Builds generic `memset` as `__memset_generic`.
- Important symbols/config: `MEMSET` rename; neutralized `libc_hidden_builtin_def`; includes `<string/memset.c>`.
- Dependencies: Generic string implementation internals and `IS_IN(libc)`.
- Integration role: Safe fallback implementation for startup and non-optimized CPUs.
- Risks: Macro-wrapper fragility if upstream generic source changes macro expectations.
- Study notes: Pair with vector variant to map full memset dispatch tree.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/memset-vector.S`
- Purpose: Builds RVV-optimized `memset` as `__memset_vector`.
- Important symbols/config: `MEMSET` rename, hidden-def macro disabled, include `rvv/memset.S`.
- Dependencies: RVV backend implementation and runtime capability gating elsewhere.
- Integration role: Performance path in multiarch dispatch.
- Risks: Wrong dispatch on non-RVV hardware would fail; wrapper itself has no guard beyond build-time inclusion.
- Study notes: Validate interaction with IFUNC resolver and symbol versioning for memset family.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/strcat-generic.c`
- Purpose: Builds generic `strcat` as `__strcat_generic`.
- Important symbols/config: `STRCAT` rename; hidden-def macro disabled; includes `<string/strcat.c>`.
- Dependencies: Core generic `strcat` source.
- Integration role: Baseline `strcat` backend for multiarch selection/fallback.
- Risks: Same include-wrapper fragility pattern as other generic wrappers.
- Study notes: Confirm whether resolver prefers vector only for larger strings or always on supported CPUs.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/strcat-vector.S`
- Purpose: Builds RVV-based `strcat` as `__strcat_vector`.
- Important symbols/config: `STRCAT` rename, hidden-def macro disabled, include `rvv/strcat.S`.
- Dependencies: RVV string routine.
- Integration role: Optimized string concatenation backend.
- Risks: Depends on strict correctness around NUL scan/copy boundaries in external RVV implementation.
- Study notes: Review RVV `strcat.S` for overlap/termination behavior and test coverage.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/strcmp-generic.c`
- Purpose: Builds generic `strcmp` as `__strcmp_generic`.
- Important symbols/config: `STRCMP` rename; includes `<string/strcmp.c>` (no hidden-def override here).
- Dependencies: Generic `strcmp` source semantics/macros.
- Integration role: Reference implementation and fallback path.
- Risks: Different macro treatment vs other wrappers suggests symbol-handling nuance; worth verifying intended visibility.
- Study notes: Compare symbol map/output with other generic wrappers to understand why hidden-def suppression is omitted.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/strcmp-vector.S`
- Purpose: Builds RVV `strcmp` as `__strcmp_vector`.
- Important symbols/config: `STRCMP` rename; hidden-def macro disabled; includes `rvv/strcmp.S`.
- Dependencies: RVV compare routine and resolver gating.
- Integration role: Optimized lexicographic compare backend.
- Risks: Correctness-sensitive on first-difference detection and NUL handling across vector lanes.
- Study notes: Inspect how RVV implementation handles misalignment and short strings.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/strcpy-generic.c`
- Purpose: Builds generic `strcpy` as `__strcpy_generic`.
- Important symbols/config: `STRCPY` rename; hidden-def macro disabled; includes `<string/strcpy.c>`.
- Dependencies: Generic `strcpy` implementation.
- Integration role: Fallback and loader-safe path.
- Risks: Wrapper pattern inherits any internal macro changes from generic source.
- Study notes: Check whether fortified/builtin interactions remain correct with renamed internal symbol.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/strcpy-vector.S`
- Purpose: Builds RVV `strcpy` as `__strcpy_vector`.
- Important symbols/config: `STRCPY` rename; hidden-def macro disabled; includes `rvv/strcpy.S`.
- Dependencies: RVV backend and dispatch logic elsewhere.
- Integration role: Optimized copy-until-NUL backend.
- Risks: Must preserve exact return/value semantics while vectorizing termination scan.
- Study notes: Verify test coverage for short/unaligned strings and page-boundary cases.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/strlen-generic.c`
- Purpose: Builds generic `strlen` as `__strlen_generic`.
- Important symbols/config: `STRLEN` rename; includes `<string/strlen.c>` (no hidden-def override).
- Dependencies: Generic `strlen` source.
- Integration role: Baseline implementation used by startup redirection and fallback dispatch.
- Risks: Visibility/alias behavior differs from wrappers that override hidden-def macros.
- Study notes: Correlate with `dl-symbol-redir-ifunc.h` which explicitly redirects `strlen` early.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/strlen-vector.S`
- Purpose: Builds RVV `strlen` as `__strlen_vector`.
- Important symbols/config: `STRLEN` rename; hidden-def macro disabled; `weak_alias` undefined/redefined empty before including `rvv/strlen.S`.
- Dependencies: RVV `strlen` source that likely emits weak aliases by default.
- Integration role: Prevents duplicate/incorrect alias emission while packaging vector backend under private symbol.
- Risks: Alias suppression is easy to break if upstream `rvv/strlen.S` changes alias patterns.
- Study notes: This file is a strong indicator of symbol-management complexity in multiarch wrappers; inspect final symbol table.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/strncmp-generic.c`
- Purpose: Builds generic `strncmp` as `__strncmp_generic`.
- Important symbols/config: `STRNCMP` rename; hidden-def macro disabled; includes `<string/strncmp.c>`.
- Dependencies: Generic bounded-compare source.
- Integration role: Fallback/reference backend for dispatch.
- Risks: Macro-wrapper coupling to generic source internals.
- Study notes: Verify behavior parity with vector path for `n==0`, early NUL, and boundary lengths.

## FILE: `sources/base-system/glibc/sysdeps/riscv/multiarch/strncmp-vector.S`
- Purpose: Builds RVV `strncmp` as `__strncmp_vector`.
- Important symbols/config: `STRNCMP` rename; hidden-def macro disabled; includes `rvv/strncmp.S`.
- Dependencies: RVV bounded string compare implementation and runtime resolver.
- Integration role: Optimized bounded-compare backend in multiarch family.
- Risks: Off-by-one and termination conditions are high-risk in vectorized bounded compares.
- Study notes: Cross-check with generic tests plus RVV-specific stress cases to ensure identical semantics.

**Cross-file pattern note**
- Purpose: This directory is mostly wrapper glue that re-includes generic or RVV implementations under renamed private symbols for IFUNC-style multiarch dispatch.
- Key integration dependency not shown here: resolver/hwcap/hwprobe selection code determines when `__*_generic`, `__*_vector`, and `__memcpy_noalignment` are used.
- Main risk theme: symbol/alias macro contracts and resolver correctness are more fragile than the wrappers themselves.

