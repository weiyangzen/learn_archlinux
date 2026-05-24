# Research: sources/graphics/mesa/src/amd/vpelib/src/utils/custom_float.c

Source group: `group-020766-a97c5e5b8877`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vpelib/src/utils/conversion.c`

- **Purpose**: Converts between `fixed31_32` values and packed integer/fraction register encodings used by VPE hardware-facing paths (notably S2.13-style matrix coefficients).
- **Important symbols/configuration**:
  - `DIVIDER`, `S2D13_MIN`, `S2D13_MAX`: define clamp range for signed 2.13 conversion.
  - `conv_fixed_point_to_int_frac(...)`: core packer for signed fixed-point bitfields (`integer_bits`, `fractional_bits` configurable).
  - `conv_convert_float_matrix(...)`: batch converts/clamps matrix coefficients to 16-bit packed values.
  - `vpe_convfix31_32(...)`: decodes a packed 16-bit 2.13-like input into `fixed31_32`.
  - `vpe_float_to_S1n(...)`: float-to-S1.N conversion with clamp and sign-aware rounding.
- **Dependencies**: `conversion.h` and fixed-point primitives (`vpe_fixpt_*`) from the fixed-point utility layer.
- **Integration role**: Bridge between math-domain coefficients and hardware register field layouts.
- **Risks**:
  - Bit math is format-sensitive; wrong `integer_bits/fractional_bits` gives silent misencoding.
  - Clamp/saturation behavior may hide upstream out-of-range values.
  - Shift widths based on runtime params can be fragile if unexpected bit sizes are passed.
- **Study notes**: Validate expected on-wire formats at call sites (especially sign-bit position and saturate behavior).

---

### `sources/graphics/mesa/src/amd/vpelib/src/utils/custom_float.c`

- **Purpose**: Converts `fixed31_32` values into configurable custom-float packed integers.
- **Important symbols/configuration**:
  - `struct custom_float_format`: controls `sign`, `mantissa_bits`, `exponenta_bits`.
  - `build_custom_float(...)`: normalizes magnitude around `[1, 2)`-style range, computes biased exponent and mantissa.
  - `setup_custom_float(...)`: packs mantissa/exponent/sign bits into output word.
  - `vpe_convert_to_custom_float_format(...)`: public wrapper combining build + pack.
- **Dependencies**: `custom_float.h`, fixed-point helpers, `VPE_ASSERT`.
- **Integration role**: Generic custom-float serializer for hardware blocks that do not use standard IEEE bit layouts.
- **Risks**:
  - Underflow path flushes to zero; no explicit subnormal modeling.
  - Overflow/mask handling depends on assertions plus clamp-to-mask fallback.
  - No IEEE NaN/Inf semantics here (value domain comes from fixed-point path).
- **Study notes**: Compare this path with `custom_fp16.c`; both solve similar packing with different numeric bases (`fixed31_32` vs `double`).

---

### `sources/graphics/mesa/src/amd/vpelib/src/utils/custom_fp16.c`

- **Purpose**: Converts `double` to several custom float encodings (including FP16-like), plus a decode helper for one specific 1/6/12 layout.
- **Important symbols/configuration**:
  - `struct vpe_custom_float_format2`: format descriptor (`mantissaBits`, `exponentaBits`, sign flag).
  - `build_custom_float(...)`: magnitude normalization and exponent/mantissa extraction using `double`.
  - `setup_custom_float(...)` / `setup_custom_float_generic(...)`: pack bits with format-specific range checks.
  - `vpe_convert_from_float_to_custom_float(...)`: asserts FP16 config (`sign=1, mantissa=10, exponent=5`).
  - `vpe_from_1_6_12_to_double(...)`: decode path for sign+6-exp+12-frac representation.
  - `vpe_convert_from_float_to_fp16(...)`: convenience wrapper for FP16 conversion.
- **Dependencies**: `math.h` (`pow`), `vpe_assert.h`, `custom_fp16.h`.
- **Integration role**: Floating-point boundary for components that operate with `double` inputs and require packed custom-float outputs.
- **Risks**:
  - Multiple hardcoded format branches; unsupported formats return `false`.
  - Mantissa conversion truncates (not full IEEE rounding behavior).
  - NaN/Inf handling in decode returns failure instead of representing those values.
- **Study notes**: Check whether production paths rely on strict IEEE-754 conformance; this implementation is format-pragmatic rather than standards-complete.

---

### `sources/graphics/mesa/src/amd/vpelib/src/utils/fixpt31_32.c`

- **Purpose**: Core fixed-point (`31.32`) arithmetic and transcendental utility implementation for VPE math.
- **Important symbols/configuration**:
  - Macros: `FRACTIONAL_PART_MASK`, `GET_INTEGER_PART`, `GET_FRACTIONAL_PART`.
  - Constructors/ops: `vpe_fixpt_from_fraction`, `vpe_fixpt_mul`, `vpe_fixpt_sqr`, `vpe_fixpt_recip`.
  - Transcendentals: `vpe_fixpt_sinc`, `vpe_fixpt_sin`, `vpe_fixpt_cos`, `vpe_fixpt_exp`, `vpe_fixpt_log`.
  - Hardware-pack helpers: `ux_dy`, `clamp_ux_dy`, `vpe_fixpt_u*d*` variants, `vpe_double_to_fixed_point`.
- **Dependencies**: `fixed31_32.h` constants/types, `calc_u64.h` (`div64_u64_rem`, `div64_s64`), `VPE_ASSERT`.
- **Integration role**: Foundational numeric layer consumed by conversion/formatting modules and likely coefficient programming paths.
- **Risks**:
  - Heavy reliance on assertions for overflow/domain safety; release behavior depends on assert policy.
  - Series/iterative methods (`exp`, `log`, trig) trade precision for bounded compute; edge accuracy should be validated.
  - Bit-mask conversion helpers can silently clip/wrap if caller assumptions are wrong.
- **Study notes**: If debugging coefficient mismatches, inspect this file first; many downstream encoders assume these primitives are exact enough.

---

### `sources/graphics/mesa/src/amd/vpelib/src/utils/vector.c`

- **Purpose**: Minimal dynamic array (`vpe_vector`) for generic element storage.
- **Important symbols/configuration**:
  - `vpe_vector_create(...)`: allocates struct + backing storage.
  - `vpe_vector_push(...)`: doubles capacity and appends by `memcpy`.
  - `vpe_vector_get(...)`, `vpe_vector_erase(...)`, `vpe_vector_clear(...)`, `vpe_vector_free(...)`.
  - Internal `vector_realloc(...)`: alloc/copy/free resize strategy.
- **Dependencies**: `vector.h`, `vpe_priv.h`, allocator wrappers `vpe_zalloc`/`vpe_free`, `memcpy`.
- **Integration role**: Utility container likely used in VPE internals where C standard containers are unavailable.
- **Risks**:
  - `vpe_vector_push` mutates `capacity` before realloc success; failure can leave inconsistent metadata.
  - `vpe_vector_free` lacks null check on `vector`.
  - `vpe_vector_erase` computes unused pointers (`new_first_empty_element`, `last_element`), suggesting leftover/debug-era code.
  - No element destructor hooks; only raw byte storage semantics.
- **Study notes**: Good candidate for hardening (realloc failure handling, invariant checks, optional shrink/cleanup semantics).

