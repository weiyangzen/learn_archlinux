# Research: sources/virtualization-containers/qemu/fpu/softfloat-parts-addsub.c.inc

Source group: `group-036191-d9a3a6c24ac2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/fpu/meson.build`
- Purpose: Build wiring for QEMU FPU implementation.
- Important symbols/configuration: `common_ss.add(when: 'CONFIG_TCG', if_true: files('softfloat.c'))`.
- Dependencies: Meson `common_ss` object set and `CONFIG_TCG` build option.
- Integration role: Includes `softfloat.c` only for TCG builds, tying software FP emulation to translated execution paths.
- Risks: If non-TCG code starts depending on softfloat symbols, this conditional inclusion can cause link/build gaps.
- Study notes: This line is the compile-time on/off switch for the entire software floating-point stack in this directory.

### `sources/virtualization-containers/qemu/fpu/softfloat-parts-addsub.c.inc`
- Purpose: Shared template logic for normalized add/sub on decomposed float parts.
- Important symbols/configuration: `partsN(add_normal)`, `partsN(sub_normal)`, `fracN(shrjam)`, `fracN(add/sub/neg/normalize)`, `DECOMPOSED_IMPLICIT_BIT`, macro parameter `N`.
- Dependencies: Requires macro-generated type/function families (`FloatPartsN`, `fracN(...)`) and class/sign/exp fields.
- Integration role: Included multiple times from `softfloat.c` for different widths; provides the hot-path arithmetic core used by `partsN(addsub)`.
- Risks: Sign flip + borrow handling in subtraction is subtle; zero-result sign is intentionally deferred to caller logic.
- Study notes: Key pattern is exponent alignment with sticky-right-shift (`shrjam`), arithmetic, then normalization and exponent fixup.

### `sources/virtualization-containers/qemu/fpu/softfloat-parts.c.inc`
- Purpose: Main width-generic arithmetic and conversion kernel over canonicalized `FloatPartsN`.
- Important symbols/configuration: NaN handling (`partsN(return_nan/pick_nan/pick_nan_muladd)`), canonicalization (`partsN(canonicalize)`), rounding/packing (`partsN(uncanon[_normal])`), ops (`addsub/mul/muladd/div/modrem/sqrt/minmax/compare/scalbn`), int conversion helpers, format controls via `FloatFmt` and `float_status`.
- Dependencies: Heavy use of `float_status` policy fields (rounding mode, FTZ, tininess, NaN propagation rules, x87 behavior), `float_flag_*`, class masks, and low-level `fracN` primitives supplied by `softfloat.c`.
- Integration role: Included by `softfloat.c` to instantiate concrete implementations (64/128-bit parts; wider intermediates). Most exported FP APIs route through these routines.
- Risks: Very high semantic complexity around NaN propagation, underflow/overflow/tininess timing, pseudo-denormal behavior, FP8 e4m3 special overflow, and fused-muladd invalid cases (`0*inf + NaN` policy variants).
- Study notes: Follow lifecycle as `unpack -> canonicalize -> op in parts -> uncanon(round/flags) -> pack`; most corner-case behavior is centralized here.

### `sources/virtualization-containers/qemu/fpu/softfloat-specialize.c.inc`
- Purpose: Target-policy specialization for NaN signaling/quiet behavior and default NaN/Inf encodings.
- Important symbols/configuration: `no_signaling_nans()`, `snan_bit_is_one()`, `parts_is_snan_frac()`, `parts64/128_default_nan()`, `parts*_silence_nan()`, format-specific `*_is_quiet_nan` / `*_is_signaling_nan`, `floatx80_default_nan/inf`.
- Dependencies: `float_status` fields (`no_signaling_nans`, `snan_bit_is_one`, `default_nan_pattern`, `floatx80_behaviour`) and bit helpers (`extract64`, `deposit64`).
- Integration role: Included in `softfloat.c`; consumed by canonicalization and NaN propagation paths across all arithmetic.
- Risks: Wrong status policy bits can globally alter NaN class decisions; assertions encode architecture assumptions (for example floatx80 + `snan_bit_is_one` combinations).
- Study notes: NaN MSB conventions differ by format; floatx80 is special because of explicit integer bit shifting NaN-signaling bit position.

### `sources/virtualization-containers/qemu/fpu/softfloat.c`
- Purpose: Central QEMU software FP engine plus optional host-FPU “hardfloat” fast paths.
- Important symbols/configuration: hardfloat gating (`QEMU_HARDFLOAT_*`, `QEMU_HARDFLOAT_USE_ISINF`, `QEMU_NO_HARDFLOAT`, `can_use_fpu()`), format descriptors (`FloatFmt` tables for float4/8/16/bfloat16/32/64/128/x80), template instantiation macros (`N/W`, `partsN`, `fracN`), exported API surface for arithmetic/comparison/conversion.
- Dependencies: `qemu/osdep.h`, `qemu/bitops.h`, `fpu/softfloat.h`, `fpu/softfloat-parts.h`, `softfloat-macros.h`, and included `.inc` specialization/kernel files.
- Integration role: Runtime implementation behind QEMU FP ops; converts raw formats to canonical parts, executes policy-aware math, rounds/packs back, and raises guest-visible exception flags.
- Risks: Host-FPU fast path must match guest semantics; fallback boundaries are critical (NaNs/denormals/underflow regions/FMA edge cases). Constructor self-test (`softfloat_init`) mitigates known broken-host-FMA cases via `force_soft_fma`.
- Study notes: For understanding behavior, trace one operation family end-to-end (for example `float32_add`): fast-path eligibility -> soft fallback -> parts op -> status flag effects -> round/pack.

