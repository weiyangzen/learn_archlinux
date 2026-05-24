# Research: sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_blend_equation_advanced.c

Source group: `group-020842-0ce45e60368e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_linker.c`

- **Purpose**
  - Main NIR-based GLSL/SPIR-V linker implementation for Mesa GL: intrastage merge, interstage validation, lowering, optimization, resource construction, and final link-time checks.

- **Important symbols / configuration**
  - Entry points: `gl_nir_link_glsl()`, `gl_nir_link_spirv()`.
  - Core optimizer: `gl_nir_opts()` (iterative NIR pass pipeline).
  - Pre-link pipeline: `preprocess_shader()`, `prelink_lowering()`, `gl_nir_lower_optimize_varyings()`.
  - Validation helpers for stage/layout rules: `link_*_layout_qualifiers`, `validate_*_shader_executable`, `cross_validate_globals/uniforms`.
  - Resource APIs: `nir_build_program_resource_list()`, `add_shader_variable()`, explicit-location reservation helpers.
  - Feature toggles/caps heavily used: `gl_constants`, `gl_extensions`, `pipe_screen` caps/options, per-stage compiler options.

- **Dependencies**
  - NIR core + many NIR passes (`nir_opt_*`, IO lowering, deref lowering, clip/cull merges, explicit IO transforms).
  - GL linker helpers in sibling modules (`gl_nir_link_varyings`, uniform block/link util, atomic/xfb resource assigners).
  - Mesa core shader/program metadata structures and stage enums.

- **Integration role**
  - Orchestrates the full GL program link lifecycle and feeds cleaned, validated, stage-linked NIR into later driver/backend compilation.
  - Central coordination point for spec compliance across GLSL versions, ES vs desktop, separable vs monolithic programs, mesh/task pipelines.

- **Risks / fragility**
  - Highly order-sensitive pass sequencing; small reorderings can break semantics or validation.
  - Large matrix of stage/spec special-cases (tess/geom/mesh/compute/ES rules) increases regression risk.
  - Many early exits on `LinkStatus` and implicit side effects on `nir->info`; easy to miss when modifying flow.
  - Resource name/location logic (struct/array recursion, named interface blocks, explicit locations) is correctness-critical.

- **Study notes**
  - Read top-down by phases: intrastage combine -> semantic validation -> interstage validation -> lowering/optimization -> uniform/resource linking.
  - Track `prog->data->LinkStatus` transitions and where errors/warnings are emitted.
  - Map each helper to spec rule comments (many are documented inline with quoted spec text).

---

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_linker.h`

- **Purpose**
  - Public interface for GL NIR linker subsystem.

- **Important symbols / configuration**
  - `struct gl_nir_linker_options { bool fill_parameters; }`.
  - Main APIs: `gl_nir_link_glsl`, `gl_nir_link_spirv`, `gl_nir_link_uniforms`, `gl_nir_link_varyings`, resource builders, atomic/xfb assignment, validation helpers.
  - Utility macro: `nir_foreach_gl_uniform_variable(...)`.

- **Dependencies**
  - Forward declarations from GL core, NIR, and Gallium (`pipe_screen`).

- **Integration role**
  - Contract boundary used by other Mesa linker/compiler units; keeps call graph centralized around linker entry points.

- **Risks**
  - API drift risk: declaration/definition mismatch (including parameter naming typo `rebuild_resourse_list`) can propagate confusion.
  - Broad surface area means header stability is important for cross-module builds.

- **Study notes**
  - Use this file as a map of linker subcomponents and ownership boundaries before diving into `.c` implementations.

---

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_atomics.c`

- **Purpose**
  - Lowers atomic-counter deref intrinsics (`*_deref`) into index/offset-based intrinsics expected by lower layers/backends.

- **Important symbols / configuration**
  - Core lowering: `lower_deref_instr()`.
  - Driver-facing pass entry: `gl_nir_lower_atomics(shader, shader_program, use_binding_as_idx)`.
  - Option-sensitive behavior: `shader->options->lower_atomic_offset_to_range_base`.
  - Index source choice: binding-based vs `UniformStorage`-based (`use_binding_as_idx`).

- **Dependencies**
  - NIR builder/deref APIs, GL uniform metadata (`UniformStorage`), atomic counter layout constants.

- **Integration role**
  - Converts high-level atomic variable accesses into backend-friendly addressing early enough for later IO/legalization passes.

- **Risks**
  - Assumes uniform location metadata is valid and synchronized with `UniformStorage`.
  - Cannot lower atomics passed as function args (explicitly skipped).
  - Array offset math correctness is critical; mistakes corrupt counter addressing.

- **Study notes**
  - Follow intrinsic opcode mapping first, then trace offset accumulation loop over deref chain.

---

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_blend_equation_advanced.c`

- **Purpose**
  - Implements advanced blend equation lowering in fragment shaders by synthesizing blend math in NIR and using FB fetch + mode uniform.

- **Important symbols / configuration**
  - Entry point: `gl_nir_lower_blend_equation_advanced(nir_shader *sh, bool coherent)`.
  - Synthetic variables: `__blend_fb_fetch` output, `gl_AdvancedBlendModeMESA` uniform.
  - Mode dispatch over `pipe_advanced_blend_mode` bitmask (`sh->info.fs.advanced_blend_modes`).
  - Color helpers: `set_lum`, `set_lum_sat`, `blend_*` helpers from `nir_blend_equation_advanced_helper.h`.

- **Dependencies**
  - NIR builder/control-flow generation, blend helper library, fragment output conventions (`FRAG_RESULT_*`), program swizzle macros.

- **Integration role**
  - Used during preprocessing for fragment shaders when advanced blending + FB fetch support is present.

- **Risks**
  - Complex generated control flow and temporary-variable choreography can be brittle.
  - Output-component reconstruction must handle split outputs/location fractions correctly.
  - Assumes prior inlining / single entrypoint form.

- **Study notes**
  - Read in three stages: gather outputs -> compute blended result -> write result back and retag fetch var location.

---

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_buffers.c`

- **Purpose**
  - Lowers UBO/SSBO interface derefs to explicit `index,offset` pointer form (`nir_address_format_32bit_index_offset`) and normalizes bool load/store behavior.

- **Important symbols / configuration**
  - Main pass: `gl_nir_lower_buffers()`.
  - Deref rewrite worker: `lower_buffer_interface_derefs_impl()`.
  - Block resolution helpers: `get_block_array_index()`, `get_block_index_offset()`.
  - Uses `nir_lower_explicit_io()` after initial deref cast rewrite.

- **Dependencies**
  - Linked shader block metadata (`UniformBlocks`, `ShaderStorageBlocks`), stage-specific program info, NIR explicit-IO lowering.

- **Integration role**
  - Bridges high-level block derefs to backend explicit-memory addressing model before codegen.

- **Risks**
  - Name/binding resolution failures hit `UNREACHABLE` (hard failure path).
  - SPIR-V vs GLSL block lookup mode differences (binding vs name) are easy to regress.
  - Bool representation conversion (1-bit NIR vs 32-bit buffer booleans) must remain exact.

- **Study notes**
  - Understand two-phase logic: first rewrite/cast derefs, then rely on generic explicit-IO lowering to finish offsets.

---

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_discard_flow.c`

- **Purpose**
  - Enforces GLSL discard-flow semantics in fragment shaders by tracking discarded lanes and injecting loop breaks/condition rewrites.

- **Important symbols / configuration**
  - Entry: `gl_nir_lower_discard_flow(nir_shader *shader)`.
  - Core recursive walker: `lower_discard_flow(...)`.
  - Global temp variable: `discarded` (`nir_var_shader_temp` bool).
  - Rewrites `terminate/demote` and inserts `break_if(discarded)` around loop/continue paths.

- **Dependencies**
  - NIR control-flow tree traversal, jump/intrinsic rewriting.

- **Integration role**
  - Applied in link flow for GLSL versions where discard-vs-loop behavior requires this normalization.

- **Risks**
  - Control-flow mutation is subtle; must preserve semantics for nested loops/ifs.
  - Assumes loop form without continue constructs (`assert(!nir_loop_has_continue_construct(loop))`).

- **Study notes**
  - Best read as a CFG transform pass: identify discard sites, then ensure discarded lanes stop participating on loop re-entry.

---

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_images.c`

- **Purpose**
  - Lowers `image_deref_*` intrinsics into image intrinsics using explicit index/offset or bindless handles, setting final intrinsic form for backend use.

- **Important symbols / configuration**
  - Entry: `gl_nir_lower_images(nir_shader *shader, const struct pipe_caps *caps, bool bindless_only)`.
  - Worker: `lower_instr(...)`.
  - Bindless behavior governed by variable mode/bindless flag and `caps->glsl_bindless_handles_are_32bit`.
  - Optional range-base mode via shader option `lower_image_offset_to_range_base`.

- **Dependencies**
  - NIR image intrinsic rewrite helpers, Gallium caps, deref offset builder.

- **Integration role**
  - Standardizes image accesses before deeper IO/optimization passes and backend legalization.

- **Risks**
  - Correct bindless/non-bindless classification is critical.
  - Range-base + offset encoding must match backend expectation.
  - `bindless_only` mode can leave some ops untouched by design; caller ordering matters.

- **Study notes**
  - Focus on source operand rewrite and intrinsic-type switch (`bindless` vs `default`) as the pass’s core effect.

---

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_named_interface_blocks.c`

- **Purpose**
  - Flattens named interface block instances into plain per-field variables, enabling existing DCE/packing logic without block-instance indirection.

- **Important symbols / configuration**
  - Public entry: `gl_nir_lower_named_interface_blocks(struct gl_shader_program *prog)`.
  - Internal pipeline:
    1. Create flattened vars and namespace map.
    2. Rewrite derefs (`flatten_named_interface_derefs`).
    3. Mark original block vars as temps for elimination and adjust compact flags.
  - Handles shader in/out and pixel-local modes; preserves key layout/interpolation/xfb metadata on new vars.

- **Dependencies**
  - NIR deref path APIs, GLSL type introspection, Mesa hash table utilities.

- **Integration role**
  - Runs after interface validation; transforms representation so downstream optimization/link steps operate on canonical per-variable IO.

- **Risks**
  - Deref-path rewriting across arrays/struct nesting is easy to break.
  - Metadata transfer completeness (location/component/xfb/interpolation/per_primitive/etc.) is correctness-sensitive.
  - Naming/keying in `interface_namespace` must remain collision-safe by mode+block+instance+field scheme.

- **Study notes**
  - Keep the three-pass mental model; verify that rewritten derefs target newly created vars and that old block vars become removable.

