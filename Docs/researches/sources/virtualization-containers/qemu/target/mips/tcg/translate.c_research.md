# Research: sources/virtualization-containers/qemu/target/mips/tcg/translate.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/target/mips/tcg/translate.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/mips/tcg/translate.c/chunk-9e9d80653a5a-00001-of-00002_research.md` |
| 2 | 262144-497963 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/mips/tcg/translate.c/chunk-9e9d80653a5a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9e9d80653a5a-00001-of-00002`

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

### Chunk 2: `chunk-9e9d80653a5a-00002-of-00002`

## `sources/virtualization-containers/qemu/target/mips/tcg/translate.c` (chunk `9e9d80653a5a-00002-of-00002`)

- **Purpose:** This chunk covers the core of MIPS TCG instruction translation for privileged ops, FPU/COP paths, branch machinery, DSP ASE decode/dispatch, and TB lifecycle glue (`decode_opc*`, `mips_tr_*`, `mips_tcg_init`, `mips_restore_state_to_opc`).
- **Key symbols and control points:**
  - `gen_cp0`, `gen_mftr`, `gen_mttr`: CP0 and MT/MVP register transfer translation, with many ISA/feature guards and helper dispatch.
  - `gen_cp1`, `gen_farith`, `gen_flt3_ldst`, `gen_flt3_arith`: COP1/COP3 data movement and FP arithmetic decode-to-helper lowering.
  - `gen_compute_branch1*`, `gen_compute_compact_branch`, `gen_branch`, `clear_branch_hflags`: delayed/forbidden-slot semantics and branch finalization via `MIPS_HFLAG_*`.
  - `decode_opc_special*`, `decode_opc_legacy`, `decode_opc`: layered decode path (vendor extensions, ASEs, R6, legacy fallback).
  - DSP handlers: `gen_mipsdsp_*` families map dense opcode subspaces to helper calls with `check_dsp` / `check_dsp_r2`.
  - Translator lifecycle: `mips_tr_init_disas_context`, `mips_tr_translate_insn`, `mips_tr_tb_stop`; global TCG state setup in `mips_tcg_init`.
- **Important configuration/feature gating:**
  - Heavy use of `ctx->insn_flags` (`ISA_MIPS_R6`, `ISA_MIPS_R2`, `INSN_R5900`, ASE flags) and CP0 config bits (`CP0_Config*`).
  - Mode/state flags (`MIPS_HFLAG_BMASK`, `M16`, `FBNSLOT`, `CP0`, `DM`, etc.) drive legality and control flow.
  - User/system-mode splits (`CONFIG_USER_ONLY`) change legality checks and behavior (e.g., `RDHWR`, semihosting/UHI, CP0 handling).
  - 32/64-bit bifurcation via `TARGET_MIPS64` and runtime `check_mips_64`.
- **Dependencies:**
  - TCG IR primitives (`tcg_gen_*`, `tcg_temp_new*`, labels, TB exits/jumps).
  - Helper layer (`gen_helper_*`) for architectural semantics.
  - Included decoders: `mips16e_translate.c.inc`, `micromips_translate.c.inc`, `nanomips_translate.c.inc`.
  - CPU/env structures (`CPUMIPSState`, `DisasContext`, TB flags).
- **Integration role in emulator pipeline:**
  - This is the translation engine from guest instruction words to TCG ops.
  - It enforces ISA legality, privilege checks, and exception behavior while preserving MIPS delay-slot/branch semantics.
  - It determines TB boundaries/exits for interrupts, mode transitions, and page-crossing behavior.
- **Risks / correctness hotspots:**
  - High complexity in overlapping opcode spaces (legacy vs R6 vs vendor/DSP/EVA) can cause decode regressions.
  - Branch/delay-slot state (`hflags`, `bcond`, `btarget`) is fragile; incorrect clearing or TB exit choice can mis-execute control flow.
  - Many instructions are intentionally unimplemented or treated as NOP/logged (`cp0_unimplemented`, some perf/trace paths), risking guest compatibility gaps.
  - Frequent helper-based side effects require precise `DISAS_STOP` vs `DISAS_EXIT` selection for interrupt/flag correctness.
  - Mixed endian/alignment/memop masks (`MO_*`, `default_tcg_memop_mask`, EVA paths) are sensitive for load/store correctness.
- **Study notes:**
  - Trace one full instruction path: fetch in `mips_tr_translate_insn` -> `decode_opc` -> specific `gen_*` -> TB stop handling.
  - Build a map of `MIPS_HFLAG_*` transitions; this is central to understanding delayed branches and compact branch behavior.
  - For CP0/CP1 paths, separate “decode legality” from “semantic helper execution” to reduce cognitive load.
  - Treat this as a partial view: helper implementations and many symbol definitions are outside this chunk, so semantic details should be cross-checked there.
