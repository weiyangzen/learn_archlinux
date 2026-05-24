# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc2_core_sse4.S

Source group: `group-003240-fbc8b4db6d48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc2_core_sse4.S`

- **Purpose:** Implements `_ZGVbN2v_erfc_sse4`, a 2-lane double-precision vector `erfc` kernel for SSE4 in SVML style, including fast-path polynomial approximation plus special-case fallback.
- **Core algorithm:** Uses tabulated anchors (`x0`, `erfc(x0)`, scaled `exp(-x0^2)`) and evaluates a correction polynomial in `D = x - x0` (as described in the header comment).  
- **Important symbols/config:**
  - Entry symbol: `_ZGVbN2v_erfc_sse4`
  - Data blob: `__svml_derfc_data_internal`
  - Table/layout offsets: `_erfc_tbl`, `_AbsMask`, `_MaxThreshold`, `_SgnMask`, `_TwoM128`, `_TwoP128`, `_UF_Threshold`, `_poly*`
  - Threshold constants clamp/index logic and underflow behavior (`_MaxThreshold = 3487/128`, `UF_Threshold`, `2^±128` helpers).
- **Special handling path:** Builds a lane mask for underflow/special-argument handling, then per-lane scalar fallback via `erfc@PLT` to preserve required FP exception/flag semantics.
- **Dependencies:**
  - `#include <sysdep.h>` for ABI/entry macros.
  - External scalar `erfc@PLT`.
  - Massive embedded constant table + polynomial coefficients in `.rodata`.
- **Integration role:** Low-level architecture-specific math primitive used by glibc’s x86_64 multiarch vector math stack; complements wider-lane variants selected elsewhere.
- **Risks/maintenance concerns:**
  - Extremely table/offset-coupled code; any layout drift breaks correctness.
  - Numerically delicate scaling (`2^-128`/`2^128`) and threshold logic; easy to regress edge cases.
  - Hand-written assembly has high verification cost and low readability.
- **Study notes:**
  - Read this alongside the matching non-SSE4/wider-lane `erfc` cores to compare approximation strategy reuse.
  - Validate understanding around lane-index derivation (`SRound`/bit-shifts) and why scalar fallback is “flags only” critical.

---

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc4_core-sse.S`

- **Purpose:** Thin SSE wrapper for 4-lane vector `erfc` symbol wiring.
- **Important symbols/config:**
  - `#define _ZGVdN4v_erfc _ZGVdN4v_erfc_sse_wrapper`
  - Includes shared implementation body from `../svml_d_erfc4_core.S`.
- **Dependencies:** Compile-time inclusion of shared assembly core; this file mainly renames/binds symbol for the SSE-specific build target.
- **Integration role:** Adapter layer that avoids duplicating core logic while producing the SSE-named exported/internal entry.
- **Risks/maintenance concerns:**
  - Behavior is inherited from included core; wrapper correctness depends on macro contract staying consistent.
  - Symbol aliasing mistakes here can silently misroute IFUNC-dispatched calls.
- **Study notes:** Track symbol flow from this wrapper into IFUNC selection in the C file to understand final runtime target resolution.

---

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc4_core.c`

- **Purpose:** Defines IFUNC-based runtime dispatch for `_ZGVdN4v_erfc` (4-lane double vector `erfc`) across CPU capabilities.
- **Important symbols/config:**
  - `#define SYMBOL_NAME _ZGVdN4v_erfc`
  - `#include "ifunc-mathvec-avx2.h"`
  - `libc_ifunc_redirected (REDIRECT_NAME, SYMBOL_NAME, IFUNC_SELECTOR ());`
  - Shared build hidden alias: `__GI__ZGVdN4v_erfc` via `__hidden_ver1(...)`.
- **Dependencies:** glibc IFUNC infrastructure and selector macros from `ifunc-mathvec-avx2.h`; target-specific implementations supplied by sibling asm objects/wrappers.
- **Integration role:** Central dispatch glue in multiarch pipeline; exports one logical symbol while selecting best implementation (e.g., AVX2-capable vs fallback variants).
- **Risks/maintenance concerns:**
  - Wrong selector/redirect wiring causes ABI-visible misdispatch or perf regressions.
  - Hidden symbol/versioning must remain aligned with shared-library visibility rules.
- **Study notes:**
  - Inspect `ifunc-mathvec-avx2.h` for exact selection policy.
  - Cross-check that all expected backend symbols (SSE wrapper and higher ISA versions) are present in the build graph.

