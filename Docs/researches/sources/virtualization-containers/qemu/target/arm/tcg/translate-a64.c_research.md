# Research: sources/virtualization-containers/qemu/target/arm/tcg/translate-a64.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/target/arm/tcg/translate-a64.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/arm/tcg/translate-a64.c/chunk-e068d2e962a3-00001-of-00002_research.md` |
| 2 | 262144-332694 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/arm/tcg/translate-a64.c/chunk-e068d2e962a3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e068d2e962a3-00001-of-00002`

## `translate-a64.c` (chunk `e068d2e962a3` bytes 0–262144)

**Purpose**
- Core AArch64-to-TCG translation logic for QEMU’s ARM target.
- Defines instruction translators (`trans_*`) plus shared lowering helpers for control flow, memory, atomics, FP/SIMD, system registers, and exception/syndrome generation.
- This chunk is the first half of the file and ends mid-function (`trans_PACGA`), so coverage is partial.

**Important symbols / configuration**
- Global TCG state: `cpu_X[32]`, `cpu_pc`, `cpu_gcspr[4]`, `cpu_exclusive_high`.
- Init path: `a64_translate_init()` maps `CPUARMState` fields to TCG globals.
- Decoder glue: `#include "decode-sme-fa64.c.inc"` and `#include "decode-a64.c.inc"`.
- Feature gating is pervasive via `dc_isar_feature(...)` (examples: `aa64_lse`, `aa64_mte`, `aa64_pauth`, `aa64_sve`, `aa64_sme`, `aa64_gcs`, crypto features).
- Build/runtime mode switches:
  - `CONFIG_USER_ONLY` affects TBI/MTE address cleaning behavior.
  - TB flags (`CF_PCREL`, `CF_PARALLEL`) affect PC updates, barriers/yield behavior, helper paths.
- Heavy use of `TRANS(...)` / `TRANS_FEAT(...)` macros to bind decode args to translator handlers.

**Dependencies**
- Translator and exec framework: `exec/translator.h`, `translate.h`, `translate-a64.h`.
- TCG IR API: `tcg/tcg-op.h`.
- ARM helpers and state contracts: `helper-a64.h`, `helper-sme.h`, `helper-sve.h`, `cpregs.h`.
- Generated helper calls (`gen_helper_*`) for architectural corner cases (MTE checks, system register access checks, pauth, FP math, crypto ops, etc.).

**Integration role**
- Sits between decoder output and TCG IR emission, using `DisasContext` as the central policy/state carrier.
- Emits control-flow exits (`DISAS_*`), updates PC/hflags, and sets syndromes for deferred exception accuracy.
- Bridges architectural features (MTE/TBI/PAuth/GCS/SVE/SME/LSE/RCpc/etc.) into concrete memory ops and helper calls.

**Risks / correctness-sensitive areas**
- Explicit semantic compromises documented in code:
  - Exclusive monitor model is approximate (`gen_store_exclusive` FIXME: tracked range/size mismatch vs architecture).
  - `SB` speculation barrier mapped to memory barrier + TB break (not a true speculation barrier opcode).
  - SP alignment checks intentionally stubbed (`gen_check_sp_alignment` no-op for performance).
- Very high complexity in feature interactions (NV/NV2 redirection, VHE redirection, FP/SVE/SME trap priorities, MTE tag-check paths), making regressions easy.
- Mixed inline TCG and helper-based semantics require careful consistency across endianness, alignment, and syndrome paths.

**Study notes**
- Best mental model is by subsystem:
  - Control flow + BTI/PAuth/GCS (`trans_B*`, `trans_RET*`, `set_btype_*`, GCS record helpers).
  - Memory path stack: address formation → TBI/MTE clean/check → memop finalize/alignment → load/store helpers.
  - System registers: `handle_sys()` is a major hub (permissions, traps, redirection, IO/TB-exit policy).
  - FP/SIMD: scalar/vector helper tables (`FPScalar`, gvec wrappers) plus `fp_access_check*`.
- Track where architectural state is materialized:
  - `gen_a64_update_pc`, `gen_rebuild_hflags`, `disas_set_insn_syndrome`, `s->base.is_jmp`.
- Continue in chunk 2 for remaining translators and file-level stop/dispatch plumbing.

### Chunk 2: `chunk-e068d2e962a3-00002-of-00002`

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
