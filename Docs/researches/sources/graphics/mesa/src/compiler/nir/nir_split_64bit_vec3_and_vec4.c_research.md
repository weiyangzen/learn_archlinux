# Research: sources/graphics/mesa/src/compiler/nir/nir_split_64bit_vec3_and_vec4.c

Source group: `group-020876-f8f5eebe00ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_serialize.c`
- **Purpose:** Implements full NIR binary serialization/deserialization for shader cache, cloning, validation, and function-level transport.
- **Key symbols/config:** `write_ctx`/`read_ctx`, object-ID remap table, `phi_fixups`, many packed unions (`packed_instr`, `packed_src`, `packed_var`, etc.), `strip` + debug-info flags, two-pass function/impl writing.
- **Dependencies:** `util/blob`, hash tables/dynarray/lists, NIR CFG + instr builders, GLSL type encode/decode helpers, `nir_xfb_info`, `u_printf` metadata.
- **Integration role:** Backend/frontend cache boundary; used by `nir_serialize`, `nir_deserialize`, function-only variants, and debug helpers (`nir_validate_progress_*`).
- **Risks:** Tight format coupling and bitfield packing assumptions; unsupported jump forms (`goto`, `goto_if`) asserted; phi/source fixups depend on strict object ordering and full blob integrity.
- **Study notes:** Read in layers: object table mechanics -> variable/type compression -> instruction family codecs -> CFG/function passes -> top-level shader flags.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_serialize.h`
- **Purpose:** Public API surface for NIR shader/function serialize/deserialize.
- **Key symbols/config:** `nir_serialize`, `nir_deserialize`, `nir_serialize_function`, `nir_deserialize_function`.
- **Dependencies:** `util/blob.h`, `nir_defines.h`, `nir_shader_compiler_options.h`.
- **Integration role:** Header contract used by cache/pipeline code and tests.
- **Risks:** API stability matters because format evolution is handled in `.c`, not versioned here.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_shader_bisect.c`
- **Purpose:** Runtime selector for narrowing “bad shader” sets via BLAKE3 hash ranges.
- **Key symbols/config:** env options `NIR_SHADER_BISECT_LO/HI`, `nir_shader_bisect_select`, `call_once` init.
- **Dependencies:** util logging, BLAKE3 formatting, once initialization helpers.
- **Integration role:** Hook point inside suspect passes/paths; emits machine-parseable log lines for the Python bisector.
- **Risks:** Requires cache disable to remain reproducible; string range comparisons assume fixed-width hex IDs.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_shader_bisect.py`
- **Purpose:** Interactive bisect driver for shader-hash ranges.
- **Key symbols/config:** `run`, `was_good`, `bisect`; sets `MESA_SHADER_CACHE_DISABLE`, LO/HI env; regex parses C-side log output.
- **Dependencies:** `subprocess`, `argparse`, `re`, environment propagation.
- **Integration role:** External workflow tool pairing with `nir_shader_bisect_select`.
- **Risks:** Relies on exact stderr format; user input correctness (“good/bad”) determines convergence quality.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_shader_compiler_options.h`
- **Purpose:** Central capability/lowering policy contract between NIR and backend drivers.
- **Key symbols/config:** Large enums (int64/double/divergence/io/frag_coord/etc.) plus `nir_shader_compiler_options` struct with feature booleans, thresholds, and callbacks.
- **Dependencies:** NIR defs/types and util macros.
- **Integration role:** Governs pass enablement, legalization strategy, codegen-friendly transforms, and cost-model callbacks.
- **Risks:** Very high configuration surface; uninitialized/default-misconfigured fields can silently alter correctness/perf; callback semantics must match pass expectations.
- **Study notes:** Understand by category: arithmetic lowering, IO semantics, subgroup/divergence, backend ISA capabilities, and callback-driven policies.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_softfloat.h`
- **Purpose:** Inline helper to lower ALU ops into calls to soft-float helper functions.
- **Key symbols/config:** `nir_lower_softfloat_func`, temporary local vars/derefs for return and params, `nir_inline_function_impl`.
- **Dependencies:** `nir_builder`, op metadata (`nir_op_infos`), GLSL scalar type mapping.
- **Integration role:** Reusable lowering utility for software-emulated floating-point paths.
- **Risks:** Assumes parameter count/layout matches op signature; fixed param array (`params[4]`) constrains supported arities.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_split_64bit_vec3_and_vec4.c`
- **Purpose:** Splits 64-bit vec3/vec4 local var loads/stores/phis into <=vec2 pieces.
- **Key symbols/config:** filter + impl callbacks, `variable_pair` map (`xy`/`zw`), array linearization, phi splitting and recombination.
- **Dependencies:** NIR builder/deref utilities, hash table, type helpers.
- **Integration role:** Legalization for backends with limited wide-vector support on 64-bit data.
- **Risks:** Handles only function-temp vars and specific deref shapes (var/array); unsupported patterns assert/unreachable.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_split_conversions.c`
- **Purpose:** Splits one-step numeric conversions into two-step conversions via a chosen intermediate bit-size.
- **Key symbols/config:** `nir_split_conversions`, callback-selected `tmp_bit_size`, fp64->fp16 rounding-sensitive special path.
- **Dependencies:** NIR ALU metadata, builder conversion helpers, optional `convert_alu_types` capability.
- **Integration role:** Backend-specific legalization/perf tuning when direct conversions are missing or undesirable.
- **Risks:** Rounding/saturation subtleties (especially fp64/fp16 and integer boundaries); correctness depends on callback and hardware capability flags.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_split_per_member_structs.c`
- **Purpose:** Splits shader in/out/system-value struct variables into per-member variables and rewrites derefs.
- **Key symbols/config:** `split_variable`, member map table, `build_member_deref`, rewrite pass over struct derefs.
- **Dependencies:** NIR deref/builder + GLSL struct/array type queries.
- **Integration role:** Simplifies IO handling and later optimization by removing top-level struct aggregation.
- **Risks:** Explicitly avoids nested-struct-in-struct rewrite cases in deref walk; requires no constant/pointer initializers.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_split_var_copies.c`
- **Purpose:** Expands `copy_deref` on aggregates into leaf-wise copies while preserving wildcard array semantics.
- **Key symbols/config:** recursive `split_deref_copy_instr`, pass callback on `nir_intrinsic_copy_deref`.
- **Dependencies:** NIR builder + GLSL type classification.
- **Integration role:** Prepares copy operations for later lowering/optimization without fully flattening variable types.
- **Risks:** Recursive expansion can increase IR size; assumes type parity between src/dst derefs.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_split_vars.c`
- **Purpose:** Multi-pass variable reshaping: struct splitting, array splitting by usage, and vector/array shrinking.
- **Key symbols/config:** `nir_split_struct_vars`, `nir_split_array_vars`, `nir_shrink_vec_array_vars`; complex-use detection; fixed-point propagation for copy compatibility.
- **Dependencies:** NIR deref analysis, builder, sets/hash tables, scalar range/upper-bound helpers.
- **Integration role:** Aggressive IR compaction/legalization before lower-level backend stages.
- **Risks:** High algorithmic complexity and many edge cases (wildcards, indirects, OOB behavior assumptions, copy coupling); misanalysis can drop needed components/elements.
- **Study notes:** Treat as three distinct passes sharing utility logic rather than one monolith.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_stub.c`
- **Purpose:** Stubbed `nir_print_shader` implementation.
- **Key symbols/config:** empty `nir_print_shader`.
- **Dependencies:** `nir.h`, `stdio.h`.
- **Integration role:** Build/link placeholder for configurations that omit full printer support.
- **Risks:** Silent no-op can hide expected debug output.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_sweep.c`
- **Purpose:** Mark-and-sweep memory compaction for NIR object graph.
- **Key symbols/config:** `nir_sweep`, recursive sweep helpers for constants/vars/CF/functions, GC live marking, metadata reset.
- **Dependencies:** NIR IR traversal, ralloc ownership moves, GC context APIs, printf metadata structs.
- **Integration role:** Post-pass/post-compile memory cleanup; safe to run multiple times.
- **Risks:** Assumes traversal reaches all live attachments; asserts about loop continue-construct absence and structure consistency.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_tcs_info.h`
- **Purpose:** Defines tessellation-control-shader summary info structure and gather API.
- **Key symbols/config:** `nir_tcs_info` bitmasks/flags (`patch_outputs_*`, `tess_levels_*`, barrier/discard/effective-level flags), `nir_gather_tcs_info`.
- **Dependencies:** shader enums and NIR defines.
- **Integration role:** Analysis result carrier for passes needing TCS synchronization/tess-level behavior facts.
- **Risks:** Consumers must respect precise flag semantics (e.g., “defined by all invocations” vs “only invocation 0”).

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_to_lcssa.c`
- **Purpose:** Converts loop regions to LCSSA by inserting exit phis for defs used outside loops.
- **Key symbols/config:** `nir_convert_to_lcssa`, per-loop state, optional invariant skipping (`skip_invariants`, `skip_bool_invariants`), loop-exit phi creation.
- **Dependencies:** block index metadata, CFG traversal, invariance analysis helpers.
- **Integration role:** Canonicalization step enabling later loop opts and simpler SSA reasoning.
- **Risks:** Invariance classification correctness is critical; relies on structured-loop assumptions (no continue-construct in specific paths).

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_trivialize_registers.c`
- **Purpose:** Ensures `load_reg`/`store_reg` forms are “trivial” to avoid expensive hazard checks in instruction selection.
- **Key symbols/config:** `nir_trivialize_registers`, `trivialize_loads`, `trivialize_stores`, `isolate_store`, store-tracking maps by register component.
- **Dependencies:** NIR reg intrinsics, builder moves, bitsets/hash tables.
- **Integration role:** Pre-backend cleanup pass for register-based lowering/codegen paths.
- **Risks:** Intentional copy insertion can inflate IR; correctness depends on careful handling of WAR/RAW/WAW and indirect-reg exclusions.

