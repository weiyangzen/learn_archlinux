# Research: sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/spl_custom_float.c

Source group: `group-020765-fee3b6e5a614`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/dc_spl_types.h`
- **Purpose:** Central SPL type contract for AMD scaler programming: input descriptors (`spl_in`), scratch (`spl_scratch`), and register-ready output (`dscl_prog_data` / `spl_out`).
- **Important symbols/config:** Geometry structs (`spl_rect`, `spl_size`), scaling structs (`spl_ratios`, `spl_inits`, `spl_taps`), format/color enums, sharpness/EASF/iSharp fields, and hardware-facing enums (`scl_mode`, `lb_memory_config`).
- **Build-time switches:** `CONFIG_DRM_AMD_DC_DCN6_0` or `!TRIM_SPL_VPE` gates extra pixel formats, UPSP enums, and UPSP register fields in `dscl_prog_data`.
- **Dependencies:** Uses `spl_fixed31_32` math types, `bool`/integer types from `spl_os_types.h`, and debug macros indirectly.
- **Integration role:** Defines the data boundary between policy/translation logic and low-level register programming for DSCL/MPC/UPSP/iSharp/EASF.
- **Risks:** Very large monolithic struct (`dscl_prog_data`) is error-prone for initialization/version drift; several TODO markers indicate unresolved behavior sources (film grain, transfer-function details, iSharp NL flag).
- **Study notes:** Track how `basic_in/basic_out` map into `spl_scaler_data` then into `dscl_prog_data`; compile-time feature gating materially changes ABI surface.

### `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/spl_custom_float.c`
- **Purpose:** Converts `spl_fixed31_32` values into packed custom-float bitfields.
- **Important symbols/config:** `spl_build_custom_float()` normalizes magnitude into exponent/mantissa; `spl_setup_custom_float()` packs fields according to `spl_custom_float_format`; public API is `spl_convert_to_custom_float_format`.
- **Dependencies:** Heavy use of fixed-point helpers (`spl_fixpt_*`) and debug trap macro `SPL_BREAK_TO_DEBUGGER()`.
- **Integration role:** Bridge from SPL fixed-point math to hardware register encodings that require non-IEEE float-like layouts.
- **Risks:** No NaN/Inf/subnormal model; function always returns `true`; negative values with `format->sign == false` silently lose sign; range verification currently “debug-break + clamp” style.
- **Study notes:** Naming uses `exponenta` consistently (typo but API-stable); check mantissa/exponent mask sizing assumptions before reusing for new formats.

### `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/spl_custom_float.h`
- **Purpose:** Declares custom-float format/value structs and conversion API.
- **Important symbols/config:** `spl_custom_float_format { mantissa_bits, exponenta_bits, sign }`, `spl_custom_float_value`, and `spl_convert_to_custom_float_format`.
- **Dependencies:** Requires SPL fixed-point type (`spl_fixpt31_32.h`) and base types (`spl_os_types.h`).
- **Integration role:** Small interface layer consumed by scaler code that needs bit-precise float packing.
- **Risks:** API surface does not expose error classes, only boolean success.
- **Study notes:** Keep header/c implementation field names aligned (`exponenta_*`) to avoid accidental ABI/API break.

### `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/spl_debug.h`
- **Purpose:** Platform/build-mode abstraction for assertions and debugger breaks.
- **Important symbols/config:** `SPL_ASSERT`, `SPL_ASSERT_CRITICAL`, `SPL_BREAK_TO_DEBUGGER`, plus optional DAL logging macros in `DBG` non-Linux builds.
- **Build-time switches:** Major branches on `LINUX_DM`, `CONFIG_HAVE_KGDB`/`CONFIG_KGDB`, `CONFIG_DEBUG_KERNEL_DC`, and `DBG`.
- **Dependencies:** Linux branch expects kernel macros/functions (`WARN_ON`, `kgdb_breakpoint`); non-Linux uses compiler/arch intrinsics.
- **Integration role:** All SPL math/type code relies on these assertions for overflow/contract checks.
- **Risks:** In non-debug builds, assertions can compile to no-ops, so runtime safety depends on callers; macro behavior differs significantly per target.
- **Study notes:** When validating behavior differences across environments, inspect this file first.

### `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/spl_fixpt31_32.c`
- **Purpose:** Implements 31.32 fixed-point arithmetic, transcendentals, and hardware-format conversion helpers.
- **Important symbols/config:** Core ops (`from_fraction`, `mul`, `sqr`, `recip`), trig (`sinc/sin/cos`), exp/log approximations, and packing helpers (`u4d19/u3d19/u2d19/u0d19`, clamp variants, signed `s4d19`).
- **Dependencies:** Uses division wrappers from `spl_os_types.h`, assertions from `spl_debug.h`, and constants/prototypes from `spl_fixpt31_32.h`.
- **Integration role:** Numeric foundation for scaler ratio/init/filter math and register field encoding.
- **Risks:** Several TODO-noted approximation limits; argument-domain assumptions are strict; no robust exceptional-value model; precision/overflow behavior depends on assert-enabled builds.
- **Study notes:** Distinguish “math-quality” paths (Taylor/Newton approximations) from “bit-packing” paths for hardware programming.

### `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/spl_fixpt31_32.h`
- **Purpose:** Public fixed-point API and many inline primitives.
- **Important symbols/config:** `struct spl_fixed31_32`, constants (`zero`, `epsilon`, `half`, `one`), inline comparisons/arithmetic/rounding/truncation, and declarations for non-inline implementations.
- **Dependencies:** Pulls in debug/assert macros and OS types.
- **Integration role:** Header-only fast path for common operations across SPL; C file provides heavier math/conversion routines.
- **Risks:** Header notes already warn about limited validation domains; duplicate `LLONG_MIN/MAX` guard blocks suggest portability debt; rounding helpers’ negative-value semantics should be verified against mathematical floor/ceil expectations.
- **Study notes:** Treat function comments as behavioral contract; many consumers likely rely on these exact bit-level semantics.

### `sources/graphics/mesa/src/amd/vpelib/src/imported/SPL/spl_os_types.h`
- **Purpose:** OS abstraction for primitive types, division helpers, swap/min macros, and symbol namespacing.
- **Important symbols/config:** `spl_div_*` wrappers, `spl_swap`, `spl_min`, and `SPL_NAMESPACE(symbol)` with optional `SPL_PFX_` prefixing.
- **Build-time switches:** Linux kernel includes and helper mapping under `LINUX_DM`; standard C headers and plain arithmetic elsewhere.
- **Dependencies:** Includes `spl_debug.h`; Linux path depends on kernel APIs (`div_u64*`, `div64_*`).
- **Integration role:** Low-level portability shim used by fixed-point and higher SPL modules to stay cross-environment.
- **Risks:** Macro-based utilities can have typical macro pitfalls; behavioral differences between kernel helpers and plain C division should be considered for edge cases.
- **Study notes:** `SPL_NAMESPACE` is key for symbol prefixing/import strategy in “imported SPL” code.

