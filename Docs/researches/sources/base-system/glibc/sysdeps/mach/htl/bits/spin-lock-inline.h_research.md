# Research: sources/base-system/glibc/sysdeps/mach/htl/bits/spin-lock-inline.h

Source group: `group-002786-f4540d2dc2a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/mach/htl/bits/spin-lock-inline.h`

### Purpose
Defines inline implementations of internal pthread spinlock entry points for the Mach/HTL glibc path (`__pthread_spin_*`), mapping them onto lower-level `__spin_*` primitives from `lock-intern.h`.

### Important Symbols / Configuration
- Include guard: `_BITS_SPIN_LOCK_INLINE_H`.
- Inline gating:
  - Enabled only when `__USE_EXTERN_INLINES` or `_FORCE_INLINES` is set.
- Error mapping:
  - If `__EBUSY` is not predefined, it includes `<errno.h>` and maps `__EBUSY` to `EBUSY`.
- Inline macro:
  - `__PT_SPIN_INLINE` defaults to `__extern_inline` unless already defined.
- Exported inline functions:
  - `__pthread_spin_destroy` → no-op, returns `0`.
  - `__pthread_spin_init` → sets `*lock = __PTHREAD_SPIN_LOCK_INITIALIZER`, returns `0`.
  - `__pthread_spin_trylock` → `0` on success, `__EBUSY` on failure.
  - `__pthread_spin_lock` → solid lock path via `__spin_lock_solid`, returns `0`.
  - `__pthread_spin_wait` → waits via `__spin_lock`, returns `0`.
  - `__pthread_spin_unlock` → unlocks via `__spin_unlock`, returns `0`.

### Dependencies
- `<features.h>` for feature/inlining controls.
- `<bits/types/__pthread_spinlock_t.h>` for `__pthread_spinlock_t`.
- `<lock-intern.h>` for:
  - `__spin_lock_t`
  - `__spin_try_lock`, `__spin_lock_solid`, `__spin_lock`, `__spin_unlock`
  - `__PTHREAD_SPIN_LOCK_INITIALIZER`
- Optional `<errno.h>` for `EBUSY`.

### Integration Role
This header is the thin ABI-facing adapter layer between pthread spin APIs (internal symbol names) and HTL/Mach lock internals. It keeps call overhead low through extern inlines and centralizes return-code conventions (`0` vs `EBUSY`).

### Risks / Caveats
- `destroy` is unconditional no-op: correctness depends on spinlock type requiring no teardown.
- `init` ignores `pshared` argument, so process-shared semantics are either unsupported or handled elsewhere.
- Uses casts between `__pthread_spinlock_t*` and `__spin_lock_t*`; layout compatibility is assumed and must remain stable.
- Inlining depends on build macros; behavior/visibility can differ across translation units if macro settings are inconsistent.
- Final `#endif` comment text references `bits/types/__pthread_spinlock_t.h`, which does not match this file’s guard name (comment-only inconsistency).

### Study Notes
- Compare with non-HTL or non-Mach glibc `spin-lock-inline.h` variants to see semantic differences (especially `pshared` handling and lock/wait behavior).
- Trace `lock-intern.h` to understand memory ordering and fairness properties behind `solid` vs regular lock paths.
- Verify where non-inline out-of-line definitions live when inline gating macros are not set.

