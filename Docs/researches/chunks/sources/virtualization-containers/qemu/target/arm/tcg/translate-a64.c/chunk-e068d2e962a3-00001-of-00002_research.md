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
