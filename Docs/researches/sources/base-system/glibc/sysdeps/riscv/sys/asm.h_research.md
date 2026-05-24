# Research: sources/base-system/glibc/sysdeps/riscv/sys/asm.h

Source group: `group-003001-802e06b7e2c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/riscv/sys/asm.h`

### Purpose
RISC-V glibc assembly support header defining portability macros for hand-written asm across RV32/RV64 and floating-point ABI variants. It standardizes register-size-dependent opcodes, function prologue/epilogue directives, and stack alignment conventions.

### Important symbols / configuration
- Integer width selection via `__riscv_xlen`:
  - `64` -> `PTRLOG=3`, `SZREG=8`, `REG_S=sd`, `REG_L=ld`
  - `32` -> `PTRLOG=2`, `SZREG=4`, `REG_S=sw`, `REG_L=lw`
  - Other values hard-fail with `#error`.
- FP ABI gating:
  - If not soft-float (`!__riscv_float_abi_soft`) and `__riscv_float_abi_double`:
    - `FREG_L=fld`, `FREG_S=fsd`, `SZFREG=8`
  - Otherwise hard-fail with `#error unsupported FLEN`.
- Function declaration helpers:
  - `LEAF(symbol)`: emits `.globl`, `.align 2`, `.type ... @function`, label, and `cfi_startproc`.
  - `END(function)`: emits `cfi_endproc` and ELF size metadata.
- Stack alignment:
  - `ALMASK ~15` (16-byte alignment mask).

### Dependencies
- Toolchain predefined macros: `__riscv_xlen`, `__riscv_float_abi_soft`, `__riscv_float_abi_double`.
- Assembler/ELF directives and CFI support (`.type`, `.size`, `cfi_startproc`, `cfi_endproc`).
- Expected inclusion by RISC-V glibc asm sources under `sysdeps/riscv`.

### Integration role
Acts as a foundational macro layer for RISC-V asm files in glibc, reducing per-file ABI branching and ensuring consistent symbol metadata and unwind info. It is part of the portability contract between glibc asm and the RISC-V ABI/toolchain configuration.

### Risks / caveats
- Only supports `__riscv_xlen` 32/64 and non-soft-float only when double-float ABI is enabled; unsupported configurations fail at compile time.
- `LEAF` macro name suggests leaf-only usage, but misuse in non-leaf routines could hide missing frame/save logic in callers if developers rely on the name semantically.
- Uses `.align 2` unconditionally; correctness depends on expected instruction alignment policy in target codegen context.

### Study notes
- This file is small but high-leverage: understanding these macros is prerequisite for reading most RISC-V glibc asm.
- Key audit points in downstream asm: whether stack adjustment respects `ALMASK`, and whether `REG_L/REG_S` abstractions are used consistently for RV32/RV64 portability.

