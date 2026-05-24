# Research: sources/graphics/mesa/src/imagination/pco/pco_builder_ops.h.py

Source group: `group-021435-dd52fc12d4a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imagination/pco/meson.build`
- **Purpose:** Build definition for the PCO (PowerVR compiler) subcomponent in Mesa.
- **Important symbols/config:** `libpowervr_compiler_files`, `pco_pygen_dep_files`, multiple `custom_target()` generators (`pco_builder_ops.h`, `pco_common.h`, `pco_info.c`, `pco_isa.h`, `pco_map.h`, `pco_ops.h`), `pco_nir_algebraic.c` generation, and final `static_library('powervr_compiler', ...)`.
- **Dependencies:** Python codegen (`prog_python`), NIR algebraic generator (`dir_compiler_nir`, `nir_algebraic_depends`), Mesa utility deps (`idep_mesautil`, `idep_nir`), generated-dependency exports via `declare_dependency`.
- **Integration role:** Connects handwritten C passes with generated ISA/op metadata and subdirs (`usclib`, `uscgen`) into one static compiler library.
- **Risks/study notes:** Build reproducibility depends on generator scripts and dependency lists being complete; generated headers/sources are part of ABI for many C files, so stale generation can cause subtle mismatches.

## `sources/graphics/mesa/src/imagination/pco/pco.c`
- **Purpose:** Core object lifecycle and top-level utility entry points for PCO context/shader/IR node creation.
- **Important symbols/config:** `pco_ctx_create`, `pco_ctx_setup_usclib`, `pco_shader_create`, constructors for `pco_func/block/if/loop/instr/igrp`, `pco_get_precomp_data`, `pco_get_pvr_stats`, `pco_pipe_to_pck_format`.
- **Dependencies:** NIR deserialize, GLSL type singleton refcounting, Mesa list/hash/ralloc/blob helpers, debug init.
- **Integration role:** Establishes in-memory IR graph and metadata consumed by later passes (`pco_ir.c`) and binary encoding.
- **Risks/study notes:** `pco_pipe_to_pck_format()` returns `~0` for unsupported formats (caller must validate); stats/precomp helpers assert grouped/binary state, so ordering guarantees are required.

## `sources/graphics/mesa/src/imagination/pco/pco.h`
- **Purpose:** Public compiler interface header for consumers of PCO.
- **Important symbols/config:** Context/NIR pipeline APIs (`pco_preprocess_nir`, `pco_trans_nir`, `pco_process_ir`, `pco_encode_ir`), binary accessors, validation/printing hooks, `pco_smp_params`, `pco_emit_nir_smp`, `pco_pipe_to_pck_format`.
- **Dependencies:** NIR core/builder headers, forward-declared driver structs.
- **Integration role:** Contract between driver-facing compilation flow and internal PCO implementation.
- **Risks/study notes:** Header mixes high-level pipeline API with sampler-emission details; interface stability matters because many internals are still exposed indirectly through types and enums.

## `sources/graphics/mesa/src/imagination/pco/pco_binary.c`
- **Purpose:** Serialize grouped PCO instruction groups into final binary byte stream.
- **Important symbols/config:** `pco_encode_align`, `pco_encode_igrp`, `pco_encode_ir`, `pco_shader_binary_size`, `pco_shader_binary_data`.
- **Dependencies:** Generated map encoders (`pco_*_map_encode`), `util_dynarray`.
- **Integration role:** Final backend stage after grouping/scheduling/legalization; produces bytes consumed by driver/runtime.
- **Risks/study notes:** Relies on precomputed `igrp->enc.len.*` and asserts exact byte counts; bad length bookkeeping upstream will fail here or silently corrupt output if assertions are disabled.

## `sources/graphics/mesa/src/imagination/pco/pco_bool.c`
- **Purpose:** Lower boolean (1-bit) SSA/vreg references to 32-bit form.
- **Important symbols/config:** `lower_bools`, `pco_bool`.
- **Dependencies:** IR iterators and ref helpers from internal/builder headers.
- **Integration role:** Normalization pass before control-flow and later machine-oriented passes expecting 32-bit predicates/data.
- **Risks/study notes:** Broadly rewrites both src/dest refs and if-conditions; assumes all 1-bit values are safe to widen semantically.

## `sources/graphics/mesa/src/imagination/pco/pco_builder.h`
- **Purpose:** Inline builder/cursor API for inserting instructions/instruction groups in IR.
- **Important symbols/config:** `pco_cursor` variants, cursor conversion helpers (`pco_cursor_func/block/instr/igrp`), insertion helpers (`pco_builder_insert_instr`, `pco_builder_insert_igrp`), generated op builders include.
- **Dependencies:** Internal IR node model (`pco_internal.h`), list helpers.
- **Integration role:** Primary mutation utility used by many lowering/optimization passes.
- **Risks/study notes:** Cursor semantics depend on grouped vs ungrouped mode; misuse can target wrong list type or invalid CF node types (many paths `UNREACHABLE`).

## `sources/graphics/mesa/src/imagination/pco/pco_builder_ops.h.py`
- **Purpose:** Python/Mako generator for typed op builder functions and mod/ref-mod accessor helpers.
- **Important symbols/config:** Generated `pco_instr_*_has_*`, `pco_instr_set/get_mod`, per-op builder macros/functions (`<op>`, `_<op>_`), defaulting behavior for `nzdefault` op mods.
- **Dependencies:** `pco_ops` metadata model, Mako template engine.
- **Integration role:** Eliminates manual boilerplate for large op surface; keeps builder API synchronized with op tables.
- **Risks/study notes:** Template correctness is critical; any metadata inconsistency propagates to all op construction and mod handling.

## `sources/graphics/mesa/src/imagination/pco/pco_cf.c`
- **Purpose:** Lower structured control flow (`if`, `loop`, `break`, `continue`) into executable mask/cnd/branch form.
- **Important symbols/config:** `emc_ref`, `can_pred_exec`, `lower_if_pred_exec`, `lower_if_cond_exec`, `lower_loop`, `lower_break_continue`, `pco_lower_cf`, `pco_cf`.
- **Dependencies:** Builder ops for control instructions (`pco_tstz`, `pco_cnd*`, `pco_br`, etc.), dynarray stacks for structured traversal.
- **Integration role:** Major structural lowering pass before scheduling/RA/grouping; converts high-level CF into hardware-amenable form.
- **Risks/study notes:** Condition/body inversion path uses `memcpy` swapping logic that appears fragile and should be rechecked carefully; pass is assertion-heavy and assumes strict block layout (e.g., `break/continue` must be block-final).

## `sources/graphics/mesa/src/imagination/pco/pco_common.h.py`
- **Purpose:** Generate common enums, stringifiers, validators, and bitset variant enums.
- **Important symbols/config:** `_X_COUNT` macros, `enum ...`, `<enum>_str`, `<enum>_valid`, `<bit_set>_variant`.
- **Dependencies:** `pco_pygen_common`, `pco_ops`, `pco_isa`, `pco_map` metadata.
- **Integration role:** Shared type backbone for generated ISA/op/map code and C-side validation/printing.
- **Risks/study notes:** Generated validation logic is central for debug/assert paths; metadata drift can break both compile-time and runtime diagnostics.

## `sources/graphics/mesa/src/imagination/pco/pco_const_imms.c`
- **Purpose:** Replace `MOVI32` immediates with hardware constant-register references when possible.
- **Important symbols/config:** `const_reg_def`, sorted `const_reg_defs[]`, `constreg_lookup` via `bsearch`, main pass `pco_const_imms`.
- **Dependencies:** Builder API and ref utilities.
- **Integration role:** Early canonicalization/optimization to reduce immediate encoding pressure and leverage constant bank.
- **Risks/study notes:** Table must stay sorted for `bsearch`; `flr/neg` handling includes fallback path and TODO for richer mod combinations.

## `sources/graphics/mesa/src/imagination/pco/pco_data.h`
- **Purpose:** Defines compiler-driver shared shader metadata structures.
- **Important symbols/config:** `pco_data` union (`vs/fs/cs`), descriptor/push-const ranges, resource usage flags, `pco_precomp_data` packed layout, `pco_get_precomp_data`, `pco_get_pvr_stats`.
- **Dependencies:** Mesa shader enums, pipe formats, PVR limits, blend lowering options.
- **Integration role:** Carries stage-specific IO/resource layout and compiler outcomes from NIR lowering through backend emission and driver consumption.
- **Risks/study notes:** Packed/bitfield ABI (`pco_precomp_data`) is size-asserted; any field changes require strict compatibility review.

## `sources/graphics/mesa/src/imagination/pco/pco_debug.c`
- **Purpose:** Parse and initialize PCO debug/runtime-print options from environment variables.
- **Important symbols/config:** `PCO_DEBUG`, `PCO_DEBUG_PRINT`, `PCO_SKIP_PASSES`, `PCO_COLOR`, one-time init via `util_call_once`.
- **Dependencies:** Mesa debug option helpers (`u_debug.h`), tty detection (`isatty`).
- **Integration role:** Controls pass skipping, diagnostics verbosity, and colored output behavior globally.
- **Risks/study notes:** Pass skipping is powerful and can mask issues; color option parsing is permissive but only handles known textual forms.

## `sources/graphics/mesa/src/imagination/pco/pco_end.c`
- **Purpose:** Ensure proper shader termination instruction semantics.
- **Important symbols/config:** `pco_end`, vertex-special handling for `UVSW_*ENDTASK`, generic `.end` flag setting or fallback `nop(end=true)`.
- **Dependencies:** Builder ops and IR traversal helpers.
- **Integration role:** Late pass before grouping; guarantees final instruction stream is properly terminated for hardware.
- **Risks/study notes:** Assumes single endpoint and uses last block/instr heuristics; TODO indicates multi-endpoint support is incomplete.

## `sources/graphics/mesa/src/imagination/pco/pco_group_instrs.c`
- **Purpose:** Convert scalar PCO instructions into encoded instruction groups (`igrp`) and compute layout metadata.
- **Important symbols/config:** `calc_da`, `calc_lengths`, `calc_align_padding`, `pco_instr_to_igrp`, `pco_group_instrs`.
- **Dependencies:** ISA/map byte-size helpers, hardware icache alignment (`ROGUE_ICACHE_ALIGN`), builder insertion.
- **Integration role:** Bridges IR ops to grouped machine packet representation required by binary encoder.
- **Risks/study notes:** Alignment logic mutates last/penultimate group sizes and offsets; assumptions about non-empty shader/functions and final-group availability are assertion-protected but worth stress testing.

## `sources/graphics/mesa/src/imagination/pco/pco_index.c`
- **Purpose:** Reindex functions/blocks/instructions/SSA IDs (and vec metadata) for consistency.
- **Important symbols/config:** `pco_index(shader, skip_ssa)`, SSA remap array, vec-info hash migration.
- **Dependencies:** Hash table utilities, ralloc, IR iterators.
- **Integration role:** Used as a cleanup/validation aid (also via debug `REINDEX`) to keep indices canonical after transformations.
- **Risks/study notes:** Explicit TODO and early exit when grouped indicate partial coverage; wrong `skip_ssa` use can leave stale mappings if callers expect full remap.

## `sources/graphics/mesa/src/imagination/pco/pco_info.c.py`
- **Purpose:** Generate static op/mod/ref metadata tables consumed by compiler logic.
- **Important symbols/config:** `pco_op_info[]`, `pco_op_mod_info[]`, `pco_ref_mod_info[]`, optional debug-only group mapping arrays.
- **Dependencies:** `pco_ops` and `pco_map` metadata.
- **Integration role:** Central lookup tables for instruction construction, validation, printing, and mapping.
- **Risks/study notes:** Metadata is effectively the schema for the compiler IR op space; generation errors have broad blast radius.

## `sources/graphics/mesa/src/imagination/pco/pco_internal.h`
- **Purpose:** Internal master header defining PCO IR types, traversal/mutation utilities, pass hooks, and many inline helpers.
- **Important symbols/config:** Core structs (`pco_ctx`, `pco_shader`, `pco_func`, `pco_block`, `pco_instr`, `pco_igrp`, `pco_ref`), iterator macros, CF navigation, ref builders/getters/modifiers, `PCO_PASS` macro, debug predicates, pass declarations.
- **Dependencies:** NIR/SPIR-V interfaces, Rogue HW defs/utils, Mesa util/list/hash/dynarray/debug macros.
- **Integration role:** Architectural backbone used by nearly all `.c` passes; defines invariants and common mechanics.
- **Risks/study notes:** Extremely dense inline/macro surface increases coupling; many `UNREACHABLE`/assert-based invariants mean release-vs-debug behavior differences should be considered during validation.

## `sources/graphics/mesa/src/imagination/pco/pco_ir.c`
- **Purpose:** Orchestrate pass pipeline over PCO IR.
- **Important symbols/config:** `pco_process_ir`, ordered `PCO_PASS` calls, fixed-point DCE loops, late stages (`schedule`, legalize, RA, end, group).
- **Dependencies:** Pass implementations declared in `pco_internal.h`, validation/printing hooks.
- **Integration role:** Defines compilation strategy and pass ordering contract.
- **Risks/study notes:** Ordering is correctness-critical (comments already note scheduling concern relative to RA); skip-pass debug option can violate intended preconditions.

## `sources/graphics/mesa/src/imagination/pco/pco_isa.h.py`
- **Purpose:** Generate C encoders for ISA bitsets and bit-struct variants.
- **Important symbols/config:** Per-bitset enums, `<bit_set>_bytes`, `<bit_set>_encode_field`, per-variant struct + encode function emission.
- **Dependencies:** `pco_isa` metadata and Mako.
- **Integration role:** Provides low-level field packing routines used by map/encode paths.
- **Risks/study notes:** Encoders enforce field checks/reserved values with asserts; production safety depends on upstream variant/field selection validity.

## `sources/graphics/mesa/src/imagination/pco/pco_isa.py`
- **Purpose:** Declarative ISA specification driving codegen for enums, field types, bit layouts, and instruction variants.
- **Important symbols/config:** Large set of enum/field definitions (`OP_PHASE`, register banks, ALU ops, control ops), `bit_set`/`bit_struct` specs for headers/sources/dests/main/backend/bitwise/control encodings, helper spec classes (`SrcSpec`, `DstSpec`).
- **Dependencies:** `pco_pygen_common` DSL primitives (`enum_type`, `field_type`, `bit_set`, `bit_struct`, etc.).
- **Integration role:** Single source of truth for encoding semantics consumed by `pco_common.h.py`, `pco_isa.h.py`, `pco_info.c.py`, and other generated artifacts.
- **Risks/study notes:** This file is high-impact and high-complexity; subtle bitfield mistakes propagate into generated C and final binaries, so targeted tests around variant selection and reserved-bit constraints are essential.

