## Chunk Notes: `sources/virtualization-containers/qemu/target/arm/tcg/translate-a64.c` (chunk-e068d2e962a3-00002-of-00002)

### Purpose
This chunk implements a large mid/late portion of AArch64 TCG translation logic:
- Integer register ops (bit-manip, logic, add/sub, multiply, ADC/SBC, conditional compare/select).
- Pointer authentication and branch-target related checks.
- Scalar/vector FP and SIMD conversion/misc ops (including fp16, bf16, FRINT*, FCVT*, reciprocal estimate families).
- Translator lifecycle hooks (`init_disas_context`, `translate_insn`, `tb_stop`) and TB control flow.

### Important Symbols / Configuration
- Translation entry wiring:
  - `aarch64_translator_ops`, `aarch64_translate_code()`
- TB/decoder lifecycle:
  - `aarch64_tr_init_disas_context()`
  - `aarch64_tr_insn_start()`
  - `aarch64_tr_translate_insn()`
  - `aarch64_tr_tb_stop()`
- Feature-gated decode/translation macros:
  - `TRANS(...)`, `TRANS_FEAT(...)`
  - frequent gating via `dc_isar_feature(...)`
- Security/arch state gates:
  - `s->pauth_active` (PAC/AUT/XPAC behavior)
  - `s->bt`, `s->btype`, `btype_destination_ok(...)` (BTI/guarded target checks)
  - `s->fpcr_ah`, `s->fpcr_nep` (FP mode behavior)
  - `s->ss_active`, `s->pstate_ss` (single-step control)
- Helper abstractions heavily reused:
  - `do_fp1_scalar*`, `do_fp1_vector`, `do_fcvt_*`, `do_gvec_op2_*`
  - `do_logic_reg`, `do_addsub_*`, `do_muladd`, `do_adc_sbc`

### Dependencies
- TCG IR emission APIs: `tcg_gen_*`, temps, gvec helpers.
- ARM decode/feature infra: `DisasContext`, `arg_*` decode structs, `dc_isar_feature`.
- Runtime helper calls: many `gen_helper_*` for precise FP/NEON/PAUTH/exception behavior.
- Register access helpers: `cpu_reg*`, `read_fp_*`, `write_fp_*`, `read_vec_element`, `write_vec_element`.
- Exception/control helpers: `gen_exception_insn`, `gen_swstep_exception`, `gen_helper_wfi/wfe/yield`, `emit_delayed_exceptions`.

### Integration Role
This is the core “decode to TCG IR” bridge for AArch64 in QEMU:
- Maps decoded instructions to translation handlers.
- Applies architectural feature checks and trap behavior early.
- Manages per-TB state/limits (MMU index, EL, endian flags, PAUTH/BTI flags, SME/SVE/FP state).
- Finalizes TB exits/jumps/exception paths according to `DISAS_*` outcome.

### Risks / Edge Cases
- Feature-conditional correctness: wrong `dc_isar_feature` gating can mis-expose instructions.
- 32/64-bit lane semantics: frequent explicit zero/sign extension; mistakes cause architectural mismatches.
- FP status selection (`FPST_A64`, `FPST_A64_F16`, AH-specific status) is subtle and mode-dependent.
- BTI and guarded-page branch-target logic is security-sensitive and priority-ordered against other exceptions.
- Single-step state machine in `translate_insn`/`tb_stop` has high-priority exception behavior; regressions can break debugging semantics.
- Many helper-based ops imply correctness depends on helper contracts, not only translator code.

### Study Notes
- Read this chunk in layers:
  1. `TRANS/TRANS_FEAT` patterns to understand decode-to-handler mapping.
  2. Shared helper families (`do_fp1_*`, `do_fcvt_*`, `do_gvec_*`) to avoid per-instruction repetition.
  3. TB lifecycle (`init` → `translate_insn` → `tb_stop`) to understand control/exception flow.
- For verification, focus on:
  - feature-on/off behavior,
  - 32-bit result zeroing,
  - FP mode toggles (`AH`, rounding mode restore),
  - first-insn BTI checks and `btype` reset behavior.
