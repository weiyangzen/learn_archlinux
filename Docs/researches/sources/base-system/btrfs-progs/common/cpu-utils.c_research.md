# Research: sources/base-system/btrfs-progs/common/cpu-utils.c

- Purpose: Runtime detection and reporting of x86_64 CPU feature flags used by optimized code paths.
- Important symbols/config: Globals `__cpu_flags`, `__cpu_flags_orig`; detection in `cpu_detect_flags` via `__builtin_cpu_supports` and manual CPUID leaf 7 for SHA; controls via `cpu_set_level`, `cpu_reset_level`, display via `cpu_print_flags`.
- Dependencies: `cpu-utils.h`; x86 builtins/inline asm when available; fallback no-op implementations on non-x86_64.
- Integration role: Central feature gate for optional SIMD/crypto-accelerated routines across btrfs-progs.
- Risks: Feature masking is global mutable state; callers must coordinate when testing downgraded feature levels.
- Study notes: `cpu_set_level(topbit)` implements progressive capability limiting useful for testing fallback implementations.
