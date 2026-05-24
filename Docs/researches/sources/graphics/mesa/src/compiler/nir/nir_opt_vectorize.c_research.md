# Research: sources/graphics/mesa/src/compiler/nir/nir_opt_vectorize.c

Source group: `group-020873-c5058e111b3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/nir/nir_opt_varyings.c`

### Purpose
Repository-scale NIR linking pass for cross-stage varying optimization. It performs: dead IO removal, uniform/UBO/const expression propagation, output deduplication, signed-zero linkage, backward inter-shader code motion, and scalar-slot compaction/relocation (including FS interpolation-aware packing).

### Important symbols / configuration
- Core entrypoints:
  - `nir_opt_varyings(...)`
  - `nir_opt_varyings_bulk(...)` (multi-stage convenience orchestration)
- Key state:
  - `struct linkage_info`: per-slot IO lists + many bitmasks (`removable_mask`, `output_equal_mask`, `convergent*`, `interp*`, `flat*`, `xfb*`, `indirect_mask`, etc.)
  - `struct scalar_slot`: producer stores/loads + consumer loads + TES interpolation metadata.
- Major stages:
  - `init_linkage` → gather/analyze IO
  - `remove_dead_varyings`
  - `propagate_uniform_expressions`
  - `deduplicate_outputs`
  - `find_open_coded_tes_input_interpolation`
  - `backward_inter_shader_code_motion` loop
  - `compact_varyings`
- Driver/target knobs (`shader->options`):
  - interpolation flexibility, convergent handling, 16-bit compaction rules
  - uniform-expression cost caps and custom estimator callback
  - IO behavior flags like `nir_io_mix_convergent_flat_with_interpolated`, `nir_io_has_flexible_input_interpolation_except_flat`, etc.

### Dependencies
- NIR core/builder/intrinsics (`nir.h`, `nir_builder.h`)
- Transform feedback metadata (`nir_xfb_info.h`)
- Mesa utilities: bitsets, hash/set, linear alloc, xxhash.
- Requires upstream passes/conditions (scalar IO, lowered vectors, divergence analysis for producers feeding FS, etc., as documented in header comments).

### Integration role
- Central linker-time optimizer between adjacent shader stages.
- `nir_opt_varyings_bulk` integrates it into full pipeline linking:
  1. per-shader prep (scalarize + stage optimize),
  2. forward then reverse pairwise varying optimization,
  3. final IO re-vectorization, base recomputation, info/xfb regather, interpolation qualifier linkage.

### Risks / sharp edges
- Heavy dependence on preconditions and prior canonicalization; violating them can silently reduce optimization or trigger assertions.
- Complex bitmask/state invariants across many passes (easy regression surface).
- Interpolation/NaN/Inf handling is subtle (`x*0 + x` preservation path); precision/correctness-sensitive.
- Backward code motion is intentionally restricted by stage pairs and instruction legality; unsupported cases are numerous.
- Debug-output path appears to have a likely typo (`per_primitive16` print checks `per_primitive32_mask`).

### Study notes
- Read in this order: `init_linkage` → `remove_dead_varyings` → `propagate_uniform_expressions` → `deduplicate_outputs` → `backward_inter_shader_code_motion` → `compact_varyings`.
- Track one scalar slot end-to-end (especially FS path with convergent + interpolation qualifier transitions).
- Keep the long header comment nearby; implementation maps directly to that algorithmic contract.

---

## `sources/graphics/mesa/src/compiler/nir/nir_opt_vectorize.c`

### Purpose
NIR ALU/PHI vectorization pass that merges structurally equivalent scalar/smaller-vector instructions into wider vectors (default max width 4, filter-adjustable per instruction).

### Important symbols / configuration
- Public APIs:
  - `nir_opt_vectorize(...)`
  - internal `nir_opt_vectorize_impl(...)`
- Matching/combining core:
  - hash/equality: `hash_instr`, `instrs_equal`, plus ALU/PHI src helpers
  - candidate gate: `instr_can_rewrite`
  - combine paths: `instr_try_combine_alu`, `instr_try_combine_phi`
  - rewrite/update: `rewrite_uses`
- Control knob:
  - `nir_vectorize_cb filter` sets per-instruction max vector width (`instr->pass_flags` used as temporary max-vec metadata).

### Dependencies
- NIR IR + builder + dominance metadata.
- Mesa set/hash infra.
- XXHash for instruction keying.
- Requires block indices + dominance metadata (`nir_metadata_block_index | nir_metadata_dominance`).

### Integration role
- Mid/late scalar-IR optimization to rebuild vectors after scalar-oriented passes.
- Used by other pipeline flows (including varying optimization bulk flow after scalarization/relocation) to recover efficient vector form.

### Risks / sharp edges
- Uses heuristics for PHI back-edge matching (loop sources not yet vectorized), so some combines can be conservative or occasionally optimistic.
- Requires dominance-safe pairing; non-dominating older candidates are replaced in set, affecting combine opportunities.
- Relies on pass-flags repurposing for max-vec hashing semantics; fragile if combined with other pass-flag consumers incorrectly.

### Study notes
- Good mental model: “hash-equivalent instruction families” + “dominance-safe pairwise fusion”.
- PHI path is the nontrivial part; examine `phi_srcs_equal` and `instr_try_combine_phi` together.
- Compare with later CSE/copy-prop behavior since this pass rewrites sources directly for ALU users.

