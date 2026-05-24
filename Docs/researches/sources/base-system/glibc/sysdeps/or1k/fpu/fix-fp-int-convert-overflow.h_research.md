# Research: sources/base-system/glibc/sysdeps/or1k/fpu/fix-fp-int-convert-overflow.h

Source group: `group-002844-594bdd7f0e33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fclrexcpt.c`
- **Purpose:** Implements `feclearexcept` for OpenRISC by clearing selected FP exception flags in the FPU control/status word.
- **Important symbols/config:** `__feclearexcept`, `FE_ALL_EXCEPT`, `_FPU_GETCW`, `_FPU_SETCW`, `libm_hidden_def`, `weak_alias`.
- **Dependencies:** `<fenv.h>` for exception masks/API; `<fpu_control.h>` for OR1K control-word access/macros.
- **Integration role:** Arch-specific backend for C99 fenv API; exported as both internal (`__feclearexcept`) and public (`feclearexcept`) symbols.
- **Risks:** Assumes exception flags are directly writable bits in the same control word; silently ignores unsupported bits via mask.
- **Study notes:** Pattern is read-modify-write with “write only if changed” optimization used across this directory.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fegetenv.c`
- **Purpose:** Saves current full FP environment.
- **Important symbols/config:** `__fegetenv(fenv_t *envp)`, `_FPU_GETCW(*envp)`, hidden/weak symbol plumbing.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Minimal arch binding used by generic math/libc consumers expecting `fegetenv`.
- **Risks:** No null-pointer guard (consistent with libc contracts, but caller misuse is UB).
- **Study notes:** Here `fenv_t` is effectively compatible with raw control word storage.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fegetmode.c`
- **Purpose:** Stores current FP control modes (`femode_t`) for OR1K.
- **Important symbols/config:** `fegetmode(femode_t *modep)`, `_FPU_GETCW(*modep)`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Supports mode-only API (distinct from full env APIs).
- **Risks:** Writes entire control word into `femode_t`; correctness depends on type/layout expectations in glibc’s OR1K ABI.
- **Study notes:** Complementary with `fesetmode.c`, which only reapplies rounding bits.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fegetround.c`
- **Purpose:** Returns current rounding mode.
- **Important symbols/config:** `__fegetround`, `get_rounding_mode()`, alias visibility macros.
- **Dependencies:** `<fenv.h>`, local `<get-rounding-mode.h>`.
- **Integration role:** Standard `fegetround` entrypoint with architecture-local extractor.
- **Risks:** Depends on `_FPU_FPCSR_RM_MASK` semantics in helper header.
- **Study notes:** Keeps implementation centralized by delegating to shared inline helper.

## `sources/base-system/glibc/sysdeps/or1k/fpu/feholdexcpt.c`
- **Purpose:** Implements `feholdexcept`: save environment and clear current exceptions.
- **Important symbols/config:** `__feholdexcept`, `libc_feholdexcept_or1k`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Thin wrapper to private inline implementation for reuse across float variants/internal paths.
- **Risks:** Behavior correctness is concentrated in `fenv_private.h`; this file itself is just dispatch.
- **Study notes:** Typical glibc split: public API in `.c`, arch logic in private inline header.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fenv_private.h`
- **Purpose:** Central OR1K private fenv operations used by libc/libm internals.
- **Important symbols/config:**
  - Save/clear/update env: `libc_feholdexcept_or1k`, `libc_fesetenv_or1k`, `libc_feupdateenv_test_or1k`, `libc_feupdateenv_or1k`.
  - Rounding control: `libc_fesetround_or1k`, `libc_feholdexcept_setround_or1k`, `libc_feholdsetround_or1k`, `libc_feresetround_or1k`.
  - Exception query: `libc_fetestexcept_or1k`.
  - Key masks/constants: `FE_ALL_EXCEPT`, `_FPU_FPCSR_RM_MASK`, `_FPU_DEFAULT`, `FE_DFL_ENV`.
  - Macro remaps for `float`/`double`/`long double` variants.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`, `__glibc_unlikely`, `__feraiseexcept`, plus `#include_next <fenv_private.h>` layering.
- **Integration role:** Core architecture specialization point bridging generic math code to OR1K FPU CSR format.
- **Risks:**
  - `feupdateenv` re-raises saved exceptions via `__feraiseexcept`; correctness depends on raise sequence and trap-mask behavior.
  - Multiple helpers assume env/mode data are representable as raw control word bits.
  - Subtle rounding restore logic (`xor` with mask) must match hardware encoding exactly.
- **Study notes:** This is the highest-value file for understanding OR1K fenv behavior; map each helper to corresponding public API wrappers.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fesetenv.c`
- **Purpose:** Installs a full FP environment.
- **Important symbols/config:** `__fesetenv`, `libc_fesetenv_or1k`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Public API wrapper; handles `FE_DFL_ENV` indirectly via private helper.
- **Risks:** Any env validation policy is absent here; assumes provided `fenv_t` is valid for OR1K.
- **Study notes:** Pair with `libc_fesetenv_or1k` for default-environment semantics.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fesetexcept.c`
- **Purpose:** Sets selected FP exception flags.
- **Important symbols/config:** `fesetexcept(int excepts)`, mask with `FE_ALL_EXCEPT`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Direct flag-setting primitive, used independently from raise-by-operation behavior.
- **Risks:** Sets status bits directly rather than executing faulting ops; may differ from trap side-effects expected by some code paths.
- **Study notes:** Distinct from `feraiseexcept`: this mutates flags, not necessarily exception signaling path.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fesetmode.c`
- **Purpose:** Applies FP control mode (rounding mode subset).
- **Important symbols/config:** `fesetmode(const femode_t *modep)`, `_FPU_FPCSR_RM_MASK`, `FE_DFL_MODE`, `_FPU_DEFAULT`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Mode-only restore API; preserves non-rounding bits while replacing rounding bits.
- **Risks:** Ignores any non-rounding bits in `*modep` by design; callers expecting broader mode restore must use env APIs.
- **Study notes:** Good example of selective CSR field update with default-mode fallback path.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fesetround.c`
- **Purpose:** Validates and sets rounding direction.
- **Important symbols/config:** `__fesetround(int round)`, accepted constants: `FE_TONEAREST`, `FE_TOWARDZERO`, `FE_DOWNWARD`, `FE_UPWARD`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Standard `fesetround` entry; delegates write logic to private helper after argument validation.
- **Risks:** On invalid input returns `round` (nonzero) rather than fixed `1`; valid per “nonzero error” style but unusual.
- **Study notes:** Separation of validation and CSR write avoids duplicating bit-manipulation code.

## `sources/base-system/glibc/sysdeps/or1k/fpu/feupdateenv.c`
- **Purpose:** Restores environment while preserving/raising pending exceptions.
- **Important symbols/config:** `__feupdateenv`, `libc_feupdateenv_or1k`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Public API front for the more complex merge-and-reraise logic in private header.
- **Risks:** Correctness sensitive to helper’s ordering: capture current exceptions, set env, then raise.
- **Study notes:** Inspect with `libc_feupdateenv_test_or1k` to understand exception propagation behavior.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fgetexcptflg.c`
- **Purpose:** Captures selected exception flags into `fexcept_t`.
- **Important symbols/config:** `fegetexceptflag(fexcept_t *flagp, int excepts)`, `libc_fetestexcept_or1k`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Read-side companion to `fesetexceptflag`.
- **Risks:** Stores only masked result; consumers must treat `fexcept_t` as opaque token for restore API.
- **Study notes:** Delegation to private `fetest` keeps mask semantics consistent across APIs.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fix-fp-int-convert-overflow.h`
- **Purpose:** Declares which float-to-int conversion overflow fixups are needed on OR1K.
- **Important symbols/config:** `FIX_*_CONVERT_OVERFLOW` macros; only `*_LLONG_*` for `float` and `double` are enabled (`1`), others disabled (`0`).
- **Dependencies:** Preprocessor-only policy header; consumed by generic conversion code paths.
- **Integration role:** Architecture capability/quirk matrix for libgcc/glibc conversion exception correctness.
- **Risks:** Wrong flags here can cause missing overflow exceptions or spurious inexact flags.
- **Study notes:** Tied to GCC bug context noted in comment; useful for audit of long long conversion routines.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fraiseexcpt.c`
- **Purpose:** Implements `feraiseexcept` by executing FP ops that trigger specific exceptions.
- **Important symbols/config:** `__feraiseexcept`, checks for `FE_INEXACT/UNDERFLOW/OVERFLOW/DIVBYZERO/INVALID`; inline OR1K asm ops `lf.div.s`, `lf.mul.s`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`, `<float.h>`, `<math.h>`.
- **Integration role:** Exception signaling backend used directly and by env-update helpers.
- **Risks:**
  - Uses operation-based triggering; depends on compiler/asm constraints and hardware exception behavior.
  - Potential multiple flags raised per operation (hardware-dependent), not strictly isolated one-flag toggles.
  - Comment typo “EXPECTS” likely harmless but indicates minimal polish.
- **Study notes:** Critical for runtime exception semantics; validate against OR1K FPU spec if debugging trap/flag anomalies.

## `sources/base-system/glibc/sysdeps/or1k/fpu/fsetexcptflg.c`
- **Purpose:** Restores selected exception flags from saved `fexcept_t`.
- **Important symbols/config:** `fesetexceptflag(const fexcept_t *flagp, int excepts)`, mask with `FE_ALL_EXCEPT`, merge formula `(cw & ~excepts) | (*flagp & excepts)`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Completes get/set exception flag pair with `fegetexceptflag`.
- **Risks:** Only status flags are restored; any non-flag bits in `*flagp` intentionally ignored.
- **Study notes:** Canonical bit-restore pattern; useful reference for other flag-manipulation ports.

## `sources/base-system/glibc/sysdeps/or1k/fpu/ftestexcept.c`
- **Purpose:** Tests which requested exception flags are currently set.
- **Important symbols/config:** `__fetestexcept(int excepts)`, `libc_fetestexcept_or1k`.
- **Dependencies:** `<fenv.h>`, `<fenv_private.h>`.
- **Integration role:** Public API wrapper around shared inline tester.
- **Risks:** Behavior inherits masking and representation assumptions from private helper.
- **Study notes:** Together with `fgetexcptflg.c`, demonstrates split between direct query and opaque-flag save APIs.

## `sources/base-system/glibc/sysdeps/or1k/fpu/get-rounding-mode.h`
- **Purpose:** Internal inline helper to read current rounding mode from FPU control word.
- **Important symbols/config:** `get_rounding_mode()`, `_FPU_GETCW`, `_FPU_FPCSR_RM_MASK`.
- **Dependencies:** `<fenv.h>`, `<fpu_control.h>`.
- **Integration role:** Shared utility used by `fegetround.c` and potentially other libc internals.
- **Risks:** Returns raw masked bits; relies on these bits matching public `FE_*` rounding constants.
- **Study notes:** Small but central glue point between hardware CSR encoding and libc API return values.

