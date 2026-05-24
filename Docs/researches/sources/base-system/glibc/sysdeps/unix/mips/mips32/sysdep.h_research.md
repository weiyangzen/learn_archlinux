# Research: sources/base-system/glibc/sysdeps/unix/mips/mips32/sysdep.h

Source group: `group-003053-3a6fafce9bf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/mips/mips32/sysdep.h`

**Purpose**
- Defines the MIPS32-specific `PSEUDO(name, syscall_name, args)` macro used to generate glibc syscall wrapper assembly.
- Encapsulates syscall setup, invocation, and error-path transfer to `__syscall_error`.

**Important symbols / configuration**
- `#include <sysdeps/unix/mips/sysdep.h>`: pulls shared MIPS syscall macro infrastructure (`ENTRY`, `L(...)`, `SYS_ify`, likely CFI/ABI helpers).
- `#ifdef __PIC__` split:
  - **PIC path**: loads `__syscall_error` address with `la t9,__syscall_error`, jumps via `jr t9`, and uses `.cpload t9` in function body.
  - **non-PIC path**: direct `j __syscall_error` with `nop` delay slot.
- Core syscall sequence:
  - `li v0, SYS_ify(syscall_name)`
  - `syscall`
  - `bne a3, zero, 99b` (branch to error trampoline if kernel reports error via `a3 != 0`).
- Assembler/control directives:
  - `.set nomips16`, `.set noreorder`/`.set reorder`, `.align 2`, `cfi_startproc`/`cfi_endproc`.
- Local labels:
  - `99:` error trampoline target (backward branch `99b`).
  - `L(syse1):` post-syscall continuation label.

**Dependencies**
- MIPS Linux syscall ABI convention (return/error signaling through registers, here notably `a3` and `v0`).
- Symbol `__syscall_error` must exist and implement errno-setting + failure return semantics.
- Macro/tooling definitions from parent MIPS sysdep headers and assembler/CFI support.

**Integration role**
- This header is a low-level template used by many syscall stubs on MIPS32; it standardizes how wrappers enter, perform syscall, and route errors.
- Ensures PIC-safe and non-PIC-safe code generation variants without duplicating per-syscall assembly.

**Risks / edge concerns**
- Commented debug hazard is real: backward jump to shared trampoline can look like control flow “jumping into previous function” in debuggers.
- ABI-coupled behavior (`a3` error flag) is architecture-specific; misuse across ABI variants would break error handling.
- Sensitive to assembler reordering/delay-slot behavior; incorrect directive changes could introduce subtle control-flow bugs.

**Study notes**
- Trace macro expansion at one concrete syscall stub to confirm exact prologue/epilogue and unwind info.
- Compare with non-MIPS `PSEUDO` patterns to see where error signaling differs (e.g., carry/negative return vs explicit flag register).
- Verify how `L(syse1)` is consumed by companion macros (`PSEUDO_END`, return/error helpers) in the included MIPS sysdep stack.

