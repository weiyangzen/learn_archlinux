# Research: sources/graphics/mesa/src/amd/vpelib/src/utils/inc/custom_float.h

Source group: `group-020767-640b33f980a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vpelib/src/utils/inc/calc_u64.h`
- **Purpose:** Tiny compatibility/utility header for 64-bit division helpers, including quotient+remainder variants.
- **Important symbols/config:** `div_u64_rem`, `div_u64`, `div64_u64`, `div64_u64_rem`, `div64_s64`; all are `static inline` wrappers over C `/` and `%`.
- **Dependencies:** Standard integer headers only (`stdint.h`, etc.); C/C++ linkage guards.
- **Integration role:** Gives callsites Linux-kernel-style helper names without pulling kernel headers; keeps arithmetic call signatures consistent across vpelib code.
- **Risks:** No zero-divisor checks; remainder pointer must be non-null for `*_rem`; signed division semantics rely on C implementation guarantees (modern compilers are fine, but still worth noting).
- **Study notes:** Behavior is intentionally minimal: no saturation, no error codes, no overflow handling.

### `sources/graphics/mesa/src/amd/vpelib/src/utils/inc/conversion.h`
- **Purpose:** Declares conversion helpers between `fixed31_32`, integer/fraction packed formats, float matrices, and S1.n encodings.
- **Important symbols/config:** `conv_fixed_point_to_int_frac`, `conv_convert_float_matrix`, `vpe_convfix31_32`, `vpe_float_to_S1n`.
- **Dependencies:** `fixed31_32.h` type definitions; C/C++ linkage guards.
- **Integration role:** Boundary layer from internal fixed-point math to hardware/programming-friendly bitfield representations.
- **Risks:** Header exposes bit-width parameters (`integer_bits`, `fractional_bits`, `N`) but no contracts here for range/clamping/rounding policy; correctness depends on implementation and caller discipline.
- **Study notes:** Pair with implementation to confirm rounding mode and overflow policy before changing hardware programming paths.

### `sources/graphics/mesa/src/amd/vpelib/src/utils/inc/custom_float.h`
- **Purpose:** Declares generic conversion from `fixed31_32` to caller-defined custom floating-point layout.
- **Important symbols/config:** `struct custom_float_format { mantissa_bits, exponenta_bits, sign }`; `vpe_convert_to_custom_float_format(...)`.
- **Dependencies:** `fixed31_32.h`, std integer/bool headers.
- **Integration role:** Reusable abstraction for non-IEEE or register-specific float encodings.
- **Risks:** Typo-like field name `exponenta_bits` is API surface (must stay consistent); unclear in header how NaN/Inf/denormals/overflow are handled; output pointer required.
- **Study notes:** Treat return `bool` as primary validity signal; inspect impl for exact encoding rules and failure conditions.

### `sources/graphics/mesa/src/amd/vpelib/src/utils/inc/custom_fp16.h`
- **Purpose:** Declares conversion utilities focused on FP16 and generic custom-float conversions from `double`.
- **Important symbols/config:**  
  `union custom_float_format_flags2` (sign flag bitfield),  
  `struct vpe_custom_float_format2` (`mantissaBits`, `exponentaBits`, `flags`),  
  `struct vpe_custom_float_value2` (decoded pieces),  
  conversion APIs including `vpe_convert_from_float_to_fp16` and generic/ex variants.
- **Dependencies:** std bool/int headers only; no `extern "C"` guard in this header.
- **Integration role:** Likely used when programming hardware fields requiring FP16 or custom compact floating formats with explicit sign/exponent/mantissa control.
- **Risks:** Bitfield/`unsigned int` layout can be compiler/ABI-sensitive; API naming overlaps with `custom_float.h` concepts but uses different structs/types; missing C++ linkage guard may matter in mixed-language builds.
- **Study notes:** Compare with `custom_float.h` users to understand why two custom-float APIs coexist and whether one is legacy.

### `sources/graphics/mesa/src/amd/vpelib/src/utils/inc/fixed31_32.h`
- **Purpose:** Core fixed-point math API for signed 31.32 representation (1 sign bit, 31 integer bits, 32 fractional bits).
- **Important symbols/config:**  
  `struct fixed31_32 { long long value; }`,  
  constants (`vpe_fixpt_zero`, `one`, `half`, `pi`, `ln2`, etc.),  
  inline arithmetic/comparison/shift/clamp/rounding helpers,  
  declared non-inline heavy ops (`vpe_fixpt_mul`, `sinc/sin/cos`, `exp/log`, conversion-to-packed formats).
- **Dependencies:** std integer/bool/limits headers plus `vpe_assert.h` (`VPE_ASSERT` overflow guards); C/C++ linkage guards.
- **Integration role:** Numeric backbone for color/scaler/geometry-style calculations where deterministic fixed-point behavior is preferred over float.
- **Risks:**  
  Division by zero and invalid-domain transcendental usage are caller-responsibility in several APIs.  
  Overflow behavior is assert-based, not recoverable at runtime in release without asserts.  
  Right shift helper manually handles sign, which may differ from arithmetic shift expectations in edge cases.  
  `vpe_fixpt_floor/ceil/round` return `int`, so large fixed values can truncate on 32-bit `int`.
- **Study notes:** This header mixes API declarations and many inline semantics; any numerical behavior change here has wide blast radius.

### `sources/graphics/mesa/src/amd/vpelib/src/utils/inc/vector.h`
- **Purpose:** Declares a simple dynamically-resized generic vector container for vpelib.
- **Important symbols/config:** `struct vpe_vector` (`element`, `num_elements`, `capacity`, `element_size`, `vpe_priv` allocator context) and APIs: `create/get/push/erase/clear/free`.
- **Dependencies:** `vpe_types.h` (for `size_t` and project types), forward-declared `struct vpe_priv`.
- **Integration role:** Shared utility container using vpe instance-owned allocation/free paths, so memory lifecycle integrates with library context.
- **Risks:** `void*`/manual `element_size` design has no type safety; bounds/error behavior not documented in header (`get`, `erase`); allocator correctness depends on valid `vpe_priv`.
- **Study notes:** Check implementation for growth policy, erase memmove cost, and out-of-range handling before performance-sensitive or safety-critical use.

