# Research: sources/base-system/glibc/sysdeps/mach/x86/thread_state.h

Source group: `group-002811-e30566e4042a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mach/x86/machine-lock.h`

**Purpose**
- Defines x86 Mach-side spinlock type and core operations for glibc internals (`__spin_lock_t`, try-lock, unlock, locked-check).
- Provides extern declarations plus optional `_LIBC` extern-inline implementations for fast paths.

**Important symbols / configuration**
- `typedef volatile int __spin_lock_t;`
- `__SPIN_LOCK_INITIALIZER` is `0` (unlocked state).
- `_EXTERN_INLINE` fallback to `__extern_inline`.
- Inline ops enabled only when both `__USE_EXTERN_INLINES` and `_LIBC` are defined.
- `__spin_unlock`: `xchgl` stores `0` atomically.
- `__spin_try_lock`: `xchgl` stores `1`, returns true when previous value was `0`.
- `__spin_lock_locked`: plain `*lock != 0`.

**Dependencies**
- Compiler support for GCC-style inline asm and x86 `xchgl`.
- Macro environment from glibc build (`_LIBC`, inline policy).

**Integration role**
- Low-level synchronization primitive used by Mach/x86 glibc internals where pthread mutexes are too heavy or unavailable.
- Contract is minimal and architecture-specific; higher layers build waiting/spin policy around this.

**Risks / caveats**
- Busy-wait lock model can burn CPU under contention.
- Correctness depends on x86 memory semantics plus `"memory"` clobber usage.
- `volatile int` is not a full C11 atomic abstraction; portability and tooling assumptions are narrower.
- `__spin_lock_locked` is only a snapshot and racy for decision-making without external protocol.

**Study notes**
- Compare with non-x86 or non-Mach lock headers to see how memory ordering/atomic instructions differ.
- Track where fallback non-inline definitions live to understand link-time behavior.

---

## `sources/base-system/glibc/sysdeps/mach/x86/sysdep.h`

**Purpose**
- Bridges generic Mach sysdep layer with x86-specific calling/return mechanics, especially trampoline-based return for thread/context transitions.

**Important symbols / configuration**
- Includes `dl-sysdep.h` (RTLD-private errno/sysinfo knobs) and `tls.h`.
- `LOSE` macro: `asm volatile ("hlt")` hard-stop for unrecoverable paths.
- `STACK_GROWTH_DOWN` declares stack direction.
- Declares `return_to_trampoline(intptr_t *sp, void *pc, intptr_t retval) __noreturn__`.
- `RETURN_TO` aliases to `return_to_trampoline`.
- `RETURN_TO_TRAMPOLINE()` macro emits global asm label with ABI-specific register/stack reshuffle:
  - x86_64: `%rdx -> %rax`, `%rdi -> %rsp`, `jmp *%rsi`
  - i386: load retval/pc/sp from stack slots, then jump.
- Includes ISA-specific Unix sysdep headers:
  - `sysdeps/unix/x86_64/sysdep.h` or `sysdeps/unix/i386/sysdep.h`.

**Dependencies**
- Mach generic layer: `sysdeps/mach/sysdep.h`.
- x86 assembler syntax and SysV ABI register conventions.
- Dynamic loader/TLS setup headers.

**Integration role**
- Central ABI glue for Mach/x86 in glibc: makes low-level control transfer consistent across C and asm boundaries.
- Ensures machine-independent Mach code can invoke machine-specific return path safely.

**Risks / caveats**
- Trampoline asm is ABI-fragile; wrong register assumptions break control flow immediately.
- Label emission via macro can create ODR/duplicate-symbol hazards if used inconsistently across units.
- `hlt` in `LOSE` is intentionally fatal; misuse in non-fatal paths would hard hang/kill execution context.

**Study notes**
- Follow call sites of `RETURN_TO` and where `RETURN_TO_TRAMPOLINE()` is instantiated to confirm single-definition strategy.
- Cross-check with Hurd/Mach context-switch and signal return paths for full control-transfer lifecycle.

---

## `sources/base-system/glibc/sysdeps/mach/x86/thread_state.h`

**Purpose**
- Provides x86 Mach thread-state mapping/macros used by machine-independent glibc code to create/fix/setup thread contexts.

**Important symbols / configuration**
- Flavor constants bind to Mach kernel thread state APIs:
  - `MACHINE_NEW_THREAD_STATE_FLAVOR = i386_THREAD_STATE`
  - `MACHINE_THREAD_STATE_FLAVOR = i386_REGS_SEGS_STATE`
  - `MACHINE_THREAD_STATE_COUNT = i386_THREAD_STATE_COUNT`
- `machine_thread_state` typedef alias to `i386_thread_state`.
- Register field aliases:
  - x86_64: `PC=rip`, `SP=ursp`, `SYSRETURN=rax`
  - i386: `PC=eip`, `SP=uesp`, `SYSRETURN=eax`
- `MACHINE_THREAD_STATE_FIX_NEW(ts)` populates segment selectors from current CPU state:
  - x86_64: sets `cs`
  - i386: sets `cs/ds/es/fs/gs`
- `struct machine_thread_all_state` aggregates `basic` + `fpu` with a flavor bitmask.
- x86_64-only `MACHINE_THREAD_STATE_SETUP_CALL(...)` aligns stack and sets entry PC, using `PTR_ALIGN_DOWN_8_16`.

**Dependencies**
- Mach headers: `<mach/machine/thread_status.h>`.
- Pointer alignment helpers: `<libc-pointer-arith.h>`.
- Final generic inclusion: `<sysdeps/mach/thread_state.h>`.

**Integration role**
- Adapter layer between glibc thread creation/runtime code and Mach kernel thread-state structures.
- Encodes ABI-required stack alignment and selector initialization so new threads enter functions correctly.

**Risks / caveats**
- Segment-register assumptions are architecture/mode specific; mismatches can cause immediate faults.
- Stack alignment logic is subtle; off-by-8/16 errors can break ABI compliance (especially x86_64 call entry).
- `set` bitmask in `machine_thread_all_state` relies on consistent flavor numbering semantics.

**Study notes**
- Validate how `MACHINE_THREAD_STATE_SETUP_CALL` is consumed in thread bootstrap code.
- Compare with other arch Mach `thread_state.h` files to isolate what is truly x86-specific vs shared policy.

