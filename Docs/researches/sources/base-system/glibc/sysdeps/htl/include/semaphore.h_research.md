# Research: sources/base-system/glibc/sysdeps/htl/include/semaphore.h

Source group: `group-002705-3dd448af59c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/htl/include/pthread.h`

**Purpose**
- HTL-specific overlay on top of the generic `pthread.h` via `#include_next`.
- Adds internal build-time behavior for spinlock APIs and defines `ARCH_MIN_GUARD_SIZE`.

**Important symbols / configuration**
- `ARCH_MIN_GUARD_SIZE 0`: architecture/threading-layer minimum guard size override.
- Conditional inline wrappers for spinlock functions:
  - `pthread_spin_destroy/init/lock/trylock/unlock`
  - Each forwards to internal `__pthread_spin_*`.
- Gating macros:
  - `_ISOMAC` (exclude internals for strict/public header builds)
  - `__USE_EXTERN_INLINES && _LIBC`
  - `!IS_IN (libsupport)` (avoid this path in `libsupport` build context)

**Dependencies**
- `#include_next <pthread.h>` (base declarations/types)
- `<bits/spin-lock-inline.h>` for inline spinlock support machinery
- Internal libc symbols: `__pthread_spin_*`

**Integration role**
- This file is a sysdeps-layer specialization for HTL that optimizes/controls how pthread spin APIs are exposed/implemented inside glibc builds.
- Keeps public API names while routing to libc-internal entry points.

**Risks / gotchas**
- Macro-gated behavior means different translation units may see different inline/non-inline forms.
- Incorrect `IS_IN(...)` or `_ISOMAC` context can cause missing prototypes/inlines or duplicate symbol issues.
- Guard-size override (`0`) may matter for stack-protection assumptions in HTL-specific thread setup.

**Study notes**
- Trace where `__pthread_spin_*` are defined in HTL sysdeps to confirm lock semantics and cancellation behavior.
- Compare with non-HTL sysdeps `pthread.h` overlays to understand why guard size is explicitly zero here.

---

## `sources/base-system/glibc/sysdeps/htl/include/semaphore.h`

**Purpose**
- HTL sysdeps overlay for `semaphore.h` adding internal semaphore entry points and hidden-prototype declarations.

**Important symbols / configuration**
- `__sem_post` declared as `__typeof(sem_post)` for exact signature matching.
- Internal wait variants:
  - `__sem_clockwait(sem_t*, clockid_t, const struct timespec*)`
  - `__sem_timedwait(sem_t*, const struct timespec*)`
  - `__sem_trywait(sem_t*)`
- `libc_hidden_proto(...)` applied to each internal symbol for internal visibility/PLT-avoidance behavior.
- Wrapped in `#ifndef _ISOMAC` (internal-only exposure).

**Dependencies**
- `#include_next <semaphore.h>` for standard types/APIs (`sem_t`, `clockid_t`, `timespec`, `sem_post`).
- glibc internal macro `libc_hidden_proto`.

**Integration role**
- Bridges public semaphore API layer and libc-internal implementations in HTL builds.
- Supports internal call paths that need hidden/internal symbols rather than public exported ones.

**Risks / gotchas**
- Signature drift risk is mitigated for `__sem_post` via `__typeof`, but other declarations must stay manually consistent.
- Hidden-prototype misuse can create link/visibility issues across libc objects.
- `_ISOMAC` boundary is important; leaking internals into public-header contexts would be a layering violation.

**Study notes**
- Follow implementations of `__sem_clockwait`/`__sem_timedwait` in HTL sysdeps to understand timeout clock handling differences.
- Check call sites using hidden symbols to see where internal vs public semaphore entry points are intentionally separated.

