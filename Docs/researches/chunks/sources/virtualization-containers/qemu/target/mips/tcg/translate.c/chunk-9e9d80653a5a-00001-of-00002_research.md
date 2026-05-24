## `sources/virtualization-containers/qemu/target/mips/tcg/translate.c` (chunk `00001/00002`)

### Purpose
Core MIPS TCG translator logic: decodes instruction encodings and emits TCG IR for integer/FPU/memory/branch/CP0 operations, including many ISA/ASE variants (MIPS32/64, R6, DSP, EVA, Loongson/MMI).

### Important Symbols and Configuration
- Opcode/mask tables are heavily enum+macro driven (`OPC_*`, `MASK_*`) for major/minor decode trees (`SPECIAL`, `REGIMM`, `CP0/2/3`, `SPECIAL2/3`, PC-relative, DSP, Loongson, MMI).
- Global TCG state handles architectural registers:
  - `cpu_gpr[32]`, `cpu_gpr_hi[32]` (128-bit GPR high halves),
  - `cpu_HI[]`, `cpu_LO[]`, `cpu_PC`, `cpu_dspctrl`, `cpu_lladdr`, `cpu_llval`,
  - FPU state `fpu_f64[]`, `fpu_fcr0`, `fpu_fcr31`.
- Feature/privilege gating is centralized in checks:
  - `check_cp0_enabled`, `check_cp1_enabled`, `check_cp1_registers`, `check_dsp*`, `check_insn`, `check_mips_64`, `check_eva`, etc.
- User-only/system-only split:
  - `STUB_HELPER` for unreachable helpers in user-mode.
  - Different LL/SC load paths (`OP_LD_ATOMIC`) and exception handling behavior.
- State sync helpers:
  - `save_cpu_state`, `restore_cpu_state`, `generate_exception*`, branch-state via `hflags`/`btarget`.

### Dependencies
- QEMU translator/TCG stack: `translate.h`, `internal.h`, `exec/helper-proto.h`, `exec/translation-block.h`, `exec/target_page.h`.
- Auto-generated helper metadata: `exec/helper-info.c.inc`.
- Runtime CPU model/state: `CPUMIPSState`, `DisasContext`, `hflags`, CP0 config fields.
- Helper callouts for complex semantics (FPU compares, DSP/Loongson ops, CP0 accessors, unaligned stores/loads).

### Integration Role
- This file is the decode+IR emission frontend for MIPS target execution in QEMU TCG.
- It bridges instruction words to:
  - fast inline TCG ops for common ALU/logic/shift/load/store paths,
  - helper calls for privileged, complex, or ASE-specific semantics.
- It also controls TB termination behavior (`DISAS_STOP`, `DISAS_EXIT`, `DISAS_NORETURN`) when architectural side effects require immediate re-evaluation.

### Risks / Sharp Edges
- Extremely large switch/mask decode surface: high regression risk when adding opcodes.
- Subtle control-flow correctness around delay slots (`MIPS_HFLAG_B*`, `BDS16/BDS32`, branch-likely skip behavior).
- CP0 path complexity: many feature guards + partially unimplemented selectors; behavior differs by ISA revision (e.g., unimplemented `mfc0` value differs for R6 vs pre-R6).
- User/system mode divergence can hide bugs if only one mode is tested.
- LL/SC and memory ordering semantics depend on correct `mem_idx`, `MO_*` flags, and `cpu_lladdr/llval` bookkeeping.
- Frequent 32/64-bit sign/zero extension paths (`ext32s`, `ext32u`) are easy to get wrong.
- Chunk ends mid-function (`gen_dmtc0`), so full CP0 write coverage is incomplete in this view.

### Study Notes
- Read this in layers:
  1. Register/memory primitives (`gen_load/store_gpr`, addr helpers, unaligned load/store helpers).
  2. Core ALU/branch generators (`gen_arith*`, `gen_logic*`, `gen_compute_branch`).
  3. Feature gates and exception flow.
  4. CP0 read/write dispatch (`gen_mfc0/mtc0/dmfc0/dmtc0`) and where translation must stop/exit.
- Track `ctx->hflags`, `ctx->insn_flags`, and CP0 config bits together; most decode legality depends on their combination.
- For Loongson/DSP/MMI areas, expect helper-heavy behavior and verify with targeted tests rather than only static inspection.
