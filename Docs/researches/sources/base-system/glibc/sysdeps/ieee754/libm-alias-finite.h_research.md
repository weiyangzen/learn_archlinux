# Research: sources/base-system/glibc/sysdeps/ieee754/libm-alias-finite.h

Source group: `group-002726-d83efab100d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/Makefile`
- **Purpose:** Installs `ieee754.h` as a sysdep header when building the `math` subdir.
- **Important symbols/config:** `ifeq ($(subdir),math)` gate; `sysdep_headers += ieee754.h`.
- **Dependencies:** Relies on glibc make rules that consume `sysdep_headers`.
- **Integration role:** Ensures internal IEEE layout definitions are available to math/libm sources on this sysdeps path.
- **Risks:** If `subdir` logic changes, header may silently stop exporting to math build.
- **Study notes:** Very small but high-impact for header visibility in the math subsystem.

### `sources/base-system/glibc/sysdeps/ieee754/ieee754.h`
- **Purpose:** Defines unions/bitfields exposing IEEE binary layout for `float`, `double`, and IEEE854-style `long double`.
- **Important symbols/config:** `union ieee754_float`, `union ieee754_double`, `union ieee854_long_double`; `IEEE754_FLOAT_BIAS`, `IEEE754_DOUBLE_BIAS`, `IEEE854_LONG_DOUBLE_BIAS`; endian branches on `__BYTE_ORDER` and `__FLOAT_WORD_ORDER`.
- **Dependencies:** `<features.h>`, `<bits/endian.h>`, ABI/compiler bitfield behavior.
- **Integration role:** Shared low-level representation access for libm and related floating-point internals (sign/exponent/mantissa/quiet-NaN bits).
- **Risks:** Bitfield layout is implementation-sensitive; correctness depends on architecture endian macros and expected word ordering. Porting risk is highest around `long double` format assumptions.
- **Study notes:** NaN-specific structs (`ieee_nan`) are key for signaling-vs-quiet behavior checks.

### `sources/base-system/glibc/sysdeps/ieee754/k_standard.c`
- **Purpose:** Central SVID/POSIX/XOPEN-style math exception handler for double path (`__kernel_standard`).
- **Important symbols/config:** `__kernel_standard(double x, double y, int type)`; large `type` dispatch table (1..50, plus `+100` float and `+200` long-double variants by naming convention); `_LIB_VERSION`; `matherr`; `__set_errno`; `WRITE2`.
- **Dependencies:** `<math.h>`, `<math_private.h>`, `<math-svid-compat.h>`, `<errno.h>`; runtime/libm globals and compatibility symbol setup elsewhere.
- **Integration role:** Called by libm functions to convert IEEE exceptions/domain cases into legacy-compatible return values and errno/signaling behavior.
- **Risks:** Behavior is intentionally legacy and non-uniform across `_SVID_`, `_POSIX_`, others; subtle sign handling for `pow` cases; dead-path assumptions (`__builtin_unreachable`) rely on callers using valid `type`.
- **Study notes:** The `type` code contract is foundational; many wrappers delegate here rather than duplicating policy.

### `sources/base-system/glibc/sysdeps/ieee754/k_standardf.c`
- **Purpose:** Float entrypoint wrapper for standard error handling.
- **Important symbols/config:** `__kernel_standard_f(float x, float y, int type)` returns `__kernel_standard(x, y, type)`.
- **Dependencies:** `<math.h>`, `<math-svid-compat.h>`, and `LIBM_SVID_COMPAT`.
- **Integration role:** Avoids duplicating policy logic; reuses double handler for float compatibility path.
- **Risks:** Implicit float->double promotion means behavior is defined by double handler semantics, not float-specific payload detail.
- **Study notes:** Minimal shim; useful marker that type-code space includes float variants (`+100`).

### `sources/base-system/glibc/sysdeps/ieee754/k_standardl.c`
- **Purpose:** Long-double compatibility handler with targeted overrides, then fallback to double handler.
- **Important symbols/config:** `__kernel_standard_l(long double x, long double y, int type)`; special cases `221`/`222` (`powl` overflow/underflow); `feholdexcept`/`fesetenv`; `math_force_eval`.
- **Dependencies:** `<math.h>`, `<math-barriers.h>`, `<math-svid-compat.h>`, `<fenv.h>`, `<float.h>`, `<errno.h>`.
- **Integration role:** Preserves fenv behavior and long-double-specific sign/integrality handling for key `powl` cases before delegating to `__kernel_standard`.
- **Risks:** Converts args to `double` (`dx`,`dy`) for `struct exception`, which can lose precision in reported arguments; only two long-double-specific type cases are customized.
- **Study notes:** The fenv save/restore plus forced eval is deliberate to avoid disturbing caller exception state while still evaluating arguments.

### `sources/base-system/glibc/sysdeps/ieee754/libm-alias-finite.h`
- **Purpose:** Macro layer for creating compat aliases to `*_finite` libm symbols.
- **Important symbols/config:** `libm_alias_finite(from, to)`; gated by `SHLIB_COMPAT(libm, GLIBC_2_15, GLIBC_2_31)`; uses `compat_symbol` and `FIRST_VERSION_libm_*`.
- **Dependencies:** `<first-versions.h>`, `<shlib-compat.h>`, glibc symbol-version framework.
- **Integration role:** Maintains ABI compatibility for historical `-ffinite-math-only` related symbol names without forcing support on newer architectures.
- **Risks:** Version-gate mistakes can break runtime symbol resolution for old binaries.
- **Study notes:** This is ABI plumbing, not math logic; critical during architecture bring-up and symbol map audits.

### `sources/base-system/glibc/sysdeps/ieee754/s_lib_version.c`
- **Purpose:** Defines default libm compatibility mode variable and exports `_LIB_VERSION` compat symbol.
- **Important symbols/config:** `_LIB_VERSION_INTERNAL = _POSIX_`; `compat_symbol(libm, _LIB_VERSION_INTERNAL, _LIB_VERSION, GLIBC_2_0)`.
- **Dependencies:** `<math-svid-compat.h>`; `LIBM_SVID_COMPAT`.
- **Integration role:** Supplies global policy knob consumed by `__kernel_standard` and related paths.
- **Risks:** Global mutable mode can alter math error semantics process-wide.
- **Study notes:** Defaulting to `_POSIX_` explains many errno-centric branches in exception handlers.

### `sources/base-system/glibc/sysdeps/ieee754/s_matherr.c`
- **Purpose:** Provides default weak `matherr` implementation for SVID-compat pathway.
- **Important symbols/config:** `__matherr(struct exception *x)` returns `0` (not handled), except quick NaN guard on `arg1`; exported as `matherr` via `compat_symbol`.
- **Dependencies:** `<math-svid-compat.h>` and weak symbol/compat machinery.
- **Integration role:** Lets applications override `matherr`; otherwise libm falls back to default errno/message behavior.
- **Risks:** Legacy hook surface can cause app-dependent behavior differences; NaN check is minimal and does not implement custom handling.
- **Study notes:** Important for understanding why many `__kernel_standard` branches call `matherr(&exc)` before setting errno/messages.

### `sources/base-system/glibc/sysdeps/ieee754/s_signgam.c`
- **Purpose:** Defines storage for `signgam` used by gamma-family functions.
- **Important symbols/config:** `int __signgam = 0;` and `weak_alias(__signgam, signgam)`.
- **Dependencies:** `<math.h>` and alias macros.
- **Integration role:** Provides ABI-visible `signgam` variable alias backed by internal symbol.
- **Risks:** Global variable is thread-visible shared state unless caller uses reentrant alternatives; can be overwritten by function calls.
- **Study notes:** Small file but part of long-standing libm API contract around `lgamma`/`tgamma` sign reporting.

