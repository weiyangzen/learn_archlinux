# Research: sources/base-system/glibc/sysdeps/unix/sh/sysdep.h

Source group: `group-003056-33c49ed701f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sh/sysdep.S`

### Purpose
Implements SH-architecture assembly routine `__syscall_error`, the common slow path used when a syscall wrapper detects kernel error return. It normalizes error code (optionally), stores it to `errno`, and returns `-1` as libc API contract.

### Important symbols / configuration
- `ENTRY(__syscall_error)` / `END(__syscall_error)`: glibc asm symbol wrappers.
- `EWOULDBLOCK_sys` vs `EAGAIN` block:
  - If system kernel uses a distinct `EWOULDBLOCK_sys`, maps it to `EAGAIN` to preserve glibc invariant `EWOULDBLOCK == EAGAIN`.
- Build-time feature branches:
  - `SHARED` (shared libc / PIC) vs non-shared.
  - `_LIBC_REENTRANT` (thread-safe errno via `__errno_location`) vs direct global `errno`.
- `.L3` target differs by mode:
  - non-reentrant: `errno` (or `errno@GOT` in shared PIC).
  - reentrant: `__errno_location` (or `__errno_location@PLT` in shared PIC).
- Uses CFI directives (`cfi_adjust_cfa_offset`, `cfi_rel_offset`, `cfi_restore`) for unwind/debug correctness.

### Dependencies
- Includes `<sysdep.h>` for asm helper macros and ABI glue.
- Includes `<errno.h>` for errno constants/symbol naming.
- Relies on SH calling convention/register usage (`r0` carries errno input, returns `-1` in `r0`; saves/restores `pr`, `r12`, stack via `r15`).
- In shared mode, depends on GOT/PLT relocation model (`_GLOBAL_OFFSET_TABLE_`, `@GOT`, `@PLT`).

### Integration role
This is architecture-specific plumbing under glibc syscall stubs: wrappers jump/branch here on kernel error, so it centralizes errno publication semantics and keeps wrapper code size smaller and behavior consistent across syscalls.

### Risks / fragility
- Subtle ABI break risk if register save/restore or stack frame/CFI sequence is changed incorrectly.
- Wrong branch configuration (`SHARED`, `_LIBC_REENTRANT`) could corrupt errno handling (global vs TLS-like accessor path).
- PIC math around GOT base (`mova`/`add` with label `0:`) is architecture/toolchain-sensitive.
- Error translation block must stay aligned with kernel errno numbering assumptions.

### Study notes
- Read alongside SH syscall wrapper macros that invoke `__syscall_error` to confirm control flow and `r0` contract.
- Verify how `_LIBC_REENTRANT` is defined in SH glibc builds (threaded vs non-threaded libc variants).
- Compare with other arch `__syscall_error` implementations for shared invariants vs SH-specific PIC mechanics.

---

## FILE: `sources/base-system/glibc/sysdeps/unix/sh/sysdep.h`

### Purpose
SH Unix-layer sysdep header that composes generic Unix syscall-dep definitions with SH-specific ones and provides tiny assembler conveniences.

### Important symbols / configuration
- Includes:
  - `<sysdeps/unix/sysdep.h>` (generic Unix sysdep layer)
  - `<sysdeps/sh/sysdep.h>` (SH arch-specific layer)
- Under `__ASSEMBLER__`:
  - `#define ret rts ; nop`: canonical SH return sequence (delay slot nop).
  - `#define MOVE(x,y) mov x , y`: normalized move macro with SH operand order.

### Dependencies
- Depends on include-layer ordering between generic Unix and SH arch sysdep headers.
- Consumed by SH assembly sources (such as `sysdep.S`) expecting these macros.

### Integration role
Acts as a thin glue layer for SH Unix assembly/syscall sources, ensuring consistent macro vocabulary and return/move idioms across files.

### Risks / fragility
- Macro changes here have wide blast radius across SH asm sources.
- `ret` macro encodes architectural delay-slot behavior; altering it can introduce hard-to-debug control-flow bugs.
- Include-order assumptions may affect macro redefinitions or ABI helper availability.

### Study notes
- Track where `ret`/`MOVE` are actually used in SH asm to assess practical impact.
- Cross-check with `sysdeps/sh/sysdep.h` for additional calling-convention and syscall macro definitions that this header exposes transitively.

