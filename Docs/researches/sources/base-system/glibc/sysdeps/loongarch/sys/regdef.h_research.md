# Research: sources/base-system/glibc/sysdeps/loongarch/sys/regdef.h

Source group: `group-002770-541ade2a73f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/loongarch/sys/asm.h`

- **Purpose**
  - LoongArch assembly support header for glibc: normalizes instruction mnemonics and sizes across 32-bit/64-bit GPR/FPR variants, and provides function-entry/exit assembler macros.

- **Important symbols / configuration**
  - Word-size selection via `__loongarch_grlen`:
    - `SZREG`, `REG_L`, `REG_S`, `SRLI`, `SLLI`, `ADDI`, `ADD`, `SUB`, `LI`, `BSTRINS`.
    - Hard error if not `32` or `64`.
  - FP-size selection via `__loongarch_frlen`:
    - `SZFREG`, `FREG_L`, `FREG_S`.
  - Vector size constants: `SZVREG=16`, `SZXREG=32`.
  - Function prologue helpers:
    - `LEAF_IMPL`, `LEAF`, `ENTRY`, `LEAF_NO_ALIGN`, `ENTRY_NO_ALIGN`.
    - Emit `.text`, `.globl`, `.align`, `.type`, label, and `cfi_startproc`.
  - Function epilogue helper:
    - `END(function)` emits `cfi_endproc` and ELF `.size`.
  - Stack alignment mask: `ALMASK ~15` (16-byte alignment policy).

- **Dependencies**
  - Includes `sys/regdef.h` (register aliases) and `sysdeps/generic/sysdep.h` (generic sysdep/cfi infra).
  - Relies on assembler understanding LoongArch mnemonics and CFI directives.

- **Integration role**
  - Core include for LoongArch glibc `.S` files, ensuring ABI-consistent prologues/epilogues and instruction selection independent of XLEN/FLEN.

- **Risks / gotchas**
  - Macros assume compile-time `__loongarch_grlen`/`__loongarch_frlen` are correct; mismatch breaks ABI/codegen.
  - `ENTRY` currently aliases `LEAF`; non-leaf functions must still manage stack/register saves manually.
  - Alignment defaults (`.align 3`) may be insufficient/overkill depending on hot-path tuning.

- **Study notes**
  - Track how `LEAF/END` are used in real glibc LoongArch sysdep assembly to understand calling convention discipline.
  - Verify vector constants (`SZVREG`, `SZXREG`) against LASX/LSX usage in adjacent files.

---

## `sources/base-system/glibc/sysdeps/loongarch/sys/ifunc.h`

- **Purpose**
  - Defines LoongArch IFUNC resolver argument payload used for runtime implementation dispatch.

- **Important symbols / configuration**
  - `struct __ifunc_arg_t`:
    - `_size`: structure size for forward-compatible extension.
    - `_hwcap`: hardware capability bits used by resolver logic.
  - Typedef: `typedef struct __ifunc_arg_t __ifunc_arg_t;`.

- **Dependencies**
  - No includes; uses `unsigned long` and depends on ABI width.
  - Consumed by IFUNC resolver code in LoongArch glibc paths.

- **Integration role**
  - Interface contract between dynamic loader/runtime and resolver functions for CPU-feature-based symbol selection.

- **Risks / gotchas**
  - `unsigned long` width differs across ABIs; resolvers must treat layout per target ABI.
  - Extension-safe design depends on `_size` checks; callers/resolvers that ignore `_size` risk future incompatibility.

- **Study notes**
  - Compare with other arch `sys/ifunc.h` variants to map common vs arch-specific hwcap semantics.
  - Inspect resolver call sites to confirm `_size` validation patterns.

---

## `sources/base-system/glibc/sysdeps/loongarch/sys/regdef.h`

- **Purpose**
  - Canonical register alias map for LoongArch assembly in glibc (GPR, FPR, condition/control, vector/ext-vector registers).

- **Important symbols / configuration**
  - GPR aliases (`zero`, `ra`, `sp`, `a0..a7`, `t0..t8`, `s0..s8`, `fp`, etc.) to `$rN`.
  - FPR aliases (`fa*`, `fv*`, `ft*`, `fs*`) to `$fN`.
  - FP condition/control aliases (`fcc0..fcc7`, `fcsr0`).
  - Vector aliases (`vr0..vr31`) and extended vector aliases (`xr0..xr31`).

- **Dependencies**
  - Standalone macro header; consumed by assembly sources (often via `sys/asm.h` include chain).

- **Integration role**
  - Improves readability/portability of LoongArch asm by replacing raw register numbers with ABI role names.

- **Risks / gotchas**
  - Duplicate definition present: `xr7` appears twice; benign in many preprocessors but indicates header hygiene issue.
  - Alias choices encode ABI assumptions; misuse (e.g., treating caller-saved as callee-saved) can introduce subtle bugs.
  - Macros are purely textual; naming collisions are possible if included in unexpected contexts.

- **Study notes**
  - Cross-check alias set against LoongArch psABI docs to confirm caller/callee-save expectations.
  - Review representative glibc LoongArch assembly to see actual preservation conventions for `s*`, `fs*`, and vector regs.

