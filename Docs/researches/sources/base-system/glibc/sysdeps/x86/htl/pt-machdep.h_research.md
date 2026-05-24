# Research: sources/base-system/glibc/sysdeps/x86/htl/pt-machdep.h

Source group: `group-003224-5f490832546c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/x86/htl/pt-machdep.h`

**Purpose**
Defines x86-specific machine-dependent pthread context data for HTL internals in glibc.

**Important symbols / configuration**
- `struct pthread_mcontext`
  - `void *pc;` program counter/instruction pointer snapshot.
  - `void *sp;` stack pointer snapshot.
- Include guard: `_PT_MACHDEP_H`.

**Dependencies**
- No direct includes.
- Relies on C pointer semantics and architecture-specific meaning of `pc`/`sp`.
- Consumed by HTL pthread internals under `sysdeps/x86`.

**Integration role**
- Acts as a low-level ABI-like internal contract for thread context storage on x86.
- Likely used in context switch, startup, or cancellation/signal-adjacent pthread paths where execution state must be saved/restored.

**Risks / constraints**
- Very minimal structure: only `pc` and `sp`; any code assuming more register state must handle it elsewhere.
- Pointer-size sensitivity across x86 variants (32-bit vs 64-bit) is implicit.
- Internal layout changes could break coupled assembly/C code paths if not synchronized.

**Study notes**
- Compare with corresponding `pt-machdep.h` in other architectures to see what state differs.
- Trace references to `pthread_mcontext` in HTL to identify where `pc`/`sp` are captured/restored.
- Verify whether additional register preservation is delegated to separate machine-dependent routines.

