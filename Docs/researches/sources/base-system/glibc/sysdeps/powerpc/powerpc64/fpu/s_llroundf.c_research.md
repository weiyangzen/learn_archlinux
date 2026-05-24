# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/fpu/s_llroundf.c

Source group: `group-002948-cbd98eece1c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/fpu/Makefile`
- **Purpose:** Adds PowerPC64/libm build flags for math sources so GCC does not substitute incompatible builtin variants.
- **Important symbols/config:**  
  - `ifeq ($(subdir),math)` gates flags to math subdir only.  
  - `CFLAGS-s_llrint.c += -fno-builtin-lrintf -fno-builtin-llrintf -fno-builtin-lrintf32 -fno-builtin-llrintf32`  
  - `CFLAGS-s_llround.c += -fno-builtin-lroundf -fno-builtin-llroundf -fno-builtin-lroundf32 -fno-builtin-llroundf32`
- **Dependencies:** GNU make per-file `CFLAGS-*` mechanism; GCC builtin behavior.
- **Integration role:** Protects alias-based implementations (`float` entry points routed via `double` code paths) from compiler rewriting that would break signatures/ABI expectations.
- **Risks:** If new builtin names appear or compiler behavior changes, missing `-fno-builtin-*` entries could reintroduce miscompiles.
- **Study notes:** This file is policy glue for symbol-alias strategy, not algorithmic math logic.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/fpu/s_llrint.c`
- **Purpose:** Core PowerPC64 implementation of `llrint`/`lrint` and float aliases.
- **Important symbols/config:**  
  - Redirect macros around `<math.h>` (`NO_MATH_REDIRECT`, `__redirect_*`) avoid header redirection conflicts during symbol definition.  
  - `__llrint(double)` uses inline asm `fctid` for FP-to-int conversion.  
  - Aliasing: `strong_alias`, `libm_alias_double`, `libm_alias_float` map `__llrint`↔`__lrint` and float-facing symbols.
- **Dependencies:** `math.h`, `libm-alias-float.h`, `libm-alias-double.h`, PowerPC64 FPU instruction set.
- **Integration role:** Single low-level conversion implementation reused across double/float exported APIs via symbol aliases.
- **Risks:** Architecture-specific asm semantics (rounding mode, exceptions, NaN/overflow handling) are implicit; portability is intentionally limited to this sysdeps path.
- **Study notes:** Comment explains ABI reason float path can reuse double path (both passed in 64-bit FPRs on this ABI).

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/fpu/s_llrintf.c`
- **Purpose:** Stub marker indicating `llrintf` lives in `s_llrint.c`.
- **Important symbols/config:** No code; documentation-only file.
- **Dependencies:** Build system/source layout conventions.
- **Integration role:** Keeps expected file presence while centralizing implementation in alias host file.
- **Risks:** Easy to overlook during maintenance; changes must be made in `s_llrint.c`.
- **Study notes:** Treat as indirection breadcrumb, not executable source.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/fpu/s_llround.c`
- **Purpose:** PowerPC64 `llround`/`lround` implementation honoring IEEE/POSIX “halfway away from zero”.
- **Important symbols/config:**  
  - `_ARCH_PWR5X` fast path: `__builtin_round` + `math_opt_barrier` to prevent compiler from replacing with direct `llround` call under `-fno-math-errno`.  
  - Fallback path biases by `±0.5` under constraints, avoids bias for large magnitudes (`2^52` threshold), then converts with asm `fctidz` (toward-zero conversion).
  - Aliases export `__llround` and `__lround`.
- **Dependencies:** `math.h`, `libm-alias-double.h`, `math-barriers.h`, PowerPC64 asm.
- **Integration role:** Implements semantics not directly matched by PPC “round to nearest ties-to-even”.
- **Risks:** Edge-case-heavy logic (sub-0.5, integer detection, large odd integers) is sensitive; wrong threshold/branching can cause incorrect rounding or exception behavior.
- **Study notes:** Key idea is semantic emulation: software pre-adjustment + hardware toward-zero conversion.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/fpu/s_llroundf.c`
- **Purpose:** Float variant of `llroundf`/`lroundf` with analogous PPC-specific rounding strategy.
- **Important symbols/config:**  
  - `_ARCH_PWR5X` path mirrors double version with `__builtin_round` and barrier.  
  - Fallback uses float thresholds (`2^23`) and `fctidz` conversion.  
  - Redirect macros avoid header symbol collisions; alias macros export float-facing APIs.
- **Dependencies:** `math.h`, `libm-alias-float.h`, `math-barriers.h`, PPC asm.
- **Integration role:** Provides IEEE/POSIX away-from-zero rounding for float inputs on PPC64.
- **Risks:**  
  - Mixed `fabsf`/`fabs` usage introduces implicit float↔double conversions in one branch.  
  - Alias lines reference `__llround` for float exports; likely intentional cross-symbol mapping but non-obvious and easy to break.
- **Study notes:** Compare side-by-side with `s_llround.c`; only precision thresholds/types differ materially.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/fpu/s_lrint.c`
- **Purpose:** Stub noting `lrint` implementation is in `s_llrint.c`.
- **Important symbols/config:** No executable content.
- **Dependencies:** Source organization conventions.
- **Integration role:** Documents alias-based consolidation.
- **Risks:** Maintenance edits in wrong file if this note is ignored.
- **Study notes:** Follow symbol chain in `s_llrint.c` for real behavior.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/fpu/s_lround.c`
- **Purpose:** Stub noting `lround` is implemented via aliasing in `s_llround.c`.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Build/layout conventions.
- **Integration role:** Placeholder to keep per-function source mapping readable.
- **Risks:** Can hide where logic actually resides for newcomers.
- **Study notes:** Actual algorithm and exceptions live in `s_llround.c`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/fpu/s_lroundf.c`
- **Purpose:** Stub noting `__lroundf` implementation resides in `s_llroundf.c`.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Source layout conventions.
- **Integration role:** Documentation pointer for alias-centralized implementation.
- **Risks:** Same discoverability risk as other stubs.
- **Study notes:** Trace exported symbol aliases in `s_llroundf.c` for effective call graph.

