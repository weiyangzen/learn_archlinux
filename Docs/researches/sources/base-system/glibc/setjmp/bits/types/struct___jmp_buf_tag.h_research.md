# Research: sources/base-system/glibc/setjmp/bits/types/struct___jmp_buf_tag.h

Source group: `group-002578-0dd2a6391367`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/setjmp/bits/types/struct___jmp_buf_tag.h`

### Purpose
Defines the internal glibc structure `struct __jmp_buf_tag`, which backs `jmp_buf`/`sigjmp_buf` state for non-local jumps (`setjmp`/`longjmp`, `sigsetjmp`/`siglongjmp`).

### Important Symbols / Configuration
- Include guard: `__jmp_buf_tag_defined`.
- Includes:
  - `<bits/setjmp.h>` for machine-specific `__jmp_buf`.
  - `<bits/types/__sigset_t.h>` for `__sigset_t`.
- Struct fields (ABI-critical order):
  1. `__jmp_buf __jmpbuf` — saved execution context.
  2. `int __mask_was_saved` — whether signal mask was captured.
  3. `__sigset_t __saved_mask` — saved signal mask for signal-aware jumps.
- Explicit contract comment: machine-dependent `__sigsetjmp` assumes first two members are exactly positioned; no reordering/prepending allowed.

### Dependencies
- Architecture-specific definition of `__jmp_buf` from `<bits/setjmp.h>`.
- Signal set type from `<bits/types/__sigset_t.h>`.
- Used by setjmp/sigsetjmp implementations in arch-specific and generic glibc code.

### Integration Role
This header is a type-layout bridge between:
- generic libc APIs (`setjmp`, `sigsetjmp`, `longjmp`, `siglongjmp`),
- arch-specific context-save/restore code.
It preserves a stable internal memory layout required by low-level assembly/C routines.

### Risks
- Any field reorder/insert-before-`__mask_was_saved` breaks ABI and can corrupt control flow restoration.
- Mismatch between arch `__jmp_buf` expectations and this struct layout can cause undefined behavior at runtime.
- Subtle bugs if signal-mask semantics (`__mask_was_saved`) are mishandled.

### Study Notes
- Treat this as ABI-sensitive infrastructure, not a normal refactor target.
- Cross-check with arch `bits/setjmp.h` and `__sigsetjmp` implementations when auditing behavior.
- Focus review on binary layout assumptions and signal mask save/restore paths.

