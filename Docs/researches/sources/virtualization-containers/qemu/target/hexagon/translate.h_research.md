# Research: sources/virtualization-containers/qemu/target/hexagon/translate.h

Source group: `group-036700-234a3b2287c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/hexagon/translate.c`

**Purpose**
- Implements Hexagon TCG translation pipeline in QEMU: packet fetch/decode, per-instruction TCG emission, packet-level commit semantics, branching/exception TB termination, and translator op hooks.
- Enforces Hexagon packet semantics (predication, multi-store ordering, HVX/scalar interaction, loop/endloop behavior) before final architectural state commit.

**Important symbols / configuration**
- Global TCG bindings to CPU state: `hex_gpr[]`, `hex_pred[]`, `hex_store_*[]`, `hex_vstore_*[]`, `hex_llsc_*`, `hex_slot_cancelled`, `hex_new_value_usr`.
- Analyzer dispatch: `opcode_analyze[XX_LAST_OPCODE]` populated from generated opcode table.
- Packet lifecycle core:
  - `decode_and_translate_packet()`
  - `gen_start_packet()`
  - per-insn `gen_insn()`
  - `gen_commit_packet()`
- Commit gating: `need_commit()` (short-circuit flag, exception-capable pkt, RAW/HVX overlap, immutability masks).
- TB control flow: `gen_end_tb()`, `gen_goto_tb()`, `gen_exception_*()`, translator ops (`hexagon_tr_ops`).
- Store/HVX handling:
  - scalar store replay/probing (`process_store()`, `process_store_log()`)
  - `dczeroa` handling
  - HVX probe/commit helpers (`gen_helper_probe_*`, `gen_helper_commit_hvx_stores`).

**Dependencies**
- QEMU translator/TCG core: `exec/translator.h`, `tcg/tcg-op*.h`, `translator_loop`, `translator_use_goto_tb`.
- Hexagon target internals: `cpu.h`, `internal.h`, `insn.h`, `decode.h`, `attribs.h`, generated analysis/opcode files.
- Runtime helpers via `exec/helper-*` and `helper-info.c.inc` (`raise_exception`, store probe/commit helpers, HVX helpers).

**Integration role**
- This is the central glue between decode metadata and emitted TCG for Hexagon target.
- Coordinates generated per-op behavior with packet-global correctness rules (atomic-like delayed commit model).
- Feeds execution counters (`HEX_REG_QEMU_*_CNT`) and controls TB chaining/page-boundary splitting.

**Risks / correctness hotspots**
- Implicit predicate-read mapping looks suspicious: `mark_implicit_pred_reads()` maps P2 using `A_IMPLICIT_READS_P3` (likely typo or intentional aliasing); worth verifying against ISA attributes generation.
- Correctness depends heavily on generated metadata (`analyze_*`, opcode attributes). Drift between generated tables and helper semantics can silently break commit ordering.
- Store probe/commit paths are complex (predicated slot cancel bits, mixed scalar+HVX masks, slot1-before-slot0 ordering); regression-prone.
- Tight-loop fast path (`J2_endloop0` + direct chaining) mutates loop counter in TB epilogue; subtle interaction with SA0 writes already guarded, but fragile.
- `need_commit` short-circuit optimization is performance-sensitive and correctness-critical if any read/write logging is incomplete.

**Study notes**
- Read in this order: `decode_and_translate_packet` -> `gen_start_packet` -> `gen_commit_packet` -> `gen_end_tb`.
- Cross-check helper contracts in `helper.h`/helper impls for probe/commit semantics.
- Compare logging APIs in `translate.h` with analyzer-generated code to verify RAW/HVX overlap detection coverage.
- Validate packet/page-boundary logic (`read_packet_words`, `pkt_crosses_page`) when debugging TB split anomalies.

---

## FILE: `sources/virtualization-containers/qemu/target/hexagon/translate.h`

**Purpose**
- Defines Hexagon `DisasContext` and inline logging utilities used during analysis/codegen to track writes/reads, predication, HVX hazards, and commit requirements.
- Declares shared translator globals and helper interfaces used by generated instruction emitters.

**Important symbols / configuration**
- `DisasContext` fields:
  - packet/decode state: `pkt`, `insn`, `next_PC`, `mem_idx`
  - counters: `num_packets`, `num_insns`, `num_hvx_insns`
  - scalar/predicate logs + bitmaps: `reg_log`, `preg_log`, `regs_written`, `pregs_written`, `predicated_regs`
  - HVX/Q logging and hazard tracking: `vreg_log`, `qreg_log`, `*_written`, `*_read`, `has_hvx_overlap`
  - commit/control: `pre_commit`, `need_commit`, `branch_cond`, `branch_dest`, `is_tight_loop`, `short_circuit`, `read_after_write`
- Inline log APIs: `ctx_log_reg_*`, `ctx_log_pred_*`, `ctx_log_vreg_*`, `ctx_log_qreg_*`, `ctx_start_hvx_insn`.
- VReg temp/future alloc helpers: `ctx_future_vreg_off`, `ctx_tmp_vreg_off`.
- Packed probe argument fields:
  - `PROBE_PKT_SCALAR_STORE_S0`
  - `PROBE_PKT_SCALAR_HVX_STORES`

**Dependencies**
- QEMU core bitmap/log/translator/TCG headers.
- Hexagon type/macros from `cpu.h`, `insn.h`, `internal.h` (register counts, enums, `FIELD` macros, write-type enums).

**Integration role**
- Acts as contract between generated instruction semantics and `translate.c` packet orchestration.
- Logging inlines are the primary source of dependency/hazard information used by `need_commit()` and commit-path preloads.
- Exposes extern TCG globals so per-instruction generators can emit loads/stores to shared architectural state slots.

**Risks / correctness hotspots**
- Many invariants rely on analyzers calling the right logging function (`*_read` vs `*_read_new`, helper-aware flags).
- `ctx_log_qreg_write` does not deduplicate log entries; if repeated writes can occur, commit loop may redundantly copy (likely harmless but worth validating assumptions).
- Assertions in `*_read_new` functions enforce strict packet ordering assumptions; missing analyzer markings can crash translation instead of graceful fallback.
- Gather-store special-case in `ctx_log_vreg_read_new` is subtle and tightly coupled to packet slot metadata.

**Study notes**
- Treat this header as the semantic bookkeeping layer for packet commit optimization.
- When debugging wrong-code issues, inspect whether a register/vector path is marked via these log helpers before checking commit code.
- Pair with generated analyzer code to confirm every implicit/explicit operand path is logged consistently.

