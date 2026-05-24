# Research: sources/graphics/mesa/src/compiler/nir/nir_intrinsics_indices_h.py

Source group: `group-020860-3f0b495c3888`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/compiler/nir/nir_intrinsics.py`
- **Purpose**: Single source of truth for NIR intrinsic opcode/index definitions; builds Python-side metadata used to generate C headers/tables.
- **Important symbols/config**: `Index`, `Intrinsic`, global registries `INTR_INDICES`/`INTR_OPCODES`, helpers `index()`, `intrinsic()`, plus macro-builders (`load`, `store`, `image`, `atomic`, `system_value`, `barrier`, etc.).  
  - Encodes source/dest component conventions (`0`, `-1` special meanings), const index packing (`num_index_slots`, `index_map`), semantic flags (`CAN_ELIMINATE`, `CAN_REORDER`, subgroup/quadgroup), and bit-size rules (`bit_sizes` list or `('src', i)` match).
- **Dependencies**: Consumed by generator scripts (`nir_intrinsics_c.py`, `nir_intrinsics_h.py`, `nir_intrinsics_indices_h.py`) and indirectly by C code expecting `nir_intrinsic_info` layout.
- **Integration role**: Contract layer between frontends/lowering passes/backends and generated NIR intrinsic enums/accessors/metadata.
- **Risks**:  
  - Must stay in sync with C-side `nir_intrinsic_info` expectations.  
  - Hard limits (e.g., `assert prefix <= 9` index slots).  
  - Very large, vendor-extended registry is easy to regress when editing flags/indices/bit-size semantics.
- **Study notes**: Best read as a DSL: start from `Index`/`Intrinsic` constructors, then helpers, then intrinsic categories (core, memory, sysvals, vendor blocks).

---

### FILE: `sources/graphics/mesa/src/compiler/nir/nir_intrinsics_c.py`
- **Purpose**: Generates C definition of `nir_intrinsic_infos[]` and index-name table from Python registry.
- **Important symbols/config**: Mako `template`, deterministic `sorted(INTR_OPCODES.items())`, bit-size mask generation via `reduce(operator.or_, opcode.bit_sizes, 0)`.
- **Dependencies**: `nir_intrinsics` (data), `mako.template.Template`, `argparse`.
- **Integration role**: Produces compiled metadata table used by NIR runtime/helpers for intrinsic properties.
- **Risks**: Generation-time dependency on Mako/Python tooling; silent metadata drift if registry edits are not regenerated.
- **Study notes**: Compare rendered fields with `Intrinsic` fields in `nir_intrinsics.py` to validate mapping (`src_components`, `indices`, `index_map`, flags, bit-size source).

---

### FILE: `sources/graphics/mesa/src/compiler/nir/nir_intrinsics_h.py`
- **Purpose**: Generates intrinsic opcode enum and index-flag enum header.
- **Important symbols/config**: `nir_intrinsic_op` enum from sorted opcode names; `nir_last_intrinsic`, `nir_num_intrinsics`; `nir_intrinsic_index_flag` from `INTR_INDICES`.
- **Dependencies**: `nir_intrinsics`, Mako, argparse.
- **Integration role**: Defines stable symbolic IDs used across NIR codebase and generated tables.
- **Risks**: Any change in sorted opcode set affects enum numbering; all generated artifacts must stay synchronized.
- **Study notes**: This is the enum “front door”; pair with `nir_intrinsics_c.py` to confirm consistent ordering.

---

### FILE: `sources/graphics/mesa/src/compiler/nir/nir_intrinsics_indices_h.py`
- **Purpose**: Generates inline typed getters/setters/`has_*` helpers for intrinsic const indices.
- **Important symbols/config**:  
  - Per-index `nir_intrinsic_<name>()`, `nir_intrinsic_set_<name>()`, `nir_intrinsic_has_<name>()`.  
  - Struct index handling via `memcpy` + `STATIC_ASSERT` size checks (`index.size` words).  
  - `nir_intrinsic_index_size()` switch for multi-slot indices.
- **Dependencies**: Generated `nir_intrinsic_infos` / `index_map`, `nir_intrinsic_instr::const_index` layout.
- **Integration role**: Type-safe API layer for all NIR passes/backends accessing intrinsic constant indices.
- **Risks**: Misdeclared `index.size` or C type in registry can corrupt read/write packing; safety relies on assertions (debug-heavy).
- **Study notes**: Critical for understanding how Python index definitions become C-accessible fields.

---

### FILE: `sources/graphics/mesa/src/compiler/nir/nir_io_add_xfb_info.c`
- **Purpose**: Populates `io_xfb` intrinsic metadata from shader transform-feedback (`xfb_info`) declarations.
- **Important symbols/config**: `nir_io_add_intrinsic_xfb_info()`, writes `nir->info.xfb_stride[]`, scans intrinsics with `nir_intrinsic_has_io_xfb`, computes per-component `nir_io_xfb.out[]` entries.
- **Dependencies**: `nir.h`, `nir_xfb_info.h`, intrinsic accessors (`nir_intrinsic_io_semantics`, `nir_intrinsic_write_mask`, `nir_intrinsic_component`, `nir_intrinsic_set_io_xfb`).
- **Integration role**: Bridges shader-level XFB output layout into concrete intrinsic annotations for later backend emission.
- **Risks**: Assumes constant zero IO offset (asserted); behavior depends on valid `nir->xfb_info`; repeated runs intentionally no-op once populated.
- **Study notes**: Follow mask math (`writemask` vs `component_mask`) and offset conversion (`/4`) to understand dword-based layout.

---

### FILE: `sources/graphics/mesa/src/compiler/nir/nir_legacy.c`
- **Purpose**: Legacy backend bridge utilities for reconstructing register-based sources/dests and folding float modifiers (`fabs/fneg/fsat`) around `load_reg`/`store_reg`.
- **Important symbols/config**:  
  - Query/fold helpers: `nir_legacy_float_mod_folds`, `nir_legacy_fsat_folds`.  
  - Chasing APIs: `nir_legacy_chase_alu_src/dest`, `nir_legacy_chase_src/dest`.  
  - Prep pass: `nir_legacy_trivialize()` (fuses mods, runs DCE, then `nir_trivialize_registers`).
- **Dependencies**: NIR ALU op metadata (`nir_op_infos`), register intrinsics (`nir_load_reg_for_def`, `nir_store_reg_for_def`), builder/pass infra.
- **Integration role**: Lets legacy codegen consume modern SSA NIR while preserving old-style source/dest modifier semantics.
- **Risks**: Conservative fold rules (no fp64 mods, swizzle/usage constraints) may miss opportunities; incorrect pass ordering can leave non-trivial register patterns.
- **Study notes**: Read `fuse_mods_with_registers()` first; it explains the intended canonicalization strategy before legacy chasing.

---

### FILE: `sources/graphics/mesa/src/compiler/nir/nir_legacy.h`
- **Purpose**: Public interface/types for legacy source/dest reconstruction and modifier folding checks.
- **Important symbols/config**: `nir_reg_src/dest`, `nir_legacy_src/dest`, `nir_legacy_alu_src/dest` structs and function declarations.
- **Dependencies**: `nir.h`.
- **Integration role**: Contract header for backends/passes using legacy-trivialized NIR patterns.
- **Risks**: Consumers must call `nir_legacy_trivialize()` on final NIR as documented; otherwise chase helpers may not match expected invariants.
- **Study notes**: Struct comments define exact semantics of `fneg/fabs/fsat` and write-mask behavior.

---

### FILE: `sources/graphics/mesa/src/compiler/nir/nir_linking_helpers.c`
- **Purpose**: Collection of NIR shader-link-time utilities: remove unused IO/varyings, compact/repack varyings, harmonize precision, optimize trivial varyings, sort/assign driver locations.
- **Important symbols/config**:  
  - Dead IO pruning: `nir_remove_unused_io_vars`, `nir_remove_unused_varyings`.  
  - Packing/compaction pipeline: `get_unmoveable_components_masks`, `gather_varying_component_info`, `compact_components`, `nir_compact_varyings`.  
  - Precision linking: `nir_link_varying_precision` / `nir_link_precision`.  
  - Value forwarding: `nir_link_opt_varyings` (const/uniform/duplicate replacement).  
  - Location assignment: `nir_sort_variables_by_location`, `nir_assign_io_var_locations`.
- **Dependencies**: NIR IR/builder APIs, GLSL type helpers, Mesa hash table utilities.
- **Integration role**: Central linker-stage normalization/optimization point before backend IO assignment and codegen.
- **Risks**:  
  - Many stage/type restrictions and heuristics (scalar-focused in some paths, interpolation/precision constraints).  
  - Interface mismatches can disable packing paths.  
  - Driver option flags (`io_options`, per-view behaviors) significantly affect output layout.
- **Study notes**: Treat as several passes in one file; study each entrypoint independently rather than linearly.

---

### FILE: `sources/graphics/mesa/src/compiler/nir/nir_liveness.c`
- **Purpose**: SSA liveness analysis and interference queries for NIR defs.
- **Important symbols/config**: `nir_live_defs_impl`, `nir_get_live_defs`, `nir_defs_interfere`; internal worklist (`nir_block_worklist`) and sparse bitsets (`u_sparse_bitset`); phi-edge handling in `propagate_across_edge`.
- **Dependencies**: `nir.h`, `nir_worklist.h`, sparse bitset utilities.
- **Integration role**: Provides metadata (`live_in/live_out`) used by optimization/allocation decisions requiring live range overlap checks.
- **Risks**: Requires valid live-def metadata before queries; mid-block query path recomputes by reverse scan (costly if overused); asserts forbid ambiguous “inside phi cluster” queries.
- **Study notes**: Key design detail is phi treatment “between blocks”, ensuring def dominance across modeled live ranges.

