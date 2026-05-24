# Research: sources/virtualization-containers/qemu/include/fpu/softfloat-helpers.h

Source group: `group-036368-ce0f9d42381f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/fpu/softfloat-helpers.h`

**Purpose**
- Minimal inline accessor layer for `float_status`, intended for code that needs status/mode setup without pulling full softfloat operation APIs.

**Important symbols/config**
- Setters/getters for status knobs: rounding (`set_float_rounding_mode`), exceptions (`set_float_exception_flags`), tininess detection, FTZ behavior (`set_flush_to_zero`, `set_flush_inputs_to_zero`, `set_float_ftz_detection`), NaN policy (`set_default_nan_mode`, `set_float_2nan_prop_rule`, `set_float_3nan_prop_rule`, `set_float_infzeronan_rule`, `set_float_default_nan_pattern`), and floatx80 behavior/precision.
- All are `static inline`, directly mutating struct fields (no validation/assertions here).

**Dependencies**
- `fpu/softfloat-types.h` for `float_status` and enum types.

**Integration role**
- Central lightweight API for CPU/target initialization paths that configure floating-point semantics before invoking arithmetic helpers.

**Risks**
- No defensive checks: invalid combinations can be set (e.g., missing NaN propagation rules when needed).
- Direct flag overwrite helpers can clobber previously accumulated exception state if misused.

**Study notes**
- Treat this as policy wiring, not arithmetic logic; correctness depends on consistent `float_status` setup across target CPU models.

---

## `sources/virtualization-containers/qemu/include/fpu/softfloat-macros.h`

**Purpose**
- Inline low-level integer primitives used by softfloat core algorithms: multiword shifts, jamming shifts, multiword add/sub/mul, comparisons, and approximation helpers for division/sqrt steps.

**Important symbols/config**
- Bit-merge shifts: `shl_double`, `shr_double` (x86_64 asm fast path, portable fallback otherwise).
- Jamming shifts (sticky-bit generation): `shift32RightJamming`, `shift64RightJamming`, `shift128RightJamming`, `shift64ExtraRightJamming`, `shift128ExtraRightJamming`.
- Multiword arithmetic: `add128/192`, `sub128/192`, `mul64To128`, `mul128By64To192`, `mul128To256`.
- Approximation helpers: `estimateDiv128To64`, `estimateSqrt32`.
- Comparison helpers for 128/192-bit tuples: `eq/le/lt/ne128`, `eq/le/lt192`.

**Dependencies**
- `fpu/softfloat-types.h` for integer/boolean types alignment with softfloat code.
- `qemu/host-utils.h` for carry/borrow/mul intrinsics (`uadd64_carry`, `usub64_borrow`, `mulu64`).

**Integration role**
- Acts as the arithmetic substrate beneath format-specific float operations; heavily relied on by pack/unpack/round/normalize code paths.

**Risks**
- Sensitive to shift-count edge cases; code handles many explicitly, but callers must respect documented constraints for some helpers (`shortShift*`).
- Architecture-specific asm path may have portability/debug complexity versus C fallback.
- Approximation routines are intentionally inexact within bounded error; downstream refinement logic must be correct.

**Study notes**
- “Jamming” behavior is critical for IEEE rounding correctness; understand sticky-bit formation first.
- Multiword word-order convention (high/low tuple positions) must stay consistent across callers.

---

## `sources/virtualization-containers/qemu/include/fpu/softfloat-parts.h`

**Purpose**
- Defines canonical “decomposed float” intermediate representation (`FloatParts64/128`) and the format descriptor model (`FloatFmt`) used to implement operations generically across formats.

**Important symbols/config**
- `FloatFmtExpMaxKind`: controls interpretation of `exp == exp_max` (IEEE inf/nan vs non-IEEE variants like e4m3 behavior).
- `FloatFmt`: exponent/fraction geometry plus behavior modifiers (`has_explicit_bit`, `overflow_raises_invalid`, `round_mask`, rebias fields).
- `FloatClass`: canonical classes (`zero`, `normal`, `denormal`, `inf`, `qnan`, `snan`) plus bitmask helpers.
- Declared canonical pipelines:
  - unpack: `*_unpack_canonical`
  - round/pack: `*_round_pack_canonical`
  - NaN handling: `parts*_default_nan/pick_nan/return_nan`
  - ops: `parts*_addsub/compare/div/mul/round_to_int/round_to_fmt`

**Dependencies**
- Uses softfloat scalar types and `float_status`/`FloatRelation` types (from the broader softfloat headers).

**Integration role**
- Core abstraction boundary between raw encoding formats and shared arithmetic logic; enables reuse across IEEE, bfloat16, OCP FP8/FP4, floatx80, float128.

**Risks**
- Misconfigured `FloatFmt` parameters can silently skew normalization/rounding/classification.
- Denormal canonicalization policy means callers must not assume raw denormal preservation semantics.

**Study notes**
- Start by tracing one format end-to-end: `unpack_canonical -> parts op -> round_pack_canonical`.
- Pay attention to `exp_max_kind` and NaN policy interactions for non-IEEE microscaling formats.

---

## `sources/virtualization-containers/qemu/include/fpu/softfloat-types.h`

**Purpose**
- Foundational type and policy definition header for QEMU softfloat: numeric storage types, rounding/exception enums, NaN propagation policy enums, floatx80 behavior flags, and `float_status`.

**Important symbols/config**
- Base software float typedefs: `float16/32/64`, `floatx80`, `float128`, plus `bfloat16`, `float4_e2m1`, `float8_e4m3`, `float8_e5m2`.
- Rounding modes include IEEE and QEMU-specific modes (`float_round_to_odd`, `*_max` variants).
- Exception flags include standard IEEE plus granular invalid subcauses and denormal-use/flush tracking.
- NaN policy controls:
  - `Float2NaNPropRule`
  - `Float3NaNPropRule` with bitfield-encoded operand preference via `FIELD(...)` macros
  - `FloatInfZeroNaNRule` for FMA `0*Inf + NaN` behavior
- `FloatX80Behaviour` bitflags define target-specific validity/semantics for pseudo encodings.
- `float_status` aggregates runtime FP environment knobs and sticky flags, including default NaN pattern and rebias controls.

**Dependencies**
- `hw/core/registerfields.h` for `FIELD` macro machinery used by 3-NaN rule encoding.

**Integration role**
- Single source of truth for all target floating-point semantic configuration passed into softfloat operations.

**Risks**
- Some fields are mandatory for non-default modes (comments note assertions if unset); partial initialization of `float_status` is hazardous.
- `default_nan_pattern` must be non-zero valid pattern or default-NaN generation can assert/fail.
- Bitflag combinability (e.g., `float_infzeronan_suppress_invalid`) requires careful composition.

**Study notes**
- Treat `float_status` as per-CPU/per-context state, not a global constant.
- Map target architecture manuals directly to these enum/flag choices before validating arithmetic behavior.

---

## `sources/virtualization-containers/qemu/include/fpu/softfloat.h`

**Purpose**
- Main public API surface for QEMU softfloat: conversion, arithmetic, comparison, NaN handling, helpers, and constants across half/single/double/extended/quad/bfloat16/OCP fp formats.

**Important symbols/config**
- `FloatRelation` ordering contract (`less/equal/greater/unordered`).
- Exception helper: `float_raise`.
- Denormal input handling entry points: `float{16,32,64}/bfloat16_squash_input_denormal`.
- FMA behavior option bits (`float_muladd_negate_*`, `float_muladd_suppress_add_product_zero`).
- Massive set of typed APIs:
  - int/uint <-> float conversions (including `scalbn` variants and round-to-zero variants)
  - arithmetic ops (`add/sub/mul/div/rem/sqrt`, min/max family, compare quiet/non-quiet)
  - format cross-conversions (`float16/32/64/x80/128`, bfloat16, FP8/FP4)
- Inline classification/sign helpers per format (`is_any_nan`, `is_infinity`, `is_normal`, etc.).
- Extended helpers: floatx80 invalid-encoding checks and packing/extraction utilities.
- Includes special interfaces (e.g., S390 divide-to-integer declarations).

**Dependencies**
- `fpu/softfloat-types.h`, `fpu/softfloat-helpers.h`, `qemu/int128.h`.
- Implementation relies on lower-level arithmetic macros and specialization units elsewhere.

**Integration role**
- Canonical include for target emulation code using softfloat semantics; bridges architecture instruction emulation to portable software FP behavior.

**Risks**
- Very broad API surface increases mismatch risk (quiet vs signaling compare, rounding-mode-specific conversions, format-specific edge semantics).
- Inline helpers often intentionally do not handle NaN/denormal side effects; callers must choose semantic ops vs bitwise helpers correctly.
- floatx80 behavior is target-dependent; wrong `float_status.floatx80_behaviour` produces invalid-encoding/NaN/Inf semantic drift.

**Study notes**
- For instruction emulation auditing, verify three things first: selected API variant, `float_status` config, and whether helper used is semantic or bit-manipulation only.
- Use compare of `*_compare` vs `*_compare_quiet` and `*_to_int*` vs `*_round_to_zero` as a quick correctness checklist for exception behavior.

