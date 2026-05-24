# Research: sources/base-system/glibc/sysdeps/arm/fpu/math-use-builtins-fma.h

Source group: `group-002664-cea4700f5115`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/arm/fpu/math-use-builtins-fma.h`

**Purpose**
- Architecture-specific feature gate for libm fused-multiply-add builtins on ARM FPU targets.

**Important symbols / configuration**
- `USE_FMA_BUILTIN`:
  - Set to `1` if `__ARM_FEATURE_FMA` and `(__ARM_FP & 0x4)` are true.
  - Can be forced back to `0` by the later `#else` tied to the `USE_FMAF_BUILTIN` check.
- `USE_FMAF_BUILTIN`:
  - Set to `1` if `__ARM_FEATURE_FMA` and `(__ARM_FP & 0x2)` are true; otherwise `0`.
- `USE_FMAL_BUILTIN` and `USE_FMAF128_BUILTIN` are always `0`.

**Dependencies**
- Compiler-provided ARM feature macros:
  - `__ARM_FEATURE_FMA`
  - `__ARM_FP` bitmask semantics.

**Integration role**
- Feeds macro decisions used by math internals to choose whether to use compiler FMA builtins vs fallback implementations for `fma`/`fmaf` families.

**Risks / caveats**
- Preprocessor ordering is subtle: the second conditional’s `#else` resets both `USE_FMA_BUILTIN` and `USE_FMAF_BUILTIN` to `0`, so correctness depends on expected `__ARM_FP` bit relationships.
- Long double / float128 FMA builtins are intentionally disabled, which may limit optimization on targets/toolchains that could support them.

**Study notes**
- Verify ARM `__ARM_FP` bit definitions assumed by glibc for single vs double precision.
- Trace where these macros are consumed in libm to confirm fallback paths and performance impact.

---

### FILE: `sources/base-system/glibc/sysdeps/arm/fpu/math_private.h`

**Purpose**
- ARM sysdeps wrapper over generic `math_private.h`, setting target-specific math configuration before including the next header in the chain.

**Important symbols / configuration**
- `TOINT64_INTRINSICS 0`:
  - Explicitly disables int64→double conversion intrinsics due to known libgcc rounding-mode issue (GCC bug 91970, referenced in comment).

**Dependencies**
- `<stdint.h>` for integer types.
- `#include_next <math_private.h>` relies on include search order and glibc sysdeps layering.

**Integration role**
- Injects ARM-specific policy (`TOINT64_INTRINSICS`) into shared math internals, ensuring safer conversion behavior under non-default rounding modes.

**Risks / caveats**
- `include_next` behavior is path-order sensitive; sysdeps ordering mistakes could bypass intended override.
- Header comment says “AArch64 version” while path is ARM FPU sysdeps; likely harmless but can confuse maintainers/researchers.

**Study notes**
- Locate uses of `TOINT64_INTRINSICS` in libm to understand exact codegen/runtime behavior changes.
- Check whether the referenced GCC/libgcc bug status changed across toolchain versions used by this tree.

