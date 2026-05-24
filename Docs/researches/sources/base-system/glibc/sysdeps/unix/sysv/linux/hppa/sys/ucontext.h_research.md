# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/sys/ucontext.h

Source group: `group-003093-8ca0c9de0d1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/sys/cachectl.h`

- **Purpose**
  - HPPA-specific glibc public header for cache control/flush interface on Linux.
  - Exposes userspace API and pulls kernel op-bit definitions.

- **Important symbols / configuration**
  - Include guard: `_SYS_CACHECTL_H`.
  - Includes `<features.h>` for feature-test macro handling.
  - Includes `<asm/cachectl.h>` to import kernel-defined cache operation flags.
  - Under `__USE_MISC`, declares:
    - `int cacheflush(void *__addr, const int __nbytes, const int __op) __THROW;`

- **Dependencies**
  - glibc feature macro system (`__USE_MISC`, `__BEGIN_DECLS`, `__END_DECLS`).
  - Linux HPPA kernel UAPI header `<asm/cachectl.h>`.

- **Integration role**
  - Thin ABI bridge: glibc exposes `cacheflush` signature while op constants come from kernel headers.
  - C++ compatibility handled by `__BEGIN_DECLS`/`__END_DECLS`.

- **Risks / caveats**
  - API visibility gated by `__USE_MISC`; builds without misc extensions will not see `cacheflush`.
  - Behavior and valid `__op` values depend on kernel header contract.

- **Study notes**
  - Trace where `cacheflush` is implemented/resolved in glibc/syscall layer.
  - Check HPPA kernel `asm/cachectl.h` for concrete op-bit semantics.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/sys/ucontext.h`

- **Purpose**
  - HPPA Linux definition of user context structures (`mcontext_t`, `ucontext_t`) for signal/context APIs.
  - Header explicitly warns interface is “messed up” and may require breaking fixes.

- **Important symbols / configuration**
  - Include guard: `_SYS_UCONTEXT_H`.
  - Includes `<features.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`.
  - Name-mangling macro:
    - `__ctx(fld)` => `fld` under `__USE_MISC`, else `__##fld`.
  - Under `__USE_MISC`:
    - `typedef unsigned long int greg_t;`
    - `#define NGREG 80`, `#define NFPREG 32`
    - `gregset_t` with arrays: `g_regs[32]`, `sr_regs[8]`, `cr_regs[24]`, `g_pad[16]`
    - `fpregset_t` with `double fp_dregs[32]`
  - Always defined:
    - `mcontext_t` fields for flags, general/fp regs, instruction space/offset queues, SAR.
    - `ucontext_t` fields: flags, link, stack, machine context, signal mask.

- **Dependencies**
  - glibc feature-test macros (`__USE_MISC` affects exposed field names/types).
  - POSIX-like stack/signal type definitions via glibc bits headers.

- **Integration role**
  - Core architecture-specific ABI struct layout used by signal handling, context save/restore, and low-level debugging/unwinding interfaces.
  - Field naming compatibility mode supports legacy/misc vs stricter namespace style.

- **Risks / caveats**
  - Commented instability warning indicates potential future ABI/interface cleanup risk.
  - Conditional field naming (`sc_flags` vs `__sc_flags`, etc.) can break source compatibility if feature macros differ across translation units.
  - Register layout is architecture-fixed; any mismatch with kernel/signal frame expectations is high risk.

- **Study notes**
  - Compare with HPPA kernel signal frame/ucontext definitions for exact ABI alignment.
  - Audit consumers for assumptions about field names under different feature-test macro settings.
  - Track where `NGREG`/`NFPREG` are consumed to validate consistency with struct layout.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/sys/user.h`

- **Purpose**
  - Placeholder header kept for compatibility; explicitly states it is not needed but GDB may include it.

- **Important symbols / configuration**
  - No declarations, macros, or types.

- **Dependencies**
  - None in-file.

- **Integration role**
  - Prevents include failures in tooling/debugger workflows expecting `<sys/user.h>` to exist.

- **Risks / caveats**
  - Consumers expecting actual `sys/user.h` definitions will get nothing; this is compatibility-by-presence only.

- **Study notes**
  - Identify whether any in-tree or external HPPA tooling relies on real contents versus mere header existence.

