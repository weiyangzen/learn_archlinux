# Research: sources/base-system/glibc/sysdeps/x86/include/cpu-features-preferred_feature_index_1.def

Source group: `group-003225-609890a7e289`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/x86/include/cpu-features-preferred_feature_index_1.def`

**Purpose**
- Defines the canonical list of “preferred” x86 runtime tuning flags for `PREFERRED_FEATURE_INDEX_1`.
- Acts as a data file consumed via macro re-inclusion (X-macro pattern), not as standalone logic.

**Important symbols / configuration**
- `BIT(Fast_Rep_String)`, `BIT(Prefer_ERMS)`, `BIT(Prefer_No_AVX512)`, `BIT(Prefer_FSRM)`, `BIT(Prefer_EVEX512)`, etc.
- Includes both positive preferences (`Prefer_*`, `Fast_*`) and avoidance flags (`Avoid_*`, `Slow_*`), plus legacy arch hints (`I586`, `I686`).

**Dependencies**
- Consumed by `cpu-features.h` with temporary `#define BIT(x) ...` expansions to generate:
  - sequential `_bitindex_arch_*`
  - concrete `bit_arch_*` and `index_arch_*` constants

**Integration role**
- Central registry for preferred-feature bit positions; downstream code reads/writes `preferred[]` through generated constants and helper macros like `CPU_FEATURE_PREFERRED_P`.

**Risks**
- Order-sensitive: reordering or insertion changes bit positions and can silently alter runtime behavior.
- Width-sensitive: this list currently fits a single `unsigned int` bitfield; growth beyond 32 entries would require structural changes.

**Study notes**
- Treat this file as ABI-like internal contract for glibc x86 tunables/dispatch heuristics.
- When adding a preference, verify all users of `preferred[]` and diagnostics output stay aligned.

---

## FILE: `sources/base-system/glibc/sysdeps/x86/include/cpu-features.h`

**Purpose**
- Private x86 CPU feature model for glibc runtime/loader: CPUID presence, usability, architectural preferences, ISA levels, XSAVE sizing, and cache/threshold tuning data.
- Provides macros used across rtld/libc to query and gate optimized code paths.

**Important symbols / configuration**
- Core query/set macros:
  - `CPU_FEATURE_SET`, `CPU_FEATURE_UNSET`, `CPU_FEATURE_SET_ACTIVE`
  - `CPU_FEATURE_PRESENT_P`, `CPU_FEATURE_ACTIVE_P`, `CPU_FEATURE_USABLE_P`
  - public-style wrappers `HAS_CPU_FEATURE`, `CPU_FEATURE_USABLE`, `CPU_FEATURE_PREFERRED`
- Bit definitions for many CPUID leaves/registers: `bit_cpu_*` (SSE/AVX/AVX512/AMX/APX/etc.).
- Mapping tables:
  - `index_cpu_*` map each feature to CPUID leaf index (`CPUID_INDEX_*`)
  - `reg_*` map each feature to CPUID register (`eax/ebx/ecx/edx`)
- Preferred-feature generation:
  - includes `cpu-features-preferred_feature_index_1.def` twice to create `_bitindex_arch_*`, `bit_arch_*`, `index_arch_*`.
- XSTATE bits:
  - `bit_XMM_state`, `bit_YMM_state`, `bit_ZMM*`, `bit_XTILE*`, `bit_APX_state`.
- Main structs:
  - `cpu_features_basic`, `cpuid_registers`, `cpuid_feature_internal`, `cpu_features`.
- Accessor and init interfaces:
  - `_dl_x86_get_cpu_features()`, `_dl_x86_init_cpu_features()`, `_dl_cet_setup_features()`.
- Build/arch conditionals for CPUID and baseline assumptions:
  - `HAS_CPUID`, `HAS_I586`, `HAS_I686` vary by target (`__x86_64__`, `__i486__`, etc.).

**Dependencies**
- Includes `<bits/platform/x86.h>` for CPUID index constants and platform definitions.
- Tied to dynamic loader/glibc internals (`GLRO(dl_x86_cpu_features)`, `IS_IN(rtld/libc)`).
- Commented dependency: adding fields requires updating `sysdeps/x86/dl-diagnostics-cpu.c`.

**Integration role**
- Shared source of truth for CPU capability detection and runtime dispatch.
- Connects low-level CPUID probing to higher-level decisions in memcpy/memset/string routines, CET setup, TLS descriptor XSAVE sizing, and ISA/hwcaps decisions.

**Risks**
- Macro-heavy design is brittle: mismatched `bit_cpu_*`, `index_cpu_*`, `reg_*` triplets can produce subtle mis-detection.
- Feature expansion risk: preferred-feature bits currently single-word indexed (`PREFERRED_FEATURE_INDEX_MAX` currently one bucket).
- Architecture conditionals (`HAS_CPUID/HAS_I586/HAS_I686`) can change behavior significantly for old x86 targets.
- Struct layout changes can break diagnostics or assembly expectations if companion code is not updated.

**Study notes**
- Read this header together with the CPUID population logic in `cpu-features.c` to see how `cpuid` vs `active` is derived.
- Track three layers when reasoning about behavior:
  - hardware reports (`cpuid`)
  - OS/runtime-usable subset (`active`)
  - policy preference bits (`preferred`)
- For performance tuning, focus on threshold fields (`rep_movsb_*`, `*_non_temporal_threshold`) and preference flags (`Prefer_*`, `Avoid_*`).

