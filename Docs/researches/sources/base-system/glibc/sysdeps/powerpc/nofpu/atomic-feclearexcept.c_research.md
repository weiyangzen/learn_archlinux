# Research: sources/base-system/glibc/sysdeps/powerpc/nofpu/atomic-feclearexcept.c

Source group: `group-002851-6b70024c1d14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/Makefile`
- **Purpose:** Build glue for PowerPC no-FPU soft-float path across `soft-fp` and `math` subdirs.
- **Key symbols/config:** Adds `sim-full`, `atomic-fe*`, `flt-rounds`, `sqrtsf2/sqrtdf2`; injects `fenv_const`; includes `../soft-fp/`.
- **Important config detail:** Per-file `CFLAGS` workarounds for GCC bug 29253 (`-fno-builtin-fabsl`, `$(config-cflags-signaling-nans)`) to avoid wrong zero sign / NaN-compare exception behavior.
- **Integration/risk/study:** Central policy point for ABI-visible behavior via compiler flags; risk is silent math semantic drift if flags are removed or not mirrored for new long-double sources.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/Subdirs`
- **Purpose:** Declares `soft-fp` subdir participation for this sysdeps variant.
- **Integration role:** Ensures soft-float helper routines are built/selected.
- **Risk/study:** Minimal file, but removing/renaming subdir breaks routine resolution in this port.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/Versions`
- **Purpose:** ABI version map for no-FPU exported/compat symbols in `libc`.
- **Key symbols/config:** GLIBC_2.3.2 soft-fp arithmetic helpers and sim state symbols; GLIBC_2.4 adds unsigned/compare helpers; GLIBC_2.19 adds atomic fenv helpers and `__flt_rounds`; `GLIBC_PRIVATE` thread-state internals.
- **Integration role:** Locks symbol availability and backward compatibility boundaries.
- **Risk/study:** Any symbol move/version bump is ABI-sensitive; private/thread symbols must not leak into public API accidentally.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/atomic-feclearexcept.c`
- **Purpose:** Atomic-compound-assignment helper to clear exception flags.
- **Key symbols:** `__atomic_feclearexcept`, writes `__sim_exceptions_thread = 0`.
- **Dependencies:** `soft-fp.h`, `soft-supp.h` (TLS sim state).
- **Risk/study:** Intentionally does not sync legacy globals (post-compat-era function); callers expecting old global side effects would be wrong.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/atomic-feholdexcept.c`
- **Purpose:** Save env + clear exceptions for atomic compound operations.
- **Key symbols:** `__atomic_feholdexcept(fenv_t*)`; packs from TLS via `fenv_union_t`; sets disabled mask to `FE_ALL_EXCEPT`.
- **Dependencies:** `soft-fp.h`, `soft-supp.h`.
- **Integration role:** Specialized fast path separate from classic `feholdexcept`.
- **Risk/study:** Only stores exceptions + disabled mask (not round mode), relying on comment assumption that arithmetic doesn’t alter rounding mode.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/atomic-feupdateenv.c`
- **Purpose:** Restore env and re-raise saved exceptions for atomic compound ops.
- **Key symbols:** `__atomic_feupdateenv`; merges old exception bits; may `raise(SIGFPE)`.
- **Dependencies:** `fenv_union_t`, TLS sim vars, `<signal.h>`.
- **Risk/study:** Signal behavior depends on mask math (`saved & ~disabled`); subtle trap timing differences are compatibility-critical.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fclrexcpt.c`
- **Purpose:** `feclearexcept` implementation for soft-float.
- **Key symbols:** `__feclearexcept`; clears selected bits in `__sim_exceptions_thread`; `SIM_SET_GLOBAL`.
- **Dependencies:** soft-fp support + `shlib-compat` versioned/compat symbol plumbing.
- **Integration role:** Public libm API with GLIBC_2_1 compat + GLIBC_2_2 versioned symbol.
- **Risk/study:** Must preserve dual TLS/global synchronization for old ABI consumers.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fedisblxcpt.c`
- **Purpose:** Implements GNU `fedisableexcept`.
- **Key symbols:** ORs disabled mask, returns previously enabled exceptions.
- **Dependencies:** `soft-supp.h`, `<fenv.h>`.
- **Risk/study:** Nonstandard API portability concern; correctness hinges on `FE_ALL_EXCEPT` mask interpretation.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/feenablxcpt.c`
- **Purpose:** Implements GNU `feenableexcept`.
- **Key symbols:** Clears bits in `__sim_disabled_exceptions_thread`; returns prior enabled mask.
- **Dependencies:** `soft-supp.h`, `<fenv.h>`.
- **Risk/study:** Same GNU-extension portability issue; enabling traps changes runtime signal behavior globally-per-thread.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fegetenv.c`
- **Purpose:** Save full floating-point env into `fenv_t`.
- **Key symbols:** `__fegetenv`; stores exception bits + round mode in `u.l[0]`, disabled mask in `u.l[1]`.
- **Dependencies:** `fenv_union_t`, shlib compat/versioned exports.
- **Integration role:** Foundational primitive for `feholdexcept`, `feupdateenv`, etc.
- **Risk/study:** Encoded bit layout in `fenv_t` is ABI-contractual and shared with constants in `fenv_const.c`.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fegetexcept.c`
- **Purpose:** Return currently enabled exception traps.
- **Key symbols:** `fegetexcept` computes `(~disabled) & FE_ALL_EXCEPT`.
- **Dependencies:** TLS mask state.
- **Risk/study:** Simple but definition of “enabled” tied to inverted disabled-mask model.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fegetmode.c`
- **Purpose:** Save control modes (`femode_t`) only.
- **Key symbols:** `fegetmode`; stores round mode + disabled mask via `fenv_union_t`.
- **Dependencies:** `soft-fp.h`, `soft-supp.h`.
- **Integration role:** C2x-style mode APIs split control modes from sticky exception flags.
- **Risk/study:** Shares binary representation with `fenv_t`; coupling documented in `fenv_const.c`.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fegetround.c`
- **Purpose:** Return current rounding mode.
- **Key symbols:** `__fegetround` -> `__sim_round_mode_thread`; weak alias `fegetround`.
- **Dependencies:** TLS sim state, libm hidden/weak macros.
- **Risk/study:** Assumes mode values align with FE_* constants used elsewhere.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/feholdexcpt.c`
- **Purpose:** Standard `feholdexcept`: save env, clear exceptions, mask all traps.
- **Key symbols:** `__feholdexcept`; calls `__fegetenv` then `__fesetenv` after rewriting `u.l`.
- **Dependencies:** `fenv_union_t`, FE constants, hidden/weak export macros.
- **Risk/study:** Uses literal `0x3` to keep rounding bits; bitfield contract must stay stable.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fenv_const.c`
- **Purpose:** Defines canonical bit patterns for `__fe_*_env` constants.
- **Key symbols/config:** `__fe_dfl_env = 0x000000003e000000`, `__fe_enabled_env = 0`, alias `__fe_dfl_mode`, alias `__fe_nonieee_env`.
- **Dependencies:** ABI layout assumption that `fenv_t`/`femode_t` representation matches encoded `unsigned long long`.
- **Risk/study:** Hard-coded constants are architecture+ABI sensitive; any layout change must coordinate with headers and env get/set logic.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fesetenv.c`
- **Purpose:** Install full floating-point env.
- **Key symbols:** `__fesetenv`; decodes `fenv_t` into exceptions, round mode, disabled mask; syncs compat globals.
- **Dependencies:** `fenv_union_t`, `SIM_SET_GLOBAL`, shlib compat/versioned exports.
- **Integration role:** Core setter used by `feholdexcept`/`feupdateenv`.
- **Risk/study:** Accepts raw `u.l[1]` for disabled mask (not masked by `FE_ALL_EXCEPT`), so callers must provide sane env.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fesetexcept.c`
- **Purpose:** Set (OR in) exception flags directly.
- **Key symbols:** `fesetexcept(int)` updates sticky exception TLS state with `FE_ALL_EXCEPT` mask.
- **Dependencies:** `soft-supp.h`.
- **Risk/study:** Does not raise signals; differs from `feraiseexcept` semantics.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fesetmode.c`
- **Purpose:** Install control modes from `femode_t`.
- **Key symbols:** `fesetmode` sets round mode + disabled mask, updates compat globals.
- **Dependencies:** `fenv_union_t`, TLS sim state.
- **Risk/study:** Writes `__sim_round_mode_thread = u.l[0]` without low-bit mask; malformed mode blobs could propagate invalid rounding mode.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fesetround.c`
- **Purpose:** Set rounding mode with validity check.
- **Key symbols:** `__fesetround`; rejects values `> FE_DOWNWARD`; syncs compat global.
- **Dependencies:** FE constants + hidden/weak alias macros.
- **Risk/study:** Validity check assumes contiguous enum ordering ending at `FE_DOWNWARD`.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/feupdateenv.c`
- **Purpose:** Standard `feupdateenv`: install env, then re-raise prior exceptions.
- **Key symbols:** `__feupdateenv`; calls `__fesetenv`; ORs saved flags; may `raise(SIGFPE)`.
- **Dependencies:** `signal.h`, TLS state, shlib compat/versioned exports.
- **Risk/study:** Trap condition computed from preexisting exceptions, not newly set env only; behavior must match libm/fenv standards and historical ABI.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fgetexcptflg.c`
- **Purpose:** Snapshot selected exception flags.
- **Key symbols:** `__fegetexceptflag(fexcept_t*, int)` stores masked sticky flags.
- **Dependencies:** soft-fp support + shlib compat symboling.
- **Risk/study:** `fexcept_t` representation portability is abstracted; bitwise storage relies on current ABI mapping.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/flt-rounds.c`
- **Purpose:** Implements `__flt_rounds` (`FLT_ROUNDS` runtime value).
- **Key symbols:** Maps `FP_RND_*` to C values `{0,1,2,3}`; aborts on unknown mode.
- **Dependencies:** `soft-fp.h`, `soft-supp.h`, `<stdlib.h>`.
- **Risk/study:** `abort()` on invalid round mode makes corrupted mode state fatal.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fraiseexcpt.c`
- **Purpose:** Raise specified floating exceptions.
- **Key symbols:** `__feraiseexcept`; sets sticky bits + compat global; raises `SIGFPE` if unmasked.
- **Dependencies:** `signal.h`, `soft-fp.h`, `soft-supp.h`, shlib compat/versioning.
- **Risk/study:** Uses caller `x` for trap test (not explicitly `& FE_ALL_EXCEPT`), so non-FE bits could influence logic if passed.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/fsetexcptflg.c`
- **Purpose:** Restore selected exception flags from snapshot.
- **Key symbols:** `__fesetexceptflag`; replace-only-on-mask pattern.
- **Dependencies:** soft-fp/supp headers; shlib compat/versioning.
- **Risk/study:** Does not trigger traps; caller must use `feraiseexcept` for signaling semantics.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/ftestexcept.c`
- **Purpose:** Test which requested exceptions are currently set.
- **Key symbols:** `__fetestexcept(int)` returns `__sim_exceptions_thread & x`.
- **Dependencies:** soft-fp/supp + hidden/weak exports.
- **Risk/study:** No FE_ALL_EXCEPT mask here; relies on caller passing standard bits.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/get-rounding-mode.h`
- **Purpose:** Internal inline accessor for libc rounding mode.
- **Key symbols:** `static inline int get_rounding_mode(void)` -> TLS round mode.
- **Dependencies:** `<fenv.h>`, `soft-supp.h`.
- **Integration role:** Header-level utility for generic libc code needing current mode without function call overhead.
- **Risk/study:** Tight coupling to simulated TLS state; alternate no-FPU backend must preserve this contract.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/sfp-machine.h`
- **Purpose:** Core soft-fp machine configuration for PowerPC no-FPU arithmetic and exception model.
- **Key symbols/config:** Word type sizes; multiply/divide “meat” macros; NaN policy macros (`_FP_CHOOSENAN`, `_FP_KEEPNANFRACP`); exception bit mappings; rounding/trapping macros; TLS externs; `__simulate_exceptions`.
- **Dependencies:** soft-fp macro framework, optional SPE path (`__NO_FPRS__` + `prctl`/`fenv_libc.h`), standard simulated path with `soft-supp` TLS vars.
- **Integration role:** Determines arithmetic semantics used by compiler helper routines (`__add*`, `__sqrt*`, etc.).
- **Risk/study:** Most fragile file: macro-level behavior, architecture-specific exception mapping, and NaN selection semantics can silently alter IEEE behavior.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/sim-full.c`
- **Purpose:** Defines simulated floating-point runtime state and exception raising helper.
- **Key symbols:** TLS vars `__sim_exceptions_thread`, `__sim_disabled_exceptions_thread` (default all masked), `__sim_round_mode_thread`; optional global compat vars/symbols; `__simulate_exceptions`.
- **Dependencies:** `soft-fp.h`, `soft-supp.h`, `signal.h`.
- **Integration role:** State backend used by nearly all no-FPU fenv and soft-fp operations.
- **Risk/study:** ABI transition TLS↔global handled here; wrong initialization defaults would globally change trap behavior.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/soft-supp.h`
- **Purpose:** Shared support declarations for complete soft-float mode.
- **Key symbols/config:** `fenv_union_t` (except SPE path), TLS externs, compat-global machinery (`SIM_GLOBAL_COMPAT`, `SIM_SET_GLOBAL`, `SIM_COMPAT_SYMBOL`), `__simulate_exceptions` prototype.
- **Dependencies:** Conditional on `__NO_FPRS__`/`_SOFT_FLOAT`; uses `shlib-compat.h`.
- **Integration role:** Contract header binding all per-function implementations to common state representation and compat policy.
- **Risk/study:** Central ABI toggle point; macro behavior changes affect every caller.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/sqrtdf2.c`
- **Purpose:** Soft-fp double-precision sqrt helper `__sqrtdf2` (compat window).
- **Key symbols:** Uses `FP_*` macro pipeline: init round mode, unpack, sqrt, pack, handle exceptions.
- **Dependencies:** `soft-fp.h`, `double.h`, `shlib-compat.h`.
- **Integration role:** Compiler runtime helper symbol for soft-float builds; exported as compat symbol for GLIBC_2.3.2..2.28.
- **Risk/study:** Gated by `SHLIB_COMPAT`; dropping/altering gate affects old binaries expecting helper symbol.

### `sources/base-system/glibc/sysdeps/powerpc/nofpu/sqrtsf2.c`
- **Purpose:** Soft-fp single-precision sqrt helper `__sqrtsf2` (compat window).
- **Key symbols:** Same `FP_*` flow as double variant, with `single.h` types/macros.
- **Dependencies:** `soft-fp.h`, `single.h`, `shlib-compat.h`.
- **Integration role:** Companion runtime helper for float sqrt in no-FPU targets.
- **Risk/study:** Same ABI/compat constraints as `sqrtdf2.c`; behavior tied to `sfp-machine.h` rounding/exception macros.

