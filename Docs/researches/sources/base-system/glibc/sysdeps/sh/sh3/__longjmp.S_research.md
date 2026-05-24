# Research: sources/base-system/glibc/sysdeps/sh/sh3/__longjmp.S

Source group: `group-003022-9e6efdd51d3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/sh/sh3/__longjmp.S`

**Purpose**
Implements `__longjmp` for SH3: restores a saved execution context from `jmp_buf` and resumes execution as if returning from `setjmp`.

**Important symbols / configuration**
- `ENTRY (__longjmp)` / `END (__longjmp)`: glibc asm entry/exit macros.
- Includes:
  - `<bits/setjmp.h>` with `_SETJMP_H` + `_ASM` to access jmp layout definitions in asm context.
  - `<pointer_guard.h>` for pointer mangling support.
- Return value rule:
  - Loads `val` from `r5` into `r0`.
  - If `val == 0`, forces `r0 = 1` (required `longjmp` semantics).
- Security/config branches:
  - `#ifdef PTR_DEMANGLE`: demangles saved `r14`, `r15` (SP), and `pr` before restore.
  - `#ifdef CHECK_SP`: optional stack pointer validation before committing SP restore.
- Restored machine state includes `r8-r13`, `r14`, `r15`, `pr`, `gbr`.

**Dependencies**
- Tight ABI/layout coupling with SH `jmp_buf` field order (must match producer in `setjmp.S` and definitions in setjmp headers/offsets).
- Macro behavior from `pointer_guard.h` and potential `CHECK_SP` implementation.
- SH calling convention and special registers (`pr`, `gbr`).

**Integration role**
Core non-local jump restore path used by `setjmp`/`longjmp` family. This is the consumer of contexts produced by `__sigsetjmp` in the sibling file.

**Risks**
- Any mismatch in save/restore order or `JB_*` layout corrupts control flow.
- Incorrect pointer demangling guard state would restore bogus `pr`/SP/frame pointer.
- `CHECK_SP` policy differences can affect hardening vs compatibility.

**Study notes**
- Verify exact `jmp_buf` slot mapping in SH `bits/setjmp.h`/offset headers.
- Compare with SH variants (other sub-arches) to confirm consistent hardening patterns.
- Confirm how pointer guard key (`r1` usage) is provisioned on this path.

---

## FILE: `sources/base-system/glibc/sysdeps/sh/sh3/setjmp.S`

**Purpose**
Implements `__sigsetjmp` for SH3: saves callee-preserved state and either returns directly (rtld) or tail-calls `__sigjmp_save` to optionally save signal mask.

**Important symbols / configuration**
- `ENTRY (__sigsetjmp)` / `END (__sigsetjmp)` and `hidden_def (__sigsetjmp)`.
- Includes:
  - `<jmpbuf-offsets.h>` and `JB_SIZE` for buffer sizing/layout.
  - `<pointer_guard.h>` for optional pointer mangling.
- Save sequence:
  - Computes end-of-buffer position with `add #(JB_SIZE - 4 * 5), r4`, then stores backward with pre-decrement.
  - Saves `gbr`, `pr`, `r15`, `r14`, `r13..r8`.
- `#ifdef PTR_MANGLE`:
  - Mangling applied to `pr`, `r15`, `r14` before storing.
  - Uses `r1` as scratch/key helper, then clears `r1`.
- `#if IS_IN (rtld)`:
  - Returns `0` directly; dynamic loader path does not save signal mask.
- Non-rtld path:
  - Tail call to `__sigjmp_save`.
  - `#ifdef SHARED`: GOT/PLT-style indirection via `__sigjmp_save@GOT`.
  - Static: direct absolute symbol load/jump.

**Dependencies**
- Must align with `__longjmp.S` restore order and demangle expectations.
- Relies on `__sigjmp_save` ABI-compatible signature (“same args” comment).
- Uses glibc link model conditionals (`SHARED`, `IS_IN(rtld)`).

**Integration role**
Producer side of `jmp_buf` state capture; hands off to common signal-mask-saving helper outside rtld, forming the architecture-specific front end for POSIX/C setjmp semantics.

**Risks**
- Buffer arithmetic (`JB_SIZE` and pre-decrement stores) is brittle if offsets change.
- Divergence between mangled and unmangled layouts would break `__longjmp`.
- rtld special-case means behavior differs by build context; easy to overlook in tests.

**Study notes**
- Cross-check `jmpbuf-offsets.h` generated values and slot order against comments/docs.
- Inspect `__sigjmp_save` implementation for signal-mask semantics and tail-call assumptions.
- Validate SHARED relocation path correctness in ld.so/static test matrices.

