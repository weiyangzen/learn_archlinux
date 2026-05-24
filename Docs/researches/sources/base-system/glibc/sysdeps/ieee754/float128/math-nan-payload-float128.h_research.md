# Research: sources/base-system/glibc/sysdeps/ieee754/float128/math-nan-payload-float128.h

Source group: `group-002735-2ee83596a8e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/Makeconfig
- **Purpose/Integration:** Enables float128-specific build paths early in glibc make processing.
- **Key config:** `float128-fcts = yes`, `float64x-alias-fcts = yes`.
- **Dependencies:** Consumed by higher-level `Makefile` logic in sysdeps/subdirs.
- **Risks/Study notes:** If included too late, symbol alias/build-selection logic can misfire; track where these vars gate file lists and alias generation.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/Makefile
- **Purpose/Integration:** Registers `_Float128` routines into `stdlib`, `wcsmbs`, and `math`; central wiring for what gets compiled.
- **Key config:** Massive per-file `CFLAGS-*.c += -fno-builtin-*f64x` list to prevent compiler builtin folding to wrong entry points; `CFLAGS-strfromf128.c += $(libio-mtsafe)` for `IO_MTSAFE_IO`.
- **Dependencies:** glibc subdir build system, libio flags, source files in this directory and `ldbl-128`.
- **Risks/Study notes:** Missing `-fno-builtin` on a file can silently bypass libc implementation; verify added math files always get matching builtin-disable flags.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/Versions
- **Purpose/Integration:** ELF symbol version map for float128 exports in `libc` and `libm`.
- **Key symbols/config:** `FLOAT128_VERSION` include contract, versioned exports like `__strtof128_internal`, `__wcstof128_internal`, finite-entry symbols in `libm`, compatibility for `__isnanf128`, private `__strtof128_nan`.
- **Dependencies:** `float128-abi.h`, linker version script machinery.
- **Risks/Study notes:** ABI breaks if symbol moves version blocks; check this file with any alias/version macro changes in implementation files.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_acosf128.c
- **Purpose/Integration:** `_Float128` acos core via long-double implementation reuse.
- **Key symbols/config:** Includes `float128_private.h`, then `../ldbl-128/e_acosl.c`.
- **Dependencies:** macro remap layer + ldbl-128 algorithm source.
- **Risks/Study notes:** Behavior tied to remap correctness in `float128_private.h`; debug in included `e_acosl.c`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_acoshf128.c
- **Purpose/Integration:** `_Float128` acosh core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_acoshl.c` under float128 remaps.
- **Dependencies:** `float128_private.h`, ldbl-128 core.
- **Risks/Study notes:** Same reuse risk pattern: alias/remap drift can cause wrong symbols/types.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_asinf128.c
- **Purpose/Integration:** `_Float128` asin core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_asinl.c`.
- **Dependencies:** `float128_private.h`.
- **Risks/Study notes:** Numerical behavior inherited from ldbl code; inspect included file for corner-case handling.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_atan2f128.c
- **Purpose/Integration:** `_Float128` atan2 core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_atan2l.c`.
- **Dependencies:** remap header + ldbl source.
- **Risks/Study notes:** Sensitive to sign/zero/NaN bit macros from `ieee754_float128.h`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_atanhf128.c
- **Purpose/Integration:** `_Float128` atanh core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_atanhl.c`.
- **Dependencies:** float128 remap layer.
- **Risks/Study notes:** Ensure builtin suppression in Makefile remains for this TU.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_coshf128.c
- **Purpose/Integration:** `_Float128` cosh core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_coshl.c`.
- **Dependencies:** `float128_private.h`, ldbl implementation.
- **Risks/Study notes:** Overflow paths depend on remapped constants/macros.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_exp10f128.c
- **Purpose/Integration:** `_Float128` exp10 core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_exp10l.c`.
- **Dependencies:** float128 remap definitions.
- **Risks/Study notes:** Versioned finite alias in `Versions` must match produced symbols.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_expf128.c
- **Purpose/Integration:** `_Float128` exp core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_expl.c`.
- **Dependencies:** `float128_private.h`.
- **Risks/Study notes:** Table symbol remaps (`__expl_table` -> `__expf128_table`) are critical.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_fmodf128.c
- **Purpose/Integration:** `_Float128` fmod core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_fmodl.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Remainder semantics rely on bit extraction macros remapped to float128.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_gammaf128_r.c
- **Purpose/Integration:** `_Float128` reentrant gamma core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_gammal_r.c`.
- **Dependencies:** gamma helper files (`gamma_productf128`, `lgamma_*`) via remaps.
- **Risks/Study notes:** Cross-file helper renames in `float128_private.h` must stay consistent.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_hypotf128.c
- **Purpose/Integration:** `_Float128` hypot core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_hypotl.c`.
- **Dependencies:** `mul_splitf128` helper override in `float128_private.h`.
- **Risks/Study notes:** Precision guarantees depend on `mul_splitf128` correctness/FMA path.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_ilogbf128.c
- **Purpose/Integration:** `_Float128` ilogb core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_ilogbl.c`.
- **Dependencies:** float128 bitfield/word extraction macros.
- **Risks/Study notes:** Endianness-sensitive fields from `ieee754_float128.h` are a key risk area.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_j0f128.c
- **Purpose/Integration:** `_Float128` Bessel J0 core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_j0l.c`.
- **Dependencies:** float128 remap + kernel trig helpers.
- **Risks/Study notes:** Keep finite entry symbols mapped/versioned.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_j1f128.c
- **Purpose/Integration:** `_Float128` Bessel J1 core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_j1l.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** Same Bessel family integration risks as `e_j0f128.c`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_jnf128.c
- **Purpose/Integration:** `_Float128` Bessel Jn core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_jnl.c`.
- **Dependencies:** float128 remaps, Bessel helpers.
- **Risks/Study notes:** Integer-order handling logic lives in included source.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_lgammaf128_r.c
- **Purpose/Integration:** `_Float128` reentrant lgamma core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_lgammal_r.c`.
- **Dependencies:** `lgamma_negf128.c`, `lgamma_productf128.c`.
- **Risks/Study notes:** Signgam handling and helper symbol renames are coupling points.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_log10f128.c
- **Purpose/Integration:** `_Float128` log10 core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_log10l.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Makefile builtin disable for log functions is important to avoid compiler substitution.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_log2f128.c
- **Purpose/Integration:** `_Float128` log2 core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_log2l.c`.
- **Dependencies:** float128-private remaps.
- **Risks/Study notes:** Check finite wrappers/versioned aliases stay aligned.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_logf128.c
- **Purpose/Integration:** `_Float128` natural log core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_logl.c`.
- **Dependencies:** same ldbl reuse path.
- **Risks/Study notes:** Domain/NaN behavior inherited; verify through ldbl source/tests.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_powf128.c
- **Purpose/Integration:** `_Float128` pow core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_powl.c`.
- **Dependencies:** remapped helpers, constants, bit macros.
- **Risks/Study notes:** Pow edge cases are numerous; wrapper correctness hinges on rename completeness.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_rem_pio2f128.c
- **Purpose/Integration:** `_Float128` argument-reduction core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_rem_pio2l.c`.
- **Dependencies:** kernel trig table renames in `float128_private.h`.
- **Risks/Study notes:** Fundamental for trig accuracy; small remap mistakes cause broad numerical regressions.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_remainderf128.c
- **Purpose/Integration:** `_Float128` IEEE remainder core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_remainderl.c`.
- **Dependencies:** float128 remap layer.
- **Risks/Study notes:** Tie behavior/sign rules originate in included source.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_scalbf128.c
- **Purpose/Integration:** Stub marker that `scalb` is not part of `_FloatN` APIs.
- **Key symbols/config:** Comment-only file.
- **Dependencies:** Build picks this to avoid generating unsupported API.
- **Risks/Study notes:** Prevents accidental export; ensure no alias map references this symbol.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/e_sinhf128.c
- **Purpose/Integration:** `_Float128` sinh core wrapper.
- **Key symbols/config:** Includes `../ldbl-128/e_sinhl.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Overflow/underflow thresholds depend on float128 constants remapped from `float.h`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/float1282mpn.c
- **Purpose/Integration:** Converts `_Float128` into GMP multiprecision representation, reused from ldbl extractor code.
- **Key symbols/config:** Includes `../ldbl-128/ldbl2mpn.c` under float128 remaps.
- **Dependencies:** `float128_private.h`, GMP headers/macros.
- **Risks/Study notes:** Binary layout assumptions must match `ieee754_float128.h`; useful counterpart to `mpn2float128.c`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/float128_private.h
- **Purpose/Integration:** Core adaptation layer that remaps long-double (`...l`) code and symbols to `_Float128` (`...f128`) equivalents.
- **Key symbols/config:** Massive macro rewrites for type shapes, constants, builtins, libm alias macros, internal/finite/public symbol names; defines `mul_splitf128` with FMA or Dekker path.
- **Dependencies:** `gmp.h`, `math_private.h`, `fenv_private.h`, `ieee754_float128.h`, `libm-alias-*`, `math-narrow.h`, `float.h`.
- **Risks/Study notes:** Highest-risk file for ODR/macro-collision and ABI drift; any typo can silently redirect wrong symbol. Study this first when debugging any float128 wrapper behavior.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/gamma_productf128.c
- **Purpose/Integration:** `_Float128` gamma product helper wrapper.
- **Key symbols/config:** Includes `../ldbl-128/gamma_productl.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Must stay consistent with `e_gammaf128_r.c` helper renames.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/ieee754_float128.h
- **Purpose/Integration:** Defines `_Float128` bit-level layout helpers/macros analogous to long-double shape utilities.
- **Key symbols/config:** `ieee854_float128_shape_type`, `union ieee854_float128`, GET/SET word macros, endian-order macros, `IEEE854_FLOAT128_BIAS`.
- **Dependencies:** `<endian.h>`, `<stdint.h>`, compiler bitfield layout assumptions.
- **Risks/Study notes:** Endianness/bitfield packing is architecture-sensitive; critical for classification, payload, and conversion correctness.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/k_cosf128.c
- **Purpose/Integration:** Kernel cosine polynomial helper wrapper for `_Float128`.
- **Key symbols/config:** Includes `../ldbl-128/k_cosl.c`.
- **Dependencies:** argument reduction helpers and remapped kernel symbols.
- **Risks/Study notes:** Kernel helpers feed top-level trig APIs; precision regressions propagate widely.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/k_sincosf128.c
- **Purpose/Integration:** Combined kernel sin/cos helper wrapper.
- **Key symbols/config:** Includes `../ldbl-128/k_sincosl.c`.
- **Dependencies:** remap layer and kernel tables.
- **Risks/Study notes:** Ensure table symbol renames match declarations in other TUs.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/k_sinf128.c
- **Purpose/Integration:** Kernel sine helper wrapper.
- **Key symbols/config:** Includes `../ldbl-128/k_sinl.c`.
- **Dependencies:** float128 remap.
- **Risks/Study notes:** Sensitive to `e_rem_pio2f128` linkage.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/k_tanf128.c
- **Purpose/Integration:** Kernel tangent helper wrapper.
- **Key symbols/config:** Includes `../ldbl-128/k_tanl.c`.
- **Dependencies:** kernel remap chain.
- **Risks/Study notes:** Tangent discontinuity handling inherited from included source.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/lgamma_negf128.c
- **Purpose/Integration:** Negative-argument lgamma helper wrapper.
- **Key symbols/config:** Includes `../ldbl-128/lgamma_negl.c`.
- **Dependencies:** remapped gamma infrastructure.
- **Risks/Study notes:** Pole handling/sign logic depends on exact helper cooperation.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/lgamma_productf128.c
- **Purpose/Integration:** lgamma product helper wrapper.
- **Key symbols/config:** Includes `../ldbl-128/lgamma_productl.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** Numerical stability behavior inherited entirely from ldbl source.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/math-nan-payload-float128.h
- **Purpose/Integration:** Provides macro to set NaN payload bits on `_Float128`.
- **Key symbols/config:** `SET_NAN_PAYLOAD(flt, mant)` writes `mantissa2/3` and guards against all-zero payload.
- **Dependencies:** `ieee754_float128.h` union/bitfields.
- **Risks/Study notes:** Payload width truncation and endianness assumptions are critical; verify against IEEE-754 payload conventions.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/mpn2float128.c
- **Purpose/Integration:** Builds `_Float128` from multiprecision limbs for string-to-float conversion backend.
- **Key symbols/config:** `__mpn_construct_float128`, limb-size branches for 32/64-bit GMP limbs, exponent bias add.
- **Dependencies:** GMP internals (`gmp-impl.h`), `ieee754_float128.h`, `FLT128_MANT_DIG`.
- **Risks/Study notes:** Limb ordering/bit masking bugs would corrupt parsed values; paired with `strtof128_l.c` via `MPN2FLOAT`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_asinhf128.c
- **Purpose/Integration:** `_Float128` asinh wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_asinhl.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Behavior inherited from ldbl function body.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_atanf128.c
- **Purpose/Integration:** `_Float128` atan wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_atanl.c`.
- **Dependencies:** float128 remaps.
- **Risks/Study notes:** Watch Makefile builtin disable for atan path.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_cbrtf128.c
- **Purpose/Integration:** `_Float128` cbrt wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_cbrtl.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** Cube-root rounding characteristics inherited.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_ceilf128.c
- **Purpose/Integration:** `_Float128` ceil wrapper.
- **Key symbols/config:** `#define NO_MATH_REDIRECT` before inclusion of `s_ceill.c`.
- **Dependencies:** float128 remaps + redirect control macros.
- **Risks/Study notes:** Redirect toggles avoid recursive macro redirection; fragile if include order changes.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_compat_fromfpf128.c
- **Purpose/Integration:** Compatibility implementation for legacy `fromfp` conversion API on float128.
- **Key symbols/config:** `UNSIGNED=0`, `INEXACT=0`, `FUNC __compat_fromfpf128`; compat alias machinery for `GLIBC_2_25..GLIBC_2_43`.
- **Dependencies:** `s_compat_fromfpl_main.c`, SHLIB compatibility macros, libm alias macros.
- **Risks/Study notes:** Complex macro aliasing with `__COUNTER__` can be brittle; ABI/version correctness is the main risk.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_compat_fromfpxf128.c
- **Purpose/Integration:** Compatibility `fromfpx` (inexact-reporting variant) for float128.
- **Key symbols/config:** `UNSIGNED=0`, `INEXACT=1`, compat symbol block like above.
- **Dependencies:** same compat main template and SHLIB macros.
- **Risks/Study notes:** Ensure inexact semantics match legacy ABI expectations.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_compat_ufromfpf128.c
- **Purpose/Integration:** Compatibility unsigned `ufromfp` conversion.
- **Key symbols/config:** `UNSIGNED=1`, `INEXACT=0`, compat alias block.
- **Dependencies:** same template path.
- **Risks/Study notes:** Unsigned overflow edge behavior/versioned aliases are sensitive.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_compat_ufromfpxf128.c
- **Purpose/Integration:** Compatibility unsigned inexact conversion (`ufromfpx`).
- **Key symbols/config:** `UNSIGNED=1`, `INEXACT=1`.
- **Dependencies:** compat template + SHLIB compat infrastructure.
- **Risks/Study notes:** Highest combinatorial edge-case surface among compat conversions.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_copysignf128.c
- **Purpose/Integration:** `_Float128` copysign wrapper.
- **Key symbols/config:** `NO_MATH_REDIRECT` and include of `s_copysignl.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** Sign-bit handling depends on bit macros and builtin remaps.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_cosf128.c
- **Purpose/Integration:** `_Float128` cos wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_cosl.c`.
- **Dependencies:** kernel trig helpers and remaps.
- **Risks/Study notes:** Accuracy depends on reduced argument path consistency.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_erfcf128.c
- **Purpose/Integration:** Explicitly marks erfc implementation as not required here.
- **Key symbols/config:** Comment-only stub.
- **Dependencies:** Build selection logic avoids generating unsupported/duplicate TU.
- **Risks/Study notes:** Verify no unresolved symbol expectations for `erfcf128` from version map.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_erff128.c
- **Purpose/Integration:** `_Float128` erf wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_erfl.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** `s_erfcf128.c` stub implies split coverage choices; track where erfc comes from.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_expm1f128.c
- **Purpose/Integration:** `_Float128` expm1 wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_expm1l.c`.
- **Dependencies:** remap constants/functions.
- **Risks/Study notes:** Catastrophic cancellation cases handled in included code.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f32addf128.c
- **Purpose/Integration:** Implements float32 + float128 mixed-precision add symbol via ldbl template.
- **Key symbols/config:** Temporarily hides `f32addf64x/f32addf128` names to avoid collisions, then includes `s_faddl.c`.
- **Dependencies:** `float128_private.h`, ldbl mixed-op template.
- **Risks/Study notes:** Preprocessor name-hiding is easy to break when refactoring symbol names.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f32divf128.c
- **Purpose/Integration:** Mixed-precision float32/float128 divide.
- **Key symbols/config:** Hide/unhide `f32div*` symbols around `s_fdivl.c`.
- **Dependencies:** remap header + ldbl template.
- **Risks/Study notes:** Symbol collision avoidance pattern must remain symmetric.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f32fmaf128.c
- **Purpose/Integration:** Mixed-precision float32/float128 FMA.
- **Key symbols/config:** Hide/unhide `f32fmaf*`, include `s_ffmal.c`.
- **Dependencies:** remap layer and FMA template.
- **Risks/Study notes:** FMA fallback vs builtin behavior inherited from template/remaps.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f32mulf128.c
- **Purpose/Integration:** Mixed-precision multiply.
- **Key symbols/config:** Hide/unhide `f32mulf*`, include `s_fmull.c`.
- **Dependencies:** float128 remap header.
- **Risks/Study notes:** Name-hiding correctness required for clean link namespace.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f32sqrtf128.c
- **Purpose/Integration:** Mixed-precision sqrt path.
- **Key symbols/config:** Hide/unhide `f32sqrt*`, include `s_fsqrtl.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** Watch for accidental builtin substitution without Makefile flags.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f32subf128.c
- **Purpose/Integration:** Mixed-precision subtraction.
- **Key symbols/config:** Hide/unhide `f32sub*`, include `s_fsubl.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Same collision and aliasing risks as other mixed-op wrappers.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64addf128.c
- **Purpose/Integration:** float64/float128 add implementation wrapper.
- **Key symbols/config:** Hides `f32xadd*` and `f64add*`, includes `s_daddl.c`.
- **Dependencies:** remap layer and ldbl dual-precision template.
- **Risks/Study notes:** Multiple hidden symbols increase macro fragility; verify both API families resolve.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64divf128.c
- **Purpose/Integration:** float64/float128 divide wrapper.
- **Key symbols/config:** Hides `f32xdiv*` and `f64div*`, includes `s_ddivl.c`.
- **Dependencies:** same template path.
- **Risks/Study notes:** Same as above; collision or mis-undef can silently redirect wrong symbol.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64fmaf128.c
- **Purpose/Integration:** float64/float128 FMA wrapper.
- **Key symbols/config:** Hides `f32xfmaf*` and `f64fmaf*`, includes `s_dfmal.c`.
- **Dependencies:** remap + FMA template.
- **Risks/Study notes:** Pay attention to ABI of both `f32x` and `f64` names.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64mulf128.c
- **Purpose/Integration:** float64/float128 multiply wrapper.
- **Key symbols/config:** Hides `f32xmulf*` and `f64mulf*`, includes `s_dmull.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Mixed-precision rounding behavior comes from included template.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64sqrtf128.c
- **Purpose/Integration:** float64/float128 sqrt wrapper.
- **Key symbols/config:** Hides `f32xsqrt*` and `f64sqrt*`, includes `s_dsqrtl.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** Ensure no duplicate definitions with direct `f64x` variants.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64subf128.c
- **Purpose/Integration:** float64/float128 subtraction wrapper.
- **Key symbols/config:** Hides `f32xsub*` and `f64sub*`, includes `s_dsubl.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Same macro collision risks as sibling files.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64xaddf128.c
- **Purpose/Integration:** Direct include of dedicated `f64x` mixed-add implementation.
- **Key symbols/config:** Includes `../ldbl-128/s_f64xaddf128.c`.
- **Dependencies:** float128 remaps + ldbl dedicated source.
- **Risks/Study notes:** Unlike hide/undef wrappers, this relies on upstream source already naming correctly.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64xdivf128.c
- **Purpose/Integration:** Direct `f64x` divide implementation reuse.
- **Key symbols/config:** Includes `../ldbl-128/s_f64xdivf128.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Keep consistency between this direct path and `s_f64divf128.c` semantics.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64xfmaf128.c
- **Purpose/Integration:** Direct `f64x` FMA implementation reuse.
- **Key symbols/config:** Includes `../ldbl-128/s_f64xfmaf128.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** Potential duplication/conflict with other mixed-FMA wrappers if naming drifts.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64xmulf128.c
- **Purpose/Integration:** Direct `f64x` multiply implementation reuse.
- **Key symbols/config:** Includes `../ldbl-128/s_f64xmulf128.c`.
- **Dependencies:** float128 remap macros.
- **Risks/Study notes:** Validate exported alias set for both `f64x` and `f128` symbols.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64xsqrtf128.c
- **Purpose/Integration:** Direct `f64x` sqrt implementation reuse.
- **Key symbols/config:** Includes `../ldbl-128/s_f64xsqrtf128.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Rounding mode interactions are inherited; check with fenv remaps.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_f64xsubf128.c
- **Purpose/Integration:** Direct `f64x` subtract implementation reuse.
- **Key symbols/config:** Includes `../ldbl-128/s_f64xsubf128.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** Same consistency risk with other mixed-sub wrappers.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_fabsf128.c
- **Purpose/Integration:** `_Float128` fabs wrapper with custom alias behavior for inline/non-inline builds.
- **Key symbols/config:** Overrides `libm_alias_float128_r` under certain optimization conditions; includes `s_fabsl.c`; `libm_hidden_def (fabsf128)` when not extern inline.
- **Dependencies:** alias macro framework, ldbl source.
- **Risks/Study notes:** Subtle visibility/alias differences by compile mode; regression risk in shared/static symbol exposure.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_finitef128.c
- **Purpose/Integration:** `_Float128` finite check wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_finitel.c`.
- **Dependencies:** remapped classification symbols.
- **Risks/Study notes:** Interacts with compat aliasing in `s_isnanf128.c` and `Versions`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_floorf128.c
- **Purpose/Integration:** `_Float128` floor wrapper.
- **Key symbols/config:** `NO_MATH_REDIRECT`; includes `s_floorl.c`.
- **Dependencies:** remap + redirect controls.
- **Risks/Study notes:** Same redirect-order sensitivity as ceil/rint/round/trunc wrappers.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_fmaf128.c
- **Purpose/Integration:** `_Float128` fma wrapper.
- **Key symbols/config:** `NO_MATH_REDIRECT`; temporarily hides `f64xfmaf128`; includes `s_fmal.c`.
- **Dependencies:** remap layer and fma template.
- **Risks/Study notes:** Name hiding avoids internal call ambiguity; fragile if symbol names change.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_fpclassifyf128.c
- **Purpose/Integration:** `_Float128` classification wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_fpclassifyl.c`.
- **Dependencies:** `ieee754_float128.h` unions via remap.
- **Risks/Study notes:** Classification correctness depends on exact exponent/mantissa field definitions.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_frexpf128.c
- **Purpose/Integration:** `_Float128` frexp wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_frexpl.c`.
- **Dependencies:** bit extraction and exponent bias macros.
- **Risks/Study notes:** Off-by-one exponent bugs usually trace to bitfield macros.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_fromfpf128.c
- **Purpose/Integration:** Primary signed `fromfp` conversion API for float128 (new symbol versions).
- **Key symbols/config:** `UNSIGNED=0`, `INEXACT=0`, `FUNC __fromfpf128`; shared build adds `versioned_symbol(..., GLIBC_2_43)` aliases.
- **Dependencies:** `s_fromfpl_main.c`, libm alias machinery.
- **Risks/Study notes:** Versioning and alias generation logic differs from compat variants; verify coexistence with `s_compat_*`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_fromfpxf128.c
- **Purpose/Integration:** Primary signed inexact `fromfpx` conversion API.
- **Key symbols/config:** `UNSIGNED=0`, `INEXACT=1`, GLIBC_2_43 versioned aliases.
- **Dependencies:** same conversion template and symbol machinery.
- **Risks/Study notes:** Inexact semantics/version tag must stay in sync with ABI docs.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_getpayloadf128.c
- **Purpose/Integration:** Retrieves NaN payload for `_Float128`.
- **Key symbols/config:** Includes `../ldbl-128/s_getpayloadl.c`.
- **Dependencies:** payload bitfield definitions in `ieee754_float128.h`.
- **Risks/Study notes:** Payload format compatibility across architectures is a key validation point.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_isinff128.c
- **Purpose/Integration:** `_Float128` infinity test wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_isinfl.c`.
- **Dependencies:** remapped classification internals.
- **Risks/Study notes:** Public macro-level aliasing marks some names as do-not-use in remap header; ABI intent matters.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_isnanf128.c
- **Purpose/Integration:** `_Float128` isnan implementation with special libm/libc split and symbol-version handling.
- **Key symbols/config:** Temporarily overrides alias/visibility macros when not building in libm; emits `__isnanf128_impl`; versioned to `GLIBC_2_34`; compat symbol back to `FLOAT128_VERSION_M`.
- **Dependencies:** `shlib-compat.h`, `float128-abi.h`, ldbl `s_isnanl.c`.
- **Risks/Study notes:** High ABI complexity; this file is a primary reference for float128 symbol migration patterns.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_issignalingf128.c
- **Purpose/Integration:** `_Float128` signaling-NaN test wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_issignalingl.c`.
- **Dependencies:** float128 NaN bitfield definitions.
- **Risks/Study notes:** Quiet/signaling-bit interpretation must match `ieee754_float128.h` union layout.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_llrintf128.c
- **Purpose/Integration:** `_Float128` to `long long` rounding wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_llrintl.c`.
- **Dependencies:** fenv rounding/overflow fix macros remapped in private header.
- **Risks/Study notes:** Integer overflow fixup macros are critical for standards compliance.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_llroundf128.c
- **Purpose/Integration:** `_Float128` llround wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_llroundl.c`.
- **Dependencies:** same overflow/round-mode infrastructure.
- **Risks/Study notes:** Edge behavior differs from lrint-family; confirm tests cover ties/overflow.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_log1pf128.c
- **Purpose/Integration:** `_Float128` log1p wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_log1pl.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** Makefile disables both `log1pf64x` and `logp1f64x` builtins for this TU.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_logbf128.c
- **Purpose/Integration:** `_Float128` logb wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_logbl.c`.
- **Dependencies:** classification/exponent helpers.
- **Risks/Study notes:** Builtin substitution suppression in Makefile is required.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_lrintf128.c
- **Purpose/Integration:** `_Float128` lrint wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_lrintl.c`.
- **Dependencies:** fenv remaps.
- **Risks/Study notes:** Rounding-mode dependence should be verified across architectures.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_lroundf128.c
- **Purpose/Integration:** `_Float128` lround wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_lroundl.c`.
- **Dependencies:** remapped constants and overflow fixes.
- **Risks/Study notes:** Distinct exception behavior from lrint; check conversion templates.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_modff128.c
- **Purpose/Integration:** `_Float128` modf wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_modfl.c`.
- **Dependencies:** bit-level split logic via remaps.
- **Risks/Study notes:** Fraction/integer split correctness hinges on bitfield macros.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_nearbyintf128.c
- **Purpose/Integration:** `_Float128` nearbyint wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_nearbyintl.c`.
- **Dependencies:** builtin remaps and fenv helpers.
- **Risks/Study notes:** Nearbyint no-inexact behavior should be validated with fenv tests.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_nextafterf128.c
- **Purpose/Integration:** `_Float128` nextafter wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_nextafterl.c`.
- **Dependencies:** bit increment/decrement helpers from union layout.
- **Risks/Study notes:** Subnormal transitions and signed zero are sensitive areas.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_nexttowardf128.c
- **Purpose/Integration:** Stub noting `nexttoward` is not a `_FloatN` API here.
- **Key symbols/config:** Comment-only.
- **Dependencies:** Paired with remap header `__nexttowardl` do-not-use mapping.
- **Risks/Study notes:** Guards against exporting unsupported interface accidentally.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_nextupf128.c
- **Purpose/Integration:** `_Float128` nextup wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_nextupl.c`.
- **Dependencies:** bitfield helpers.
- **Risks/Study notes:** Makefile disables builtin `nextupf64x` to force libc path.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_remquof128.c
- **Purpose/Integration:** `_Float128` remquo wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_remquol.c`.
- **Dependencies:** remainder + quotient-bit extraction logic in template.
- **Risks/Study notes:** Quotient low-bit semantics are easy to regress.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_rintf128.c
- **Purpose/Integration:** `_Float128` rint wrapper.
- **Key symbols/config:** `NO_MATH_REDIRECT`; includes `s_rintl.c`.
- **Dependencies:** remap + fenv support.
- **Risks/Study notes:** Exception behavior relies on fenv mapping correctness.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_roundevenf128.c
- **Purpose/Integration:** `_Float128` round-to-even wrapper.
- **Key symbols/config:** `NO_MATH_REDIRECT`; includes `s_roundevenl.c`.
- **Dependencies:** builtin/redirect remaps.
- **Risks/Study notes:** Tie-breaking semantics need explicit regression coverage.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_roundf128.c
- **Purpose/Integration:** `_Float128` round wrapper.
- **Key symbols/config:** `NO_MATH_REDIRECT`; includes `s_roundl.c`.
- **Dependencies:** remap header.
- **Risks/Study notes:** Distinguish from roundeven in tests and alias exports.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_scalblnf128.c
- **Purpose/Integration:** `_Float128` scalbln wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_scalblnl.c`.
- **Dependencies:** exponent-scaling template.
- **Risks/Study notes:** Overflow/underflow boundaries depend on remapped float constants.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_scalbnf128.c
- **Purpose/Integration:** `_Float128` scalbn wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_scalbnl.c`.
- **Dependencies:** same scaling machinery.
- **Risks/Study notes:** Ensure unsupported `scalb` stubs remain separate from supported `scalbn`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_setpayloadf128.c
- **Purpose/Integration:** Implements `setpayload` for `_Float128`.
- **Key symbols/config:** `SIG 0`, `FUNC __setpayloadf128`; includes shared `s_setpayloadl_main.c`; aliases with `libm_alias_float128`.
- **Dependencies:** NaN payload helper macros/bitfields.
- **Risks/Study notes:** Payload validity checks must match `math-nan-payload-float128.h`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_setpayloadsigf128.c
- **Purpose/Integration:** Implements signaling payload setter for `_Float128`.
- **Key symbols/config:** `SIG 1`, `FUNC __setpayloadsigf128`; same template and aliasing.
- **Dependencies:** same as above.
- **Risks/Study notes:** Signaling-vs-quiet NaN bit handling is primary risk.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_signbitf128.c
- **Purpose/Integration:** `_Float128` signbit wrapper with explicit purpose comment.
- **Key symbols/config:** Includes `../ldbl-128/s_signbitl.c`.
- **Dependencies:** bitfield definitions in `ieee754_float128.h`.
- **Risks/Study notes:** Simple but foundational; sign handling errors affect many APIs.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_significandf128.c
- **Purpose/Integration:** Stub: `significand` not defined for `_FloatN` types.
- **Key symbols/config:** Comment-only.
- **Dependencies:** API surface curation.
- **Risks/Study notes:** Prevent accidental legacy symbol bleed-through.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_sincosf128.c
- **Purpose/Integration:** `_Float128` sincos wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_sincosl.c`.
- **Dependencies:** argument reduction and kernel helpers.
- **Risks/Study notes:** Joint computation consistency with separate sin/cos APIs.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_sinf128.c
- **Purpose/Integration:** `_Float128` sin wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_sinl.c`.
- **Dependencies:** remap layer.
- **Risks/Study notes:** Accuracy linked to `e_rem_pio2f128` and kernel trig wrappers.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_tanf128.c
- **Purpose/Integration:** `_Float128` tan wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_tanl.c`.
- **Dependencies:** kernel tan and reduction helpers.
- **Risks/Study notes:** Domain discontinuity handling inherited from ldbl core.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_tanhf128.c
- **Purpose/Integration:** `_Float128` tanh wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_tanhl.c`.
- **Dependencies:** remap constants and exp helpers.
- **Risks/Study notes:** Saturation behavior at large magnitudes should be checked.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_totalorderf128.c
- **Purpose/Integration:** `_Float128` totalOrder predicate wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_totalorderl.c`.
- **Dependencies:** precise NaN/sign ordering bit logic.
- **Risks/Study notes:** IEEE totalOrder correctness is subtle; verify with NaN payload cases.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_totalordermagf128.c
- **Purpose/Integration:** `_Float128` totalOrderMag wrapper.
- **Key symbols/config:** Includes `../ldbl-128/s_totalordermagl.c`.
- **Dependencies:** same bit-ordering infrastructure.
- **Risks/Study notes:** Magnitude ordering with signed zeros/NaNs is easy to get wrong.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_truncf128.c
- **Purpose/Integration:** `_Float128` trunc wrapper.
- **Key symbols/config:** `NO_MATH_REDIRECT`; includes `s_truncl.c`.
- **Dependencies:** builtin remaps and constants.
- **Risks/Study notes:** Keep `USE_TRUNCF128_BUILTIN` mapping in sync with compiler support.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_ufromfpf128.c
- **Purpose/Integration:** Primary unsigned `ufromfp` conversion API.
- **Key symbols/config:** `UNSIGNED=1`, `INEXACT=0`, GLIBC_2_43 versioned aliases under `SHARED`.
- **Dependencies:** `s_fromfpl_main.c`, libm alias/version macros.
- **Risks/Study notes:** Unsigned overflow handling and alias versioning are key ABI points.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/s_ufromfpxf128.c
- **Purpose/Integration:** Primary unsigned inexact `ufromfpx` conversion API.
- **Key symbols/config:** `UNSIGNED=1`, `INEXACT=1`, shared versioned-symbol block.
- **Dependencies:** same conversion template infrastructure.
- **Risks/Study notes:** Coordinate behavior with compat counterparts for backward ABI continuity.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/strfromf128.c
- **Purpose/Integration:** Defines `strfromf128` using generic skeleton formatter.
- **Key symbols/config:** `FLOAT _Float128`, `STRFROM strfromf128`; optional hide/weak-alias to `strfromf64x` when float64x is distinct.
- **Dependencies:** `stdlib/strfrom-skeleton.c`, `float128_private.h`, `bits/floatn.h`.
- **Risks/Study notes:** Alias policy depends on platform float64x model; formatting core is shared skeleton.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/strtof128.c
- **Purpose/Integration:** `strtof128`/`wcstof128` front wrapper selecting generic `strtod.c` template for `_Float128`.
- **Key symbols/config:** `FLOAT`, `FLT`, `STRTOF`, `STRTOF_L`; optional alias to `strtof64x`/`wcstof64x`.
- **Dependencies:** `stdlib/strtod.c`, `float128_private.h`, `bits/floatn.h`.
- **Risks/Study notes:** Narrow/wide build toggled by `USE_WIDE_CHAR`; aliasing must match ABI on each target.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/strtof128_l.c
- **Purpose/Integration:** Locale-aware parser core wiring for `_Float128`.
- **Key symbols/config:** Declares internal `____strtof128_l_internal`; defines `MPN2FLOAT __mpn_construct_float128`, `FLOAT_HUGE_VAL __builtin_huge_valf128()`, `STRTOF_NAN`.
- **Dependencies:** `stdlib/strtod_l.c`, `mpn2float128.c`, NaN parser helpers, locale types.
- **Risks/Study notes:** Central parse path for both narrow and wide APIs; conversion correctness ties directly to `mpn2float128`.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/strtof128_nan.c
- **Purpose/Integration:** Narrow-string NaN payload parser for `_Float128`.
- **Key symbols/config:** `STRTOD_NAN __strtof128_nan`; uses `strtod_nan_main.c` with float128 type macros.
- **Dependencies:** `strtod_nan_narrow.h`, `math-type-macros-float128.h`.
- **Risks/Study notes:** Payload parsing must align with `SET_NAN_PAYLOAD` behavior.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/t_sincosf128.c
- **Purpose/Integration:** Internal test/helper-style sincos table or support wrapper (mirrors ldbl source).
- **Key symbols/config:** Includes `../ldbl-128/t_sincosl.c`.
- **Dependencies:** float128 remap layer.
- **Risks/Study notes:** Not a public API file; still affects trig internals if linked into libm objects.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/w_scalbf128.c
- **Purpose/Integration:** Stub marker: `scalb` wrapper not defined for `_FloatN`.
- **Key symbols/config:** Comment-only.
- **Dependencies:** API-surface control.
- **Risks/Study notes:** Keep in sync with other `*_scalb*` stubs (`e_scalbf128.c`).

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/wcstof128.c
- **Purpose/Integration:** Wide-char `wcstof128` wrapper built by reusing `strtof128.c` with `USE_WIDE_CHAR=1`.
- **Key symbols/config:** Defines `USE_WIDE_CHAR`, includes `bits/floatn.h`, then `strtof128.c`.
- **Dependencies:** shared parser wrapper and locale parsing internals.
- **Risks/Study notes:** Include-based reuse can hide compilation-order issues; verify both narrow/wide symbol aliases.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/wcstof128_l.c
- **Purpose/Integration:** Wide-char locale-aware parser wrapper.
- **Key symbols/config:** `USE_WIDE_CHAR=1`, includes `strtof128_l.c`.
- **Dependencies:** same as locale narrow parser + wide path.
- **Risks/Study notes:** Error handling and locale decimal separator behavior inherited from shared template.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/wcstof128_nan.c
- **Purpose/Integration:** Wide-string NaN payload parser for `_Float128`.
- **Key symbols/config:** `STRTOD_NAN __wcstof128_nan`; includes `strtod_nan_main.c` with wide helper header.
- **Dependencies:** `stdlib/strtod_nan_wide.h`, float128 math type macros.
- **Risks/Study notes:** Must stay behaviorally aligned with narrow NaN parser.

## FILE: sources/base-system/glibc/sysdeps/ieee754/float128/x2y2m1f128.c
- **Purpose/Integration:** `_Float128` helper for stable evaluation of `x^2 + y^2 - 1`.
- **Key symbols/config:** Includes `../ldbl-128/x2y2m1l.c`.
- **Dependencies:** remap header and likely `mul_splitf128` precision helper.
- **Risks/Study notes:** Used in numerically sensitive paths; small precision changes can impact ulp bounds in trig/hypot-related code.

