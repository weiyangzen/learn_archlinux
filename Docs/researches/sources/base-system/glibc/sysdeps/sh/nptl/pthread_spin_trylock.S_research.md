# Research: sources/base-system/glibc/sysdeps/sh/nptl/pthread_spin_trylock.S

Source group: `group-003021-36e5c1da12ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sh/nptl/pthread_spin_init.c`
- **Purpose:** Placeholder file documenting that SH `pthread_spin_init` has no separate body.
- **Important symbols/config:** None defined here; behavior is provided via aliasing to `pthread_spin_unlock` elsewhere.
- **Dependencies:** Relies on symbol version/alias setup in SH NPTL spin unlock implementation.
- **Integration role:** Keeps per-arch source layout complete while delegating implementation.
- **Risks:** Easy to miss that init semantics are tied to unlock (lock value set to `0`), so future changes must keep both compatible.
- **Study notes:** Cross-read with `pthread_spin_unlock.S` to see the actual exported `pthread_spin_init` symbol.

### `sources/base-system/glibc/sysdeps/sh/nptl/pthread_spin_lock.c`
- **Purpose:** Blocking spinlock acquire for SH in NPTL.
- **Important symbols/config:** `__pthread_spin_lock`; loop uses `tas.b @lock; movt val` until test-and-set succeeds; returns `0` on success; exported with `versioned_symbol(... GLIBC_2_34)` plus `compat_symbol` for old `libpthread` ABI.
- **Dependencies:** `pthreadP.h` (pthread internals), `shlib-compat.h` (symbol versioning/compat), SH `tas.b` instruction semantics and memory clobber.
- **Integration role:** Core low-level primitive behind `pthread_spin_lock` ABI on SH.
- **Risks:** Pure busy-wait can burn CPU under contention; correctness depends on hardware atomicity/ordering guarantees around `tas.b`.
- **Study notes:** Verify SH `tas.b`/`T`-bit behavior and memory model assumptions used by glibc for lock acquisition.

### `sources/base-system/glibc/sysdeps/sh/nptl/pthread_spin_trylock.S`
- **Purpose:** Non-blocking spinlock acquire attempt for SH.
- **Important symbols/config:** `__pthread_spin_trylock`; `tas.b @r4`; returns `0` on success, `EBUSY` on contention; GLIBC_2_34 versioned export and GLIBC_2_2 compat export.
- **Dependencies:** `<errno.h>` for `EBUSY`, `<shlib-compat.h>` for symbol plumbing, SH calling convention (`r4` arg, `r0` return).
- **Integration role:** Provides `pthread_spin_trylock` ABI entry point with old/new ABI compatibility.
- **Risks:** Return-path correctness is assembly-level; any calling convention mismatch would be catastrophic.
- **Study notes:** Compare branch flow (`bf/s`) with SH condition flag behavior after `tas.b`.

### `sources/base-system/glibc/sysdeps/sh/nptl/pthread_spin_unlock.S`
- **Purpose:** Spinlock release implementation; also reused for spinlock initialization.
- **Important symbols/config:** `__pthread_spin_unlock` stores `0` to `*lock` (`mov.l r0,@r4` after `mov #0,r0`); exports both `pthread_spin_unlock` and `pthread_spin_init` at GLIBC_2_34; compat exports for GLIBC_2_2.
- **Dependencies:** `<shlib-compat.h>`; SH register/call ABI.
- **Integration role:** Single implementation serves unlock and init, enforcing lock’s “unlocked == 0” representation.
- **Risks:** No explicit barrier visible here; ordering relies on architecture/libc expectations for this primitive.
- **Study notes:** Track where higher-level synchronization semantics (release ordering) are guaranteed for SH.

### `sources/base-system/glibc/sysdeps/sh/nptl/pthreaddef.h`
- **Purpose:** SH/NPTL architecture thread defaults and stack-related constants.
- **Important symbols/config:** `ARCH_STACK_DEFAULT_SIZE` = 2 MiB, `ARCH_MIN_GUARD_SIZE` = 0, `STACK_ALIGN` = 8, `MINIMAL_REST_STACK` = 2048, `CURRENT_STACK_FRAME` via `__builtin_frame_address(0)`.
- **Dependencies:** Consumed by NPTL stack/thread setup code; compiler builtin for frame address.
- **Integration role:** Defines per-arch policy knobs for thread creation and runtime assumptions.
- **Risks:** Guard size `0` removes automatic minimal guard at this layer; stack defaults may be tight for deep recursion/large TLS consumers.
- **Study notes:** Check how global/default pthread attributes may override these architecture defaults.

### `sources/base-system/glibc/sysdeps/sh/nptl/tcb-offsets.sym`
- **Purpose:** Generates constant offsets/sizes for assembler and debugger/runtime helpers.
- **Important symbols/config:** Offsets for `struct pthread` fields (`result`, `tid`, `cancelhandling`, etc.), mutex lock word, `pointer_guard`; `TLS_PRE_TCB_SIZE`.
- **Dependencies:** `<sysdep.h>`, `<tls.h>`, `<kernel-features.h>`; exact struct layouts from NPTL headers.
- **Integration role:** Bridge between C struct layouts and assembly code that must access fields by fixed offsets.
- **Risks:** Layout drift can break assembly silently if regeneration/use is inconsistent.
- **Study notes:** Treat as ABI-sensitive glue; changes in `struct pthread` require validating all offset consumers.

### `sources/base-system/glibc/sysdeps/sh/nptl/tls.h`
- **Purpose:** SH-specific TLS/TCB contract for NPTL, including thread pointer mechanics and per-thread guards.
- **Important symbols/config:**  
  - `tcbhead_t { dtv, pointer_guard }`  
  - `TLS_MULTIPLE_THREADS_IN_TCB 1`, `TLS_DTV_AT_TP 1`, `TLS_TCB_AT_TP 0`  
  - `TLS_PRE_TCB_SIZE sizeof(struct pthread)`  
  - Thread-pointer ops via SH `gbr` register (`TLS_INIT_TP`, `THREAD_SELF`, `THREAD_DTV`, `INSTALL_NEW_DTV`)  
  - Pointer-guard getters/setters/copy macros  
  - gscope flag macros with atomic/futex coordination.
- **Dependencies:** Dynamic loader TLS pieces (`dl-dtv.h`, `dl-sysdep.h`), NPTL descriptor (`nptl/descr.h`), atomics/futex low-level helpers, `tcb-access.h`, generated `tcb-offsets.h` for assembler.
- **Integration role:** Central architecture binding for TLS access patterns across libc, loader, threading runtime, and debugger interface (`DB_THREAD_SELF`).
- **Risks:** Heavy macro/inline-asm surface is fragile; any mismatch in `gbr` conventions or struct placement breaks thread-local access and security hardening (`pointer_guard`).
- **Study notes:** Key mental model: on SH, `gbr` points to TCB head; `THREAD_SELF` computes descriptor as `gbr - 1 struct pthread`. This is foundational for debugging and ABI reasoning.

