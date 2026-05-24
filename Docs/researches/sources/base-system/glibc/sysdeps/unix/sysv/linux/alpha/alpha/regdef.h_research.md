# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/alpha/regdef.h

Source group: `group-003069-96a00620e24b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/alpha/ptrace.h`

- **Purpose**
  - Defines Alpha Linux ptrace register index layout constants, with a note that layout is “mostly for OSF/1 compatibility.”
- **Important symbols / configuration**
  - `REG_BASE = 0`
  - `NGP_REGS = 32` (general-purpose register count)
  - `NFP_REGS = 32` (floating-point register count)
  - Derived offsets:
    - `GPR_BASE = REG_BASE`
    - `FPR_BASE = GPR_BASE + NGP_REGS`
    - `PC = FPR_BASE + NFP_REGS`
    - `SPR_PS = PC + 1`
    - `NPTRC_REGS = SPR_PS + 1` (total ptrace-visible slots)
- **Dependencies**
  - Standalone macro header; no includes.
  - Consumers must agree on this exact register ordering when reading/writing ptrace register arrays.
- **Integration role**
  - Provides ABI-level numbering used by low-level debugging/tracing or signal/ucontext-related Alpha sysdeps code in glibc.
- **Risks**
  - Off-by-one/index misuse can corrupt register mapping.
  - Architecture-specific assumptions (Alpha + Linux + historical OSF/1 compatibility) make reuse elsewhere unsafe.
- **Study notes**
  - Treat as canonical index map, not just constants.
  - `NPTRC_REGS` is derived from sequence; changing counts shifts all later fields.

---

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/alpha/regdef.h`

- **Purpose**
  - Defines symbolic register aliases for Alpha assembly, aligned with calling convention roles.
- **Important symbols / configuration**
  - Return/value: `v0 = $0`
  - Caller-saved temps: `t0..t7 = $1..$8`, plus `t8..t11 = $22..$25`, `t12 = $27`
  - Callee-saved: `s0..s6 = $9..$15`, with `fp` aliased to `s6`
  - Args: `a0..a5 = $16..$21`
  - Control/special: `ra = $26`, `pv = t12`, `gp = $29`, `sp = $30`, `zero = $31`, `AT = $at`
- **Dependencies**
  - Pure macro alias header for assembly sources; no includes.
  - Implicit dependency on Alpha assembler register naming (`$0`, `$at`, etc.).
- **Integration role**
  - Improves readability and correctness of Alpha asm in glibc by encoding ABI register intent directly in names.
- **Risks**
  - Misunderstanding alias equivalence (`fp` is `s6`, `pv` is `t12`) can cause save/restore bugs.
  - Porting code across architectures can fail if these semantic names are assumed universal.
- **Study notes**
  - Use this as the calling-convention cheat sheet for Alpha asm review.
  - Distinguish caller-saved vs callee-saved groups before analyzing prologue/epilogue correctness.

