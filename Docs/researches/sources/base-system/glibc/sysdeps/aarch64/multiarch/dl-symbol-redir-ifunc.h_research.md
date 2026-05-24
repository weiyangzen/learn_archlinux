# Research: sources/base-system/glibc/sysdeps/aarch64/multiarch/dl-symbol-redir-ifunc.h

Source group: `group-002631-cec574f64ff6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/Makefile`
- **Purpose:** Registers AArch64 multiarch string/memory routine objects for glibc’s `string` subdir build.
- **Important symbols/config:** `sysdep_routines += ...` list is the authoritative build-time inventory (`memcmp_*`, `memcpy_*`, `memmove_*`, `memset_*`, `strlen_*`).
- **Dependencies:** Glibc make logic (`subdir == string`), matching source filenames and exported symbols.
- **Integration role:** If a routine is omitted here, its implementation cannot participate in IFUNC selection.
- **Risks:** Build list drift from selector files (`*.c`, `ifunc-impl-list.c`) causes unresolved symbols or dead code.
- **Study notes:** Treat this as the first consistency checkpoint when auditing new CPU-specific variants.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/dl-symbol-redir-ifunc.h`
- **Purpose:** Forces loader/static-init context to use generic `memset`/`strlen` symbols.
- **Important symbols/config:** `asm ("memset = __memset_generic");`, `asm ("strlen = __strlen_generic");`.
- **Dependencies:** Generic implementations must exist and be safe during early runtime linker stages.
- **Integration role:** Avoids IFUNC complexity/feature-dependent paths during rtld/bootstrap.
- **Risks:** If generic symbols change names/visibility, early init can fail subtly.
- **Study notes:** This file is about bootstrap safety, not peak performance.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/ifunc-impl-list.c`
- **Purpose:** Enumerates available IFUNC implementations for `memcmp/memcpy/memmove/memset/strlen`.
- **Important symbols/config:** `__libc_ifunc_impl_list`, `INIT_ARCH()`, `IFUNC_IMPL`, `IFUNC_IMPL_ADD`, feature gates (`sve`, `mops`, `zva_size`, `mte`).
- **Dependencies:** `init-arch.h`, glibc CPU feature globals, all listed implementation symbols.
- **Integration role:** Supports introspection/testing and keeps selectable implementations centrally declared.
- **Risks:** Selector logic in per-function files can diverge from this list ordering/conditions.
- **Study notes:** Compare this matrix against each `select_*_ifunc` body when validating behavior.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/init-arch.h`
- **Purpose:** Defines `INIT_ARCH()` feature snapshot for IFUNC decisions.
- **Important symbols/config:** `midr`, `zva_size`, `bti`, `mte`, `sve`, `mops`; `MTE_ENABLED()` from `GLRO(dl_hwcap2) & HWCAP2_MTE`.
- **Dependencies:** `ldsodefs.h`, auxv/hwcap population by dynamic loader.
- **Integration role:** Shared feature plumbing used by all AArch64 IFUNC selectors.
- **Risks:** Feature detection correctness directly controls routine safety/perf; MTE handling is especially sensitive.
- **Study notes:** Central place for adding/removing hardware gates.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memcmp.c`
- **Purpose:** IFUNC dispatcher for `memcmp` in libc.
- **Important symbols/config:** `select_memcmp_ifunc()`, `IS_KUNPENG950(midr)`, fallback `__memcmp_generic`.
- **Dependencies:** `init-arch.h`, hidden impl symbols, `libc_ifunc`/`strong_alias`.
- **Integration role:** Chooses Kunpeng950 SVE path only when gated; else generic.
- **Risks:** Very narrow specialization (only one tuned path) may underuse other SVE-capable CPUs.
- **Study notes:** Good minimal example of MIDR-based specialization.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memcmp_generic.S`
- **Purpose:** Binds generic memcmp entry (`__memcmp_generic`) to shared core `../memcmp.S`.
- **Important symbols/config:** `#define MEMCMP __memcmp_generic`, optional `__GI_memcmp` alias in shared builds.
- **Dependencies:** Core algorithm in parent `../memcmp.S`.
- **Integration role:** Provides stable baseline implementation used by IFUNC fallback and internal libc calls.
- **Risks:** Macro/alias misuse can create symbol visibility or PLT regressions.
- **Study notes:** Pattern repeated in generic wrappers for other functions.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memcmp_kunpeng950.S`
- **Purpose:** SVE-optimized `memcmp` for Huawei Kunpeng 950.
- **Important symbols/config:** `.arch armv8.2-a+sve`, predicate loops (`whilelo`/`cmpne`), 4×VL unroll, mismatch sign recovery via `cmphi`+`cneg`.
- **Dependencies:** Requires SVE and Kunpeng selector gate.
- **Integration role:** High-throughput compare path selected by MIDR+SVE.
- **Risks:** Highly microarchitecture-specific; correctness around first mismatch ordering is critical.
- **Study notes:** Tail handling and mismatch sign logic are key audit points.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memcpy.c`
- **Purpose:** IFUNC dispatcher for `memcpy`.
- **Important symbols/config:** Priority: `mops` > `sve` (Kunpeng950/A64FX/generic SVE) > `oryon1` > generic.
- **Dependencies:** `INIT_ARCH()`, MIDR helpers (`IS_KUNPENG950`, `IS_A64FX`, `IS_ORYON1`), impl symbols.
- **Integration role:** Central runtime policy balancing ISA features and CPU-specific tuning.
- **Risks:** Priority choices impact both performance and determinism across heterogeneous systems.
- **Study notes:** Compare with `ifunc-impl-list.c` to ensure declared/actual preference alignment.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memcpy_a64fx.S`
- **Purpose:** A64FX-tuned SVE `memcpy` plus paired `memmove` implementation.
- **Important symbols/config:** VL-agnostic paths, 8×unroll macros, alignment strategy, backward loop for overlap in `__memmove_a64fx`.
- **Dependencies:** SVE (`armv8.2-a+sve`), selector via MIDR.
- **Integration role:** Specialized fast path for Fujitsu A64FX workloads.
- **Risks:** Complex overlap/alignment code has high maintenance burden; shared labels/macros tie memcpy/memmove tightly.
- **Study notes:** Verify small/medium/large thresholds and overlap transitions.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memcpy_generic.S`
- **Purpose:** Exposes generic `__memcpy_generic` and `__memmove_generic` from shared `../memcpy.S`.
- **Important symbols/config:** `MEMCPY`/`MEMMOVE` macro remaps, `__GI_memcpy`/`__GI_memmove` aliases.
- **Dependencies:** Parent `../memcpy.S` implementation.
- **Integration role:** Baseline for IFUNC fallbacks and non-specialized CPUs.
- **Risks:** Comment typo (`and__memmove`) is harmless but indicates copy/edit churn.
- **Study notes:** Confirms generic memmove comes from same core file as memcpy.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memcpy_kunpeng950.S`
- **Purpose:** Kunpeng950-optimized `memcpy`.
- **Important symbols/config:** Mixed SVE+NEON style; short-copy split (`<=128`), aligned long loop with 64B chunks.
- **Dependencies:** Selector gating on MIDR/SVE.
- **Integration role:** Preferred SVE path for Kunpeng in memcpy selector.
- **Risks:** Assumes unaligned access behavior and specific cache/memory characteristics.
- **Study notes:** Check boundary cases at 64/128 transitions.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memcpy_mops.S`
- **Purpose:** Implements `memcpy` using AArch64 MOPS instructions.
- **Important symbols/config:** Raw opcodes for `cpyfp/cpyfm/cpyfe`.
- **Dependencies:** Hardware MOPS support; selector gate `mops`.
- **Integration role:** Highest-priority memcpy path when MOPS available.
- **Risks:** `.inst` encoding obscures readability; toolchain/disassembly support matters for debugging.
- **Study notes:** Minimal code, correctness relies almost entirely on ISA semantics.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memcpy_oryon1.S`
- **Purpose:** Oryon1-tuned `memcpy` and `memmove`.
- **Important symbols/config:** Size-tiered strategy (small/medium/large), overlap-safe front paths, backward move loop, optional non-temporal path for very large copies (`>=32768`).
- **Dependencies:** MIDR gate `IS_ORYON1`.
- **Integration role:** Non-SVE specialized path for Oryon-class cores.
- **Risks:** Many threshold-dependent branches; overlap and tail correctness are critical.
- **Study notes:** Good reference for combining memcpy/memmove in one tuned file.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memcpy_sve.S`
- **Purpose:** Generic SVE-optimized `memcpy` and `memmove`.
- **Important symbols/config:** Size buckets (`<=128`, medium, long), software-pipelined 64B loops, overlap-triggered backward path for memmove.
- **Dependencies:** SVE capability and selector routing.
- **Integration role:** Default SVE path when no higher-priority CPU-specific version applies.
- **Risks:** Overlap detection in large moves is central safety point.
- **Study notes:** Compare long-copy structure with A64FX/Kunpeng variants for tuning differences.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memmove.c`
- **Purpose:** IFUNC dispatcher for `memmove`.
- **Important symbols/config:** Priority: `mops` > `sve` (`a64fx` or generic SVE) > generic.
- **Dependencies:** `INIT_ARCH`, implementation symbols.
- **Integration role:** Runtime routing for overlap-safe copy primitive.
- **Risks:** No Oryon/Kunpeng memmove specialization here; performance may differ from memcpy on those CPUs.
- **Study notes:** Intentional asymmetry vs memcpy selector is worth documenting in perf investigations.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memmove_mops.S`
- **Purpose:** MOPS-based `memmove`.
- **Important symbols/config:** Raw opcodes `cpyp/cpym/cpye`.
- **Dependencies:** MOPS feature detection.
- **Integration role:** Fast-path memmove when ISA supports dedicated move operations.
- **Risks:** As with other `.inst` MOPS files, hard to inspect manually.
- **Study notes:** Symmetric with `memcpy_mops.S` structure.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memset.c`
- **Purpose:** IFUNC dispatcher for `memset`.
- **Important symbols/config:** Priority: `mops` > SVE(A64FX+ZVA256 or SVE+ZVA64) > Oryon1+ZVA64 > Kunpeng920 > ZVA64 > generic.
- **Dependencies:** `INIT_ARCH`, MIDR checks, `zva_size`.
- **Integration role:** Chooses among many memset strategies, strongly influenced by ZVA properties.
- **Risks:** Conditional complexity; wrong ZVA gating can hurt correctness/perf.
- **Study notes:** Most policy-dense selector in this group.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memset_a64fx.S`
- **Purpose:** A64FX-tuned SVE `memset` with cache-aware behavior.
- **Important symbols/config:** L1/L2 constants, prefetch distances, VL-agnostic unrolls, optional `dc zva` path for large zero fills.
- **Dependencies:** SVE + expected cache/ZVA characteristics (selected only with `zva_size==256` in C selector).
- **Integration role:** High-performance fill path for A64FX.
- **Risks:** Microarchitecture heuristics (prefetch, branch workaround, thresholds) may age poorly on revisions.
- **Study notes:** Distinguishes prefetch vs ZVA regimes; review comments for rationale.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memset_generic.S`
- **Purpose:** Generic internal `__memset_generic` wrapper around `../memset.S`.
- **Important symbols/config:** `MEMSET` remap, `__GI_memset` alias, rtld strong alias.
- **Dependencies:** Core `../memset.S`.
- **Integration role:** Baseline and rtld-safe generic memset backing.
- **Risks:** Dual libc/rtld alias paths require symbol consistency.
- **Study notes:** Works with `dl-symbol-redir-ifunc.h` bootstrap redirection.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memset_kunpeng.S`
- **Purpose:** Kunpeng-optimized NEON-style `memset`.
- **Important symbols/config:** Size-split fast paths, long unrolled store loop, alignment biasing.
- **Dependencies:** Selected for `IS_KUNPENG920`.
- **Integration role:** CPU-specific alternative before generic/zva fallback.
- **Risks:** Long-loop bias math is compact but easy to misread; boundary correctness important.
- **Study notes:** Does not require SVE despite Kunpeng branding.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memset_mops.S`
- **Purpose:** MOPS-based `memset`.
- **Important symbols/config:** Raw `setp/setm/sete` opcodes.
- **Dependencies:** MOPS hardware capability.
- **Integration role:** Top-priority memset path when available.
- **Risks:** Low readability/debuggability due to opcode literals.
- **Study notes:** Tiny implementation, big reliance on CPU feature gate correctness.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memset_oryon1.S`
- **Purpose:** Oryon1-tuned `memset` with optional non-temporal and ZVA paths.
- **Important symbols/config:** Byte replication via `bfi`, thresholds (96/256/32768), `dc zva` only for zero-fill path.
- **Dependencies:** MIDR Oryon1 + `zva_size==64` selector condition.
- **Integration role:** Preferred Oryon path over generic `zva64`.
- **Risks:** Multiple long-path variants increase chance of edge-case regressions.
- **Study notes:** Distinguishes “large non-zero” vs “large zero” behavior explicitly.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memset_sve_zva64.S`
- **Purpose:** SVE-optimized memset specialized for `zva_size == 64`.
- **Important symbols/config:** small/medium/long branches, optional ZVA loop for large zero fills, fallback no-ZVA loop.
- **Dependencies:** SVE plus ZVA64 property.
- **Integration role:** Main SVE memset path for common ZVA64 systems (non-A64FX-ZVA256 case).
- **Risks:** Mixed register aliasing (`off`/`dst` both `x3`, `dstend2`/`vlen` both `x5`) is intentional but readability-poor.
- **Study notes:** Audit carefully for alias-driven maintenance mistakes.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/memset_zva64.S`
- **Purpose:** Generic-ish `memset` build variant forcing ZVA64-only behavior.
- **Important symbols/config:** `#define ZVA64_ONLY 1`, `MEMSET __memset_zva64`, includes `../memset.S`.
- **Dependencies:** Parent memset core supports `ZVA64_ONLY` compile-time specialization.
- **Integration role:** Non-SVE fallback optimized for systems reporting ZVA size 64.
- **Risks:** Behavior tightly coupled to compile-time macro contract in shared source.
- **Study notes:** Minimal wrapper; logic lives in parent assembly.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/strlen.c`
- **Purpose:** IFUNC dispatcher for `strlen`.
- **Important symbols/config:** `libc_ifunc (__strlen, (mte ? __strlen_generic : __strlen_asimd));`.
- **Dependencies:** `INIT_ARCH`-provided `mte`, generic and ASIMD implementations.
- **Integration role:** Chooses MTE-safe generic version when tag checking may be enabled.
- **Risks:** Performance tradeoff under MTE; correctness prioritized over SIMD speed.
- **Study notes:** Very clear example of safety-first feature gate.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/strlen_asimd.S`
- **Purpose:** High-performance SIMD `strlen` (not MTE-compatible).
- **Important symbols/config:** 32-byte early probes, page-cross handling, SIMD reduction (`uminp`/`cmeq`), endianness branches.
- **Dependencies:** Advanced SIMD, unaligned loads, MTE must be disabled by selector.
- **Integration role:** Fast default `strlen` on non-MTE paths.
- **Risks:** Page-boundary and bitmask math are subtle; correctness bugs would be severe.
- **Study notes:** Entry/page-cross and loop path are the two main audit regions.

### `sources/base-system/glibc/sysdeps/aarch64/multiarch/strlen_generic.S`
- **Purpose:** Exposes `__strlen_generic` wrapper using common `../strlen.S`.
- **Important symbols/config:** `STRLEN __strlen_generic`, disables weak alias remap, shared alias `__GI_strlen`, rtld strong alias.
- **Dependencies:** Parent `../strlen.S`.
- **Integration role:** MTE-safe fallback and loader-safe generic target.
- **Risks:** Alias overrides are delicate; symbol-resolution regressions are possible if macro contracts change.
- **Study notes:** Complements `dl-symbol-redir-ifunc.h` and `strlen.c` MTE policy.

