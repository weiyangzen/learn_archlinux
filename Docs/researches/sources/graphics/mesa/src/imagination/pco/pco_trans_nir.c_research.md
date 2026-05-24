# Research: sources/graphics/mesa/src/imagination/pco/pco_trans_nir.c

Source group: `group-021438-bb8e63782a5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [pco_trans_nir.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/imagination/pco/pco_trans_nir.c)

- **Purpose**
  - Core NIR-to-PCO lowering layer: translates NIR instructions, control-flow nodes, and functions into PCO IR (`pco_shader`/`pco_func`/`pco_block`/`pco_instr`).
  - Handles stage-specific lowering paths (VS/FS/CS), including IO, interpolation, memory, texture/sampler state, atomics, and special hardware intrinsics.

- **Important symbols/configuration**
  - `trans_ctx`: translation state (`stage`, builder, current function, control-flow flag, `ftz32b`, `olchk`, type bitsets).
  - Type propagation via `float_types`/`int_types` + `pco_ref_nir_*_t()` influences `pco_ref.dtype`.
  - Vector machinery: `split_dest_comps()`, `pco_vec_info`, `pco_trans_nir_vec()`, `try_collate_vec_srcs()` to preserve/rebuild vector semantics over scalarized ops.
  - Entry point: `pco_trans_nir()` sets per-shader options (`ftz32b`, FS `olchk`) and translates each NIR function.
  - Heavy intrinsic switch in `trans_intr()` and ALU switch in `trans_alu()` are the semantic center.

- **Dependencies**
  - NIR IR metadata/helpers (`nir_intrinsic_*`, `nir_op_infos`, `nir_gather_types`, CFG lists).
  - PCO builder/IR APIs (`pco_builder`, `pco_*` instruction constructors, ref constructors, CF node constructors).
  - Rogue/Imagination HW defs/constants (`PCO_SR_*`, coefficient sizes, descriptor layout assumptions).
  - Mesa util infra (`bitset`, `list`, `ralloc`, format helpers).

- **Integration role**
  - Front-end bridge from generic NIR to target-specific PCO IR before later legalization/grouping/scheduling passes.
  - Encodes ABI/resource-layout assumptions from `shader->data` into explicit register/address operations.

- **Risks / limitations**
  - Many `assert`/`UNREACHABLE` paths: unsupported patterns fail hard in debug and imply strict prerequisite lowering.
  - Frequent 32-bit-only assumptions; multiple TODOs for 8/16/f16, dynamic offsets, and broader format/feature coverage.
  - Correctness depends on precomputed `shader->data` ranges/strides and descriptor metadata; mismatch would silently misaddress memory in release.
  - Complex vector split/collation bookkeeping may be fragile across transformations if parent-instr discovery assumptions change.

- **Study notes**
  - Read top-down in this order: `pco_trans_nir()` → `trans_func()`/`trans_cf_nodes()` → `trans_block()` → `trans_instr()` → `trans_intr()`/`trans_alu()`.
  - Cross-check every intrinsic/op path with expected earlier NIR lowering passes (anything marked “should have been lowered” is a contract boundary).
  - Pair with PCO op definitions and `pco_data` layout structures to understand register class/range semantics.

---

### FILE: [pco_validate.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/imagination/pco/pco_validate.c)

- **Purpose**
  - Debug-only shader IR validator (`#ifndef NDEBUG`) that enforces structural and mapping invariants at different pipeline stages.

- **Important symbols/configuration**
  - `val_state`: rich validation cursor (function/CF node/igrp/instr/ref context) used for precise failure diagnostics.
  - `pco_assert` / `PCO_ASSERT`: central assertion/reporting path; prints failing ref location, node/instr context, full shader dump, then aborts.
  - Validation passes:
    - `pco_validate_ssa()`: SSA def-before-use and single-definition checks.
    - `pco_validate_src_maps()`: post-legalize source-map constraints on ungrouped instructions.
    - `pco_validate_ref_maps()`: grouped-IR IO map legality against per-op `grp_{src,dest}_maps`.
  - `ref_is_in_map()`: map matcher for allowed ref categories (IO lanes, preds, imm, drc, temp/coeff regs).

- **Dependencies**
  - PCO iteration macros over shader/func/instr/igrp.
  - `pco_op_info` mapping metadata and `ref_src_map_valid()` logic from core internals.
  - Debug print helpers (`pco_print_ref`, `pco_print_instr`, `pco_print_igrp`, `pco_print_shader`).

- **Integration role**
  - Guardrail invoked by `pco_validate_shader(shader, when)` during compilation pipeline.
  - Mode-sensitive behavior:
    - Ungrouped: SSA + source map checks.
    - Grouped: requires `is_legalized`, then validates grouped mapping constraints.

- **Risks / limitations**
  - Disabled in release builds, so invariant violations may escape non-debug runs.
  - Validation coverage is focused on SSA and ref-map legality; does not prove broader semantic correctness.
  - Abort-on-failure is strong for debugging but unsuitable for graceful error handling.

- **Study notes**
  - Treat this file as executable documentation for IR contracts between passes.
  - When adding new ops/ref forms, update `pco_op_info` maps and `ref_is_in_map()` support together to avoid false failures.
  - Useful triage path: failure message → printed cursor context → full shader dump printed at abort.

