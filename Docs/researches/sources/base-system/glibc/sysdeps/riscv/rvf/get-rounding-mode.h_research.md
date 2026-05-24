# Research: sources/base-system/glibc/sysdeps/riscv/rvf/get-rounding-mode.h

Source group: `group-002999-81b2c9911f0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fclrexcpt.c`
- Purpose: Implements `feclearexcept` for RISC-V by clearing selected FP exception flags.
- Important symbols/configuration: `__feclearexcept`, `csrc fflags, %0`, `libm_hidden_def`, `weak_alias`.
- Dependencies: `<fenv.h>` for exception masks, `<fpu_control.h>` for ABI/context.
- Integration role: Low-level backend for C99 fenv API; used by libm/libc code expecting POSIX-style exception control.
- Risks: No explicit masking to `FE_ALL_EXCEPT`; relies on caller-valid bits and ISA behavior for non-flag bits.
- Study notes: `csrc` clears CSR bits atomically relative to CSR op semantics.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fegetenv.c`
- Purpose: Saves current floating-point environment into `fenv_t`.
- Important symbols/configuration: `__fegetenv`, `_FPU_GETCW(*envp)`.
- Dependencies: `<fenv.h>`, `<fpu_control.h>` where `_FPU_GETCW` is defined.
- Integration role: Canonical environment snapshot entry point for `feholdexcept`, `feupdateenv` workflows.
- Risks: Assumes `fenv_t` matches control-word/fcsr layout expected by `_FPU_GETCW`.
- Study notes: Always returns `0`; error paths are not represented for this target.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fegetmode.c`
- Purpose: Captures only FP control mode state (`femode_t`), not exception flags.
- Important symbols/configuration: `fegetmode`, `_FPU_GETCW(*modep)`.
- Dependencies: `<fenv.h>`, `<fpu_control.h>`.
- Integration role: Supports GNU mode APIs that split “mode” from full environment.
- Risks: Uses same raw read primitive as full env; correctness depends on consumers masking out exception bits.
- Study notes: Minimal wrapper; semantics are established mostly by `femode_t` contract.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fegetround.c`
- Purpose: Returns active rounding mode.
- Important symbols/configuration: `__fegetround`, `riscv_getround()`.
- Dependencies: `<fenv_private.h>` for target-specific inline helper.
- Integration role: Standard fenv API endpoint delegating to shared RISC-V private helper.
- Risks: None obvious; helper ultimately relies on hardware `frrm` path.
- Study notes: Hidden/weak symbol pattern matches other glibc math ABI exports.

### `sources/base-system/glibc/sysdeps/riscv/rvf/feholdexcpt.c`
- Purpose: Save env and clear exception flags (`feholdexcept` semantics).
- Important symbols/configuration: `__feholdexcept`, `libc_feholdexcept_riscv`.
- Dependencies: `<fenv_private.h>` inline CSR helper.
- Integration role: Core for exception-suppression regions in libm algorithms.
- Risks: Depends on `libc_feholdexcept_riscv` preserving non-exception control bits correctly.
- Study notes: Thin wrapper; behavior is concentrated in `fenv_private.h`.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fenv_private.h`
- Purpose: Central RISC-V private fenv abstraction layer used across libm/libc internals.
- Important symbols/configuration: `riscv_getround/setround`, `riscv_getflags/setflags`, `libc_feholdexcept_*`, `libc_fesetenv_*`, `libc_feupdateenv_*`, `libc_feholdsetround_*`, macro remaps for `f`, `l` variants, `#include_next <fenv_private.h>`.
- Dependencies: `<fenv.h>`, `<fpu_control.h>`, local `get-rounding-mode.h`, GCC inline asm and CSR instructions (`frflags/fsflags/fsrm/csrrc/csrrw/csrw`).
- Integration role: Defines target behavior for generic math templates and exception/rounding save-restore patterns.
- Risks: Two “improperly-formatted fenv_t” helper pairs are intentionally specialized and unsafe if mixed with general env APIs; CSR bit-layout coupling is strict.
- Study notes: `FE_DFL_ENV`/`FE_DFL_MODE` handling is by zeroing env when default sentinel passed; review this header first to understand all rvf wrappers.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fesetenv.c`
- Purpose: Installs a full floating-point environment.
- Important symbols/configuration: `__fesetenv`, `libc_fesetenv_riscv`.
- Dependencies: `<fenv_private.h>`.
- Integration role: Public `fesetenv` bridge to private RISC-V env writer.
- Risks: Correctness relies on sentinel handling (`FE_DFL_ENV`) and raw `fenv_t` layout from helper.
- Study notes: Complements `fegetenv`/`feupdateenv` round-trip path.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fesetexcept.c`
- Purpose: GNU extension-style explicit setting of exception flags.
- Important symbols/configuration: `fesetexcept`, `csrs fflags, %0`.
- Dependencies: `<fenv.h>`.
- Integration role: Direct flag-set primitive; parallel to `feraiseexcept` implementation.
- Risks: No pre-mask to `FE_ALL_EXCEPT`; caller must pass valid bits.
- Study notes: Uses OR-set semantics, not overwrite.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fesetmode.c`
- Purpose: Installs floating-point control modes while leaving exception flags cleared/preserved per API intent.
- Important symbols/configuration: clears mode bits via `csrc fcsr, ~FE_ALL_EXCEPT`, then sets bits from `*modep & ~FE_ALL_EXCEPT` unless `FE_DFL_MODE`.
- Dependencies: `<fenv.h>`, `<fpu_control.h>`.
- Integration role: RISC-V implementation of mode-only API; separates mode management from exception state.
- Risks: Relies on `~FE_ALL_EXCEPT` matching mode-bit region in `fcsr`; portability is architecture-layout specific.
- Study notes: Default mode path effectively clears mode bits to ISA default encoding.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fesetround.c`
- Purpose: Sets rounding mode with validation.
- Important symbols/configuration: `__fesetround`, accepts `FE_TONEAREST/FE_TOWARDZERO/FE_DOWNWARD/FE_UPWARD`, calls `riscv_setround`.
- Dependencies: `<fenv_private.h>`.
- Integration role: Public rounding-control API with target helper backend.
- Risks: Returns `round` (nonzero) on invalid input rather than fixed `-1`; caller should only test nonzero.
- Study notes: Validation here is stricter than raw helper APIs.

### `sources/base-system/glibc/sysdeps/riscv/rvf/feupdateenv.c`
- Purpose: Restore environment and re-raise saved current exceptions.
- Important symbols/configuration: `__feupdateenv`, `libc_feupdateenv_riscv`.
- Dependencies: `<fenv_private.h>`.
- Integration role: Required by C fenv for scoped env updates with sticky exception propagation.
- Risks: Behavior depends on helper’s `env | riscv_getflags()` merge semantics.
- Study notes: Pair with `libc_feupdateenv_test_riscv` for conditional flag testing use-cases.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fgetexcptflg.c`
- Purpose: Snapshot selected exception flags.
- Important symbols/configuration: `fegetexceptflag`, `*flagp = riscv_getflags() & excepts`.
- Dependencies: `<fenv_private.h>`.
- Integration role: Standard fenv flag save primitive for later `fesetexceptflag`.
- Risks: Does not sanitize `excepts` against `FE_ALL_EXCEPT`.
- Study notes: Stored representation is target-specific but opaque to callers by API design.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fraiseexcpt.c`
- Purpose: Raises (sets sticky) specified floating-point exceptions.
- Important symbols/configuration: `__feraiseexcept`, `csrs fflags, %0`.
- Dependencies: `<fenv.h>`, `<fpu_control.h>`.
- Integration role: Public `feraiseexcept` backend; equivalent low-level action to `fesetexcept`.
- Risks: Does not trigger arithmetic operation-based traps; only flag manipulation.
- Study notes: On targets with trap-disabled default, this is expected C behavior.

### `sources/base-system/glibc/sysdeps/riscv/rvf/fsetexcptflg.c`
- Purpose: Restore selected exception flags from saved `fexcept_t`.
- Important symbols/configuration: clear selected bits (`csrc fflags, excepts`), then set `flags & excepts` (`csrs`).
- Dependencies: `<fenv.h>`, `<fpu_control.h>`.
- Integration role: Completes save/restore exception-flag pair with `fegetexceptflag`.
- Risks: Two-step clear/set is not transactional against asynchronous FP activity.
- Study notes: Preserves unselected flags by masking.

### `sources/base-system/glibc/sysdeps/riscv/rvf/ftestexcept.c`
- Purpose: Tests currently raised exception subset.
- Important symbols/configuration: `__fetestexcept`, `libc_fetestexcept_riscv(excepts)`.
- Dependencies: `<fenv_private.h>`.
- Integration role: Public query API wrapper around private inline fast path.
- Risks: Caller-provided mask governs output; invalid masks may leak nonstandard bits.
- Study notes: Returns masked bits, not boolean.

### `sources/base-system/glibc/sysdeps/riscv/rvf/get-rounding-mode.h`
- Purpose: Internal primitive for reading current rounding mode.
- Important symbols/configuration: `get_rounding_mode()`, `asm volatile("frrm %0")`.
- Dependencies: RISC-V F extension assembler support.
- Integration role: Shared by `fenv_private.h`/math internals that need fast mode reads.
- Risks: Inline asm contract assumes compiler honors CSR read side effects.
- Study notes: Keeps rounding retrieval decoupled from full `fcsr` handling.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_ceilf.c`
- Purpose: RISC-V `ceilf` using hardware convert instructions with explicit round-up mode.
- Important symbols/configuration: `fcvt.w.s ... rup`, `fcvt.s.w ... rup`, NaN fast-path (`x+x`), `mag < 1<<__FLT_MANT_DIG__`, flag save/restore via `riscv_getflags/setflags`.
- Dependencies: `<math.h>`, `<fenv_private.h>`, `<libm-alias-float.h>`.
- Integration role: Optimized libm scalar implementation while preserving required exception behavior (no extra inexact from helper conversions).
- Risks: `fcvt.w.s` integer-width path depends on finite-range guard; correctness tied to mantissa-threshold assumption.
- Study notes: `copysignf` preserves signed zero semantics.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_finitef.c`
- Purpose: Implements `finitef` classification using hardware `fclass`.
- Important symbols/configuration: `_FCLASS(x) & ~(_FCLASS_INF | _FCLASS_NAN)`.
- Dependencies: `<math.h>`, `<fenv_private.h>` for `_FCLASS` macros.
- Integration role: Fast legacy classification API.
- Risks: Returns nonzero bitmask, not strictly `1`; callers should treat as boolean.
- Study notes: Avoids branch-heavy software bit decoding.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_floorf.c`
- Purpose: RISC-V `floorf` via conversion round-down mode.
- Important symbols/configuration: `fcvt.w.s ... rdn`, `fcvt.s.w ... rdn`, NaN path, magnitude gate, flags restore.
- Dependencies: same pattern as `s_ceilf.c`.
- Integration role: Architecture-optimized directed rounding.
- Risks: Same convert-width/threshold coupling as `ceilf`.
- Study notes: Sticky flags are restored to avoid unintended flag changes.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_fmaxf.c`
- Purpose: Implements `fmaxf` with hardware `fmax.s`, plus explicit signaling-NaN handling.
- Important symbols/configuration: `_FCLASS_SNAN` check; fallback `x + y` to raise invalid for sNaN.
- Dependencies: `<math.h>`, `<fenv_private.h>`, alias macros.
- Integration role: IEEE-754 conformant max semantics with hardware acceleration.
- Risks: Behavior for quiet-NaN relies on ISA `fmax.s` semantics; sNaN handling is manual.
- Study notes: `__glibc_unlikely` hints branch prediction for rare sNaN path.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_fminf.c`
- Purpose: `fminf` counterpart of `fmaxf`.
- Important symbols/configuration: `_FCLASS_SNAN` guard, `fmin.s` instruction, `x+y` invalid-trigger path.
- Dependencies: same as `s_fmaxf.c`.
- Integration role: Completes min/max scalar pair with consistent NaN policy.
- Risks: Same ISA-dependence for quiet-NaN corner cases.
- Study notes: Structure intentionally mirrors `fmaxf` for maintainability.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_fpclassifyf.c`
- Purpose: Maps RISC-V `fclass` bits to C `FP_*` categories.
- Important symbols/configuration: `_FCLASS_*` masks, ordered checks for normal/zero/subnormal/infinite/NaN.
- Dependencies: `<math.h>`, `<fenv_private.h>`.
- Integration role: Core classification routine used by macros/functions requiring exact category.
- Risks: Assumes mutually sensible `_FCLASS` mask groups from target headers.
- Study notes: Uses `__builtin_expect` to bias likely classes.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_isinff.c`
- Purpose: Returns sign-aware infinity indicator (`-1`, `0`, `1`).
- Important symbols/configuration: `_FCLASS_MINF`, `_FCLASS_PINF`, bitwise composition.
- Dependencies: `<math.h>`, `<fenv_private.h>`.
- Integration role: Legacy GNU/POSIX helper API.
- Risks: Bitwise expression is compact but non-obvious; easy to misread in maintenance.
- Study notes: Negative infinity produces `-1` via unary minus branch.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_isnanf.c`
- Purpose: NaN predicate for float.
- Important symbols/configuration: `(_FCLASS(x) & _FCLASS_NAN) != 0`.
- Dependencies: `<math.h>`, `<fenv_private.h>`.
- Integration role: Fast target-specific predicate used directly or through wrappers.
- Risks: Depends on `_FCLASS_NAN` including both qNaN and sNaN bits.
- Study notes: Straight-line, branchless check.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_issignalingf.c`
- Purpose: Detect signaling NaN for float.
- Important symbols/configuration: `_FCLASS_SNAN`.
- Dependencies: `<math.h>`, `<fenv_private.h>`.
- Integration role: Needed for strict IEEE invalid-operation behavior in higher-level math ops.
- Risks: Exactness depends on hardware/classification macro fidelity.
- Study notes: Exported as hidden internal symbol (`libm_hidden_def`).

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_lrintf.c`
- Purpose: Implements `lrintf` via FP-to-int conversion using current rounding mode.
- Important symbols/configuration: `OP` selected by `__WORDSIZE` (`fcvt.l.s` vs `fcvt.w.s`), no explicit RM suffix.
- Dependencies: `<math.h>`, `<stdint.h>`, alias macro header.
- Integration role: Low-overhead integer-round conversion respecting current `frm`.
- Risks: Overflow/invalid behavior follows hardware `fcvt` flags and C/POSIX contracts; no explicit software checks.
- Study notes: Word-size conditional is critical for ABI correctness.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_lroundf.c`
- Purpose: Implements `lroundf` using round-to-nearest-away (`rmm`) regardless of current mode.
- Important symbols/configuration: `OP ... , rmm`.
- Dependencies: same as `s_lrintf.c`.
- Integration role: Distinct from `lrintf` by fixed rounding-rule semantics.
- Risks: Same overflow/invalid reliance on hardware conversion edge handling.
- Study notes: Mirrors `lrintf` structure; only rounding-mode operand differs.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_nearbyintf.c`
- Purpose: `nearbyintf` implementation that rounds per current mode without raising inexact.
- Important symbols/configuration: convert int roundtrip (`fcvt.w.s`/`fcvt.s.w`), save/restore flags, NaN path, magnitude gate.
- Dependencies: `<fenv_private.h>` for flag ops.
- Integration role: Provides C99 distinction from `rintf` through exception-flag preservation.
- Risks: Depends on precise flag restore to suppress inexact side effects from conversion ops.
- Study notes: Same structural template as `roundf`/`truncf` variants, with default current RM.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_rintf.c`
- Purpose: `rintf` rounding according to current mode, allowing normal exception effects.
- Important symbols/configuration: conversion roundtrip without flag restore.
- Dependencies: `<math.h>`, alias headers, integer types.
- Integration role: Companion to `nearbyintf`; both share arithmetic core but differ in exception handling.
- Risks: May raise inexact due to conversion, which is intentional but easy to confuse with `nearbyintf`.
- Study notes: Includes explicit NaN handling (`x+x`) for proper propagation/invalid semantics.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_roundevenf.c`
- Purpose: Implements `roundevenf` (ties-to-even) via explicit `rne`.
- Important symbols/configuration: `fcvt.* ... rne`, flag save/restore.
- Dependencies: math + fenv private helpers + alias macros.
- Integration role: C23/extension style deterministic ties-to-even primitive independent of runtime `frm`.
- Risks: Same threshold/convert-width assumptions as other conversion-based rounders.
- Study notes: Flag restoration avoids altering caller-visible sticky flags.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_roundf.c`
- Purpose: Implements `roundf` (ties away from zero) via `rmm`.
- Important symbols/configuration: `fcvt.* ... rmm`, NaN path, flag save/restore.
- Dependencies: same as other directed round files.
- Integration role: Standard scalar rounding API mapped to ISA rounding-mode immediate.
- Risks: Correctness depends on RISC-V `rmm` semantics matching C `round`.
- Study notes: Preserves sign of zero with `copysignf`.

### `sources/base-system/glibc/sysdeps/riscv/rvf/s_truncf.c`
- Purpose: Implements `truncf` using round-toward-zero mode.
- Important symbols/configuration: `fcvt.* ... rtz`, flag save/restore, NaN/magnitude guards.
- Dependencies: math + fenv private + alias headers.
- Integration role: Final member of conversion-based rounding-family for float on rvf.
- Risks: Same conversion-bound assumptions; hidden dependency on correct `__FLT_MANT_DIG__` relation.
- Study notes: Shares reusable implementation pattern with `ceilf/floorf/roundf/roundevenf/nearbyintf`.

