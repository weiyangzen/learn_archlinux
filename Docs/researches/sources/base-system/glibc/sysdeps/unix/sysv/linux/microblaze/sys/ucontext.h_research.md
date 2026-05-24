# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/sys/ucontext.h

Source group: `group-003113-60bab9d23433`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/sys/ucontext.h`

**Purpose**
Defines MicroBlaze Linux `ucontext_t`/`mcontext_t` ABI-facing structures for user-level context/state capture (used by signal delivery and context-switch APIs like `getcontext`-family where available).

**Important symbols / configuration**
- `__ctx(fld)` macro:
  - Expands to `fld` under `__USE_MISC`.
  - Expands to `__fld` otherwise.
  - Controls public vs internal field naming while preserving layout.
- `mcontext_t`:
  - `regs` sub-struct with `r0..r31`, plus `pc`, `msr`, `ear`, `esr`, `fsr`, `pt_mode`.
  - `oldmask` field (legacy signal-mask related state).
- `ucontext_t`:
  - `uc_flags`, `uc_link`, `uc_stack`, `uc_mcontext`, `uc_sigmask`.

**Dependencies**
- `<features.h>` for feature-test macro behavior (`__USE_MISC`).
- `<bits/types/sigset_t.h>` and `<bits/types/stack_t.h>` for portable type definitions.

**Integration role**
Architecture-specific glibc header under `sysdeps/.../microblaze`; it must match kernel/user ABI expectations for context frames and signal context interoperability.

**Risks**
- Field order/layout is ABI-critical; any change can break signal handling, unwinding, debuggers, or binary compatibility.
- `unsigned long`/`int` sizing assumptions are architecture-bound; cross-arch reuse is unsafe.
- Dual naming via `__ctx` can confuse code that assumes one spelling of members.

**Study notes**
- Compare with MicroBlaze kernel signal context definitions to validate exact register/frame mapping.
- Trace where `ucontext_t` is consumed in glibc signal trampoline paths for this arch.
- Verify whether `pt_mode` and `oldmask` are still actively used or retained for compatibility only.

---

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/sys/user.h`

**Purpose**
Provides MicroBlaze `sys/user.h` register/process structures primarily for debugger tooling (explicitly documented as “for GDB and GDB only”).

**Important symbols / configuration**
- `struct user_regs_struct`:
  - Core register snapshot: `gpr[32]`, `pc`, `msr`, `ear`, `esr`, `fsr`, `btr`, `pvr[12]`.
- `struct user_fpregs_struct`:
  - Floating-point related fields (`cwd`, `swd`, etc., `st_space[20]`), likely compatibility-shaped.
- `struct user`:
  - Aggregates regs, fp validity/state, segment sizes, code/stack starts, signal, pointers to reg sets, process name, debug registers, etc.

**Dependencies**
- No local includes; relies on fundamental C types and consumers including this in proper libc/kernel-debug contexts.

**Integration role**
Compatibility/debug interface for ptrace/core-dump style tooling; not intended as a general application API. Acts as a contract surface for debugger expectations on MicroBlaze.

**Risks**
- Misuse outside debugger/tooling code can create fragile, non-portable behavior.
- Pointer fields inside `struct user` (`u_ar0`, `u_fpstate`) are context-sensitive and unsafe to interpret blindly across processes/core files.
- Layout drift vs kernel/debugger expectations can break register inspection.

**Study notes**
- Validate correspondence with GDB target descriptions and kernel ptrace register sets for MicroBlaze.
- Check whether all fields are still consumed by modern GDB or retained for historical ABI compatibility.
- Treat as low-level ABI metadata, not stable high-level programming interface.

