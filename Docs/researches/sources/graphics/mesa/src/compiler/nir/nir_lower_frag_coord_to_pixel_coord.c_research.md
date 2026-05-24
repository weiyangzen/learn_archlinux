# Research: sources/graphics/mesa/src/compiler/nir/nir_lower_frag_coord_to_pixel_coord.c

Source group: `group-020862-219bbb31105a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_const_arrays_to_uniforms.c`
- **Purpose:** Promotes qualifying function-temp constant arrays into hidden read-only uniforms to avoid backend scratch spills for large “constant” arrays.
- **Key symbols/config:**
  - `struct var_info` tracks candidate temp var state (`is_constant`, write block dominance, read presence).
  - `set_const_initialiser()` reconstructs per-element initializer values from `store_deref` constant stores.
  - `rebuild_const_array_initialiser()` builds nested `nir_constant` trees for arrays/structs/matrices.
  - `nir_lower_const_arrays_to_uniforms(shader, max_uniform_components)` is the main pass; enforces uniform budget.
- **Dependencies:** NIR deref/path APIs, dominance metadata, hash table mapping old var -> new uniform, GLSL type helpers.
- **Integration role:** Run after most optimization (to remove/split constant-index arrays) and before linker uniform initializer processing (`gl_nir_set_uniform_initializers`).
- **Risks/limits:** Only array temps; only 32/64-bit element types; rejects indirect/complex deref uses; assumes single entrypoint and ordered constant stores.
- **Study notes:** Track three phases: candidate analysis, uniform creation/init extraction, load rewrite. Metadata is invalidated to control-flow level after rewrites.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_continue_constructs.c`
- **Purpose:** Eliminates NIR loop “continue constructs” by removing explicit `continue` jumps and inlining continue-list CFG into loop body canonical back-edge.
- **Key symbols/config:**
  - `loop_simplify_state` holds builder + `continue_flag` register.
  - `lower_continue()`, `lower_continues_in_if()`, `lower_continues_in_cf_list()` recursively transform control flow.
  - `simplify_loop()` guarantees at most one back-edge before continue-list reinsertion.
  - `lower_loop_continue_block()` extracts/reinserts/deletes `continue_list`.
- **Dependencies:** NIR control-flow editing (`nir_cf_extract/reinsert/delete`), phi lowering to regs, dominance-safe rewrites.
- **Integration role:** Canonicalization pass for later backend/lowering stages expecting simpler loop CFG.
- **Risks/limits:** CFG surgery is delicate; relies on canonical loop properties and correct phi handling; uses temporary regs then reconverts via `nir_lower_reg_intrinsics_to_ssa_impl`.
- **Study notes:** Read backward traversal rationale: it avoids recursion hazards when predicate-wrapping “following” nodes.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_convert_alu_types.c`
- **Purpose:** Lowers/optimizes `convert_alu_types` intrinsics and optionally converts ALU conversion ops into intrinsic form.
- **Key symbols/config:**
  - `try_simplify_convert_intrin()` simplifies rounding mode and removes redundant saturate.
  - `lower_convert_alu_types_instr()` replaces intrinsic with `nir_convert_with_rounding`.
  - Entry points: `nir_opt_simplify_convert_alu_types`, `nir_lower_convert_alu_types`, `nir_lower_constant_convert_alu_types`, `nir_lower_alu_conversion_to_intrinsic`.
- **Dependencies:** Conversion builder helpers, intrinsic pass framework, opcode metadata (`nir_op_infos`).
- **Integration role:** Bridges front-end conversion representations and backend-supported conversion semantics.
- **Risks/limits:** Correctness depends on accurate rounding/saturate simplification rules; callback-based filtering can miss/over-lower if misused.
- **Study notes:** There are two directions here: intrinsic -> ops lowering and ALU conversion op -> intrinsic normalization.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_cooperative_matrix.c`
- **Purpose:** Splits flexible-dimension cooperative matrix operations into multiple fixed-granularity operations (`m_gran/n_gran/k_gran`).
- **Key symbols/config:**
  - `split_box`, `split_mat`, `split_info` model tiling and split variable mapping.
  - `split_desc()` computes split factors from cmat role (A/B/accumulator) and granularity.
  - Large family of `split_cmat_*` handlers rewrites intrinsic/call ops per split tile.
  - `nir_lower_cooperative_matrix_flexible_dimensions(shader, m,n,k)` entrypoint.
- **Dependencies:** NIR cmat intrinsics/calls, deref path recreation, hash table from original var -> split vars, GLSL cmat descriptors.
- **Integration role:** Adapts frontend cooperative matrix IR to hardware-supported tile sizes while preserving semantics.
- **Risks/limits:** Heavy index arithmetic; assumptions via `assert` on split consistency; only applies to compute shaders with `has_cooperative_matrix`; current implementation uses first function impl path.
- **Study notes:** `split_cmat_muladd` and reduce/per-element call splitting are key complexity centers; verify row/col/k indexing carefully.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_discard_if.c`
- **Purpose:** Lowers conditional discard-like intrinsics (`demote_if`, `terminate_if`) to explicit `if` + unconditional op, and can hoist `terminate{_if}` out of loops.
- **Key symbols/config:**
  - `move_out_of_loop()` converts in-loop terminate into loop-break + post-loop `terminate_if(phi)`.
  - `nir_lower_discard_if(shader, options)` controls behavior via option bitmask.
- **Dependencies:** Loop LCSSA conversion, phi construction/insertion, intrinsic pass framework.
- **Integration role:** Normalizes kill/terminate control flow for backends that prefer explicit structured branches.
- **Risks/limits:** Loop transform correctness relies on proper phi source wiring and post-loop predecessor handling.
- **Study notes:** Commented example explains why terminate need not be block-last before lowering.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_double_ops.c`
- **Purpose:** Lowers unsupported fp64 operations either to algebraic approximations (using limited primitives) or full software-fp64 helper calls.
- **Key symbols/config:**
  - Numerical kernels: `lower_rcp`, `lower_sqrt_rsq`, `lower_trunc/floor/ceil/mod/minmax/sat`.
  - Bit-level helpers: `set_exponent`, `get_exponent`, signed zero/inf/NaN preservation helpers.
  - Soft path: `lower_doubles_instr_to_soft()` maps opcodes to helper function names.
  - Main API: `nir_lower_doubles(shader, softfp64, options)`.
- **Dependencies:** NIR softfloat infrastructure, fp-math control flags, op->option mask mapping.
- **Integration role:** Critical compatibility layer for targets lacking native full fp64 op coverage.
- **Risks/limits:** Approximation error tradeoffs (esp. div/mod); denorm/NaN/signed-zero behavior controlled by flags and execution mode; soft path requires helper shader function availability.
- **Study notes:** Distinguish selective lowering options vs `nir_lower_fp64_full_software`; metadata/deref cleanup differs for full software mode.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_explicit_io.c`
- **Purpose:** Core pass converting deref-based explicit memory I/O into concrete offset/address intrinsics across many variable modes and address formats.
- **Key symbols/config:**
  - Address format helpers (`nir_address_format_bit_size/num_components`, `addr_to_*`, `nir_build_addr_iadd/isub/ieq`).
  - Access builders: `build_explicit_io_load/store/atomic`.
  - Deref-address computation: `explicit_io_offset_from_deref`, `explicit_io_address_from_deref_chain`.
  - Pass APIs: `nir_lower_explicit_io`, `nir_lower_vars_to_explicit_types`, initializer gather helpers.
- **Dependencies:** Extensive GLSL explicit layout info (stride/offset/alignment), robust bounds-check behavior, generic pointer mode handling.
- **Integration role:** Foundational lowering for SSBO/UBO/shared/global/scratch/task payload/etc. backend memory instruction selection.
- **Risks/limits:** Very high complexity; correctness hinges on alignment/offset_shift, mode disambiguation, bounds checks, bool encoding rules, and address-format-specific invariants.
- **Study notes:** Read in layers: address model -> deref lowering -> load/store/atomic lowering -> variable layout assignment. Generic-pointer runtime mode checks are a major concept.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_fb_read.c`
- **Purpose:** Lowers fragment `load_output` reads into framebuffer fetch tex op (`txf_ms_fb`) for advanced blend paths.
- **Key symbols/config:**
  - `nir_lower_fb_read_instr()` builds `nir_texop_txf_ms_fb` using fragcoord/sample/layer and output location-derived handle.
  - `nir_lower_fb_read(shader)` asserts fragment stage.
- **Dependencies:** Frag coord/sample/layer system values, tex instruction construction.
- **Integration role:** Enables framebuffer readback semantics without adding explicit sampler uniforms.
- **Risks/limits:** Assumes backend inserts/wires hidden framebuffer texture slot; should run after Y-transform lowering.
- **Study notes:** Output location maps to texture-handle index via `FRAG_RESULT_DATA0` offset.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_flatshade.c`
- **Purpose:** Rewrites certain color interpolated-input loads to flat `load_input` form when interpolation mode is `NONE`.
- **Key symbols/config:**
  - `lower()` matches `load_interpolated_input` on color varyings, checks interpolation intrinsic mode, emits `nir_load_input`.
  - `nir_lower_flatshade(shader)` requires `shader->info.io_lowered`.
- **Dependencies:** IO semantics and interpolation metadata.
- **Integration role:** Enforces flat-shading semantics in lowered IO form.
- **Risks/limits:** Targets color varyings only (`VARYING_BITS_COLOR`); assumes pre-lowered IO.
- **Study notes:** It copies const indices from original intrinsic to preserve location/component metadata.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_floats.c`
- **Purpose:** Full software lowering for selected fp32 ALU ops via softfloat helper functions.
- **Key symbols/config:**
  - `lower_float_instr_to_soft()` maps ops to mangled helper names (`__fadd32`, etc.) and inlines calls.
  - `should_lower_float_instr()` gates on ALU with 32-bit source.
  - `nir_lower_floats(shader, softfp32)` applies per function impl.
- **Dependencies:** Softfloat helper shader with expected exported function names; instruction-lowering framework.
- **Integration role:** Used when hardware/path cannot preserve required fp32 behavior (e.g., denorm constraints).
- **Risks/limits:** Hard dependency on helper function presence/signatures; inlining disturbs SSA indices and deref casts (explicit cleanup performed).
- **Study notes:** Builder inserts before current instr to avoid recursively lowering newly inlined helper internals.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_flrp.c`
- **Purpose:** Heuristic lowering of `flrp(a,b,t)` to different algebraic/FMA forms balancing precision and instruction sharing/perf.
- **Key symbols/config:**
  - Replacement strategies: `replace_with_strict_ffma`, `replace_with_single_ffma`, `replace_with_strict`, `replace_with_fast`, specialized ±1 expansions.
  - Heuristic helpers: constant-pattern checks and `get_similar_flrp_stats()` for CSE-friendly choices.
  - `nir_lower_flrp(shader, lowering_mask, always_precise)` main API.
- **Dependencies:** FP control/exactness flags, shader preference for fmad vs ffma.
- **Integration role:** Precision/perf tuning pass for interpolation arithmetic.
- **Risks/limits:** Heuristic choice can affect numerical error and register pressure; dead flrps are removed in deferred phase (important for decision stability).
- **Study notes:** Exact (`nir_alu_instr_is_exact`) path is intentionally strict; non-exact path is optimization-heavy.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_fp16_conv.c`
- **Purpose:** Lowers fp16 conversion ops (including rounding mode variants) with software bit-accurate float->half logic; can split f64->f16 via f32.
- **Key symbols/config:**
  - `float_to_half_impl()` implements IEEE-style handling of NaN/Inf/normal/denorm/underflow/overflow under mode.
  - `half_rounded()` encapsulates mode-specific increment logic.
  - `split_f2f16_conversion()` fixes double->half tie-breaking issues when routed through float.
  - `nir_lower_fp16_casts(shader, options)` main pass.
- **Dependencies:** Rounding mode metadata from ALU/intrinsic and shader execution mode flags.
- **Integration role:** Ensures deterministic fp16 cast semantics on hardware lacking required native rounding behavior.
- **Risks/limits:** Complex control flow; subtle tie/overflow behavior by mode; partial lowering depends on option bits.
- **Study notes:** The `split_f2f16_conversion()` comments are key to understanding correctness edge cases.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_frag_coord_to_pixel_coord.c`
- **Purpose:** Replaces `load_frag_coord` XY with `load_pixel_coord` (converted to float), preserving Z/W from dedicated fragcoord Z/W loads.
- **Key symbols/config:**
  - `lower()` builds new vec4 and marks system values read bits.
  - `nir_lower_frag_coord_to_pixel_coord(shader)` pass wrapper.
- **Dependencies:** System value intrinsics and shader info bitsets.
- **Integration role:** Aligns fragment coordinate sourcing with backend pixel-coordinate path.
- **Risks/limits:** Assumes prior pixel-center lowering (`nir_lower_wpos_center` / GL equivalent).
- **Study notes:** Only XY source changes; Z/W remain from fragcoord-specific system values.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_fragcolor.c`
- **Purpose:** Rewrites `gl_FragColor` output stores into `gl_FragData[i]` stores up to `max_draw_buffers`.
- **Key symbols/config:**
  - `lower_fragcolor_intrin()` retargets original variable location to `FRAG_RESULT_DATA0`, clones additional output vars/stores for higher MRT slots.
  - `nir_lower_fragcolor(shader, max_draw_buffers)` fragment-only entrypoint.
- **Dependencies:** Output variable metadata (`location`, `index`, `driver_location`), outputs_written bitmask tracking.
- **Integration role:** Compatibility bridge for drivers preferring `FragData[]` style outputs.
- **Risks/limits:** Must keep naming/location/index/driver_location consistent; duplicates writes can increase IR size.
- **Study notes:** Handles primary vs secondary color outputs via `out->data.index` naming templates.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_fragcoord_wtrans.c`
- **Purpose:** Rewrites fragment coord W component to reciprocal (`1/w`) while preserving XYZ.
- **Key symbols/config:**
  - Matches either `load_frag_coord` or input deref load at `VARYING_SLOT_POS`.
  - Emits `frcp` on channel 3 and vector-inserts into result.
- **Dependencies:** Intrinsic pass framework, varying location checks.
- **Integration role:** Applies API/driver-required fragcoord W transform semantics.
- **Risks/limits:** No-op when fewer than 4 components are read; assumes fragment stage.
- **Study notes:** Uses `nir_def_rewrite_uses_after` to avoid rewriting uses that precede inserted instructions.

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_frexp.c`
- **Purpose:** Lowers `frexp` split ops (`frexp_sig`, `frexp_exp`) via explicit bit manipulations for 16/32/64-bit float formats.
- **Key symbols/config:**
  - `lower_frexp_sig()` rewrites exponent bits to produce significand in `[0.5,1)` for finite non-zero values.
  - `lower_frexp_exp()` extracts unbiased exponent, returning 32-bit int.
  - `nir_lower_frexp(shader)` instruction pass.
- **Dependencies:** Bitcast-style integer ops, fp classify checks (`fisfinite`, zero test).
- **Integration role:** Provides portable implementation where native frexp ops are absent.
- **Risks/limits:** Bit-layout-specific logic; special-case handling for zero/inf/nan must remain exact.
- **Study notes:** 64-bit path manipulates upper 32 bits separately (`unpack_64_2x32_split_y`).

---

### `sources/graphics/mesa/src/compiler/nir/nir_lower_global_vars_to_local.c`
- **Purpose:** Converts shader-temp globals used by exactly one function into function-local temps.
- **Key symbols/config:**
  - `register_var_use()` and hash table track unique owning `nir_function_impl` or multi-use (`NULL`).
  - `nir_lower_global_vars_to_local(shader)` rehomes variables from shader list to `impl->locals`, updates mode.
- **Dependencies:** Deref scans, hash-table ownership map, deref mode fixup (`nir_fixup_deref_modes`).
- **Integration role:** Improves locality/optimization opportunities by reducing global temp scope.
- **Risks/limits:** Only considers `nir_var_shader_temp`; cross-function/multi-use vars are intentionally untouched.
- **Study notes:** After changes it marks per-impl progress metadata and then clears with `nir_no_progress` for consistent pass protocol.

