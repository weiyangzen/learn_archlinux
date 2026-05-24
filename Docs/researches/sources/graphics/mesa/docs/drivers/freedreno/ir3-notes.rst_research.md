# Research: sources/graphics/mesa/docs/drivers/freedreno/ir3-notes.rst

Source group: `group-020590-846b14d17fd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/docs/drivers/freedreno/fdm.rst`

### Purpose
Explains Turnip’s implementation model for `VK_EXT_fragment_density_map` on tiled Adreno GPUs, where selected tiles render at reduced resolution and are later upscaled. Focus is on correctness across multiview, subsampled images, offset extension, bin merging, and LRZ interactions.

### Important symbols/configuration
- Coordinate spaces:
  - Framebuffer space (API-visible logical pixels)
  - GMEM space (`*_WINDOW_OFFSET`, common bin start `b_cs`)
  - Rendering space (rasterization domain after per-tile transform)
  - Subsampled space (physical layout for subsampled images + metadata mapping)
- Core math:
  - Scale `s`, bin start `b_s`, common start `b_cs`, offset `o`
  - Transform: `x' = s * x + o`, with `o = b_cs - s * b_s`
  - Integer/alignment constraints for valid bin starts (`b_s` multiple of `1/s`)
- Key extension/feature interactions:
  - `VK_KHR_multiview`
  - `VK_EXT_fragment_density_map_offset`
  - `VK_VALVE_fragment_density_map_layered`
  - `VK_QCOM_multiview_per_view_viewport`
  - `VK_EXT_custom_resolve`
- Turnip functions called out:
  - `tu_fdm_per_bin_offset` (viewport/scissor/fragcoord transform offset)
  - `tu_bin_offset` (offset extension bin shift computation)
- Hardware/register details:
  - `*_WINDOW_SCISSOR`, `RB_RESOLVE_WINDOW_OFFSET`, `CP_SET_BIN_DATA5`
  - `tile_align_*` alignment constraints
  - a7xx bin merging support
  - a740 LRZ-related scale/offset behavior

### Dependencies
- Vulkan render pass/tile architecture semantics
- Per-view state handling and shader patching/injection paths
- Resolve path choices (GRAS vs resolve engine)
- Subsampled-image metadata and post-pass apron blits
- LRZ hardware behavior differences across GPU generations (a6xx vs a740)

### Integration role
Acts as the conceptual contract for multiple driver subsystems:
- Renderpass/binning setup
- Viewport/scissor patching and shader path decisions
- Resolve/unresolve strategy
- Subsampled image layout + sampling transform metadata
- Multiview compatibility logic
- LRZ enable/disable decisions

### Risks / edge cases
- Per-view scaling impossible when `gl_ViewportIndex` is explicitly written; fallback to conservative minimum `s` harms quality.
- Sampling bleed across bins (linear/bicubic) requires apron handling; wrong apron/layout causes corruption.
- Offset + subsampled layout can overflow attachment bounds unless hybrid/aligned shifting is applied.
- Alignment limits (`tile_align_*`, register alignment) can force less optimal resolve path or LRZ disable.
- First row/column special handling introduces asymmetric behavior and corner-case complexity.
- FDM offset fallback (sampling-only shift) can create visible jitter transitions.

### Study notes
- The document’s main invariant is mapping API-space bins into hardware-visible spaces while preserving per-view correctness.
- Most complexity comes from reconciling one shared hardware bin-origin mechanism (`b_cs`) with per-view scale/offset needs.
- LRZ section is especially critical for generation-specific behavior and why some configurations must disable LRZ.


## FILE: `sources/graphics/mesa/docs/drivers/freedreno/ir3-notes.rst`

### Purpose
Describes IR3 compiler architecture for Adreno 3xx/4xx shader ISA: DAG-based IR, scheduling under explicit pipeline-delay constraints, grouping for register contiguity, and handling of relative addressing/arrays.

### Important symbols/configuration
- External objects:
  - `ir3_shader` (logical shader + variant owner)
  - `ir3_shader_key` (variant key from pipeline/state)
  - `ir3_shader_variant` (compiled HW shader)
  - `ir3_compiler` (frontend + backend passes)
- Core IR nodes:
  - `ir3_block`, `ir3_instruction`, `ir3_register`
  - SSA linkage via `IR3_REG_SSA` and `reg->instr`
- Meta instructions:
  - `input`, `output`, `flow`, `phi`, `collect`, `split`
- Traversal helpers:
  - `foreach_src`, `foreach_src_n`, `foreach_ssa_src`, `foreach_ssa_src_n`
- Relative addressing model:
  - Address dependency captured via `instr->address`
  - Array model via `ir3_array`, `array.id`, `offset`, size metadata
  - Serialization/barriers: `instr->barrier_class`, `IR3_BARRIER_ARRAY_W/R`
- Pass pipeline:
  - Flatten -> Copy Propagation -> Grouping -> Depth -> Scheduling -> Register Assignment (TODO details)

### Dependencies
- Tight coupling to Adreno ISA timing/encoding constraints
- Frontend lowering from TGSI/NIR into IR3 DAG form
- Scheduler correctness depends on accurate delay-slot modeling
- Register assignment depends on earlier grouping/conflict resolution
- Array/indirect accesses depend on address register lifetime control

### Integration role
This is the design map for Freedreno’s shader compiler internals:
- Explains why literal translation fails (pipeline hazards)
- Defines how frontend and backend passes cooperate to make scheduling + RA feasible
- Encodes assumptions used by optimization/legalization passes and by anyone extending IR3 lowering

### Risks / edge cases
- Instruction-latency hazards can break correctness if scheduler/depth modeling is incomplete.
- Grouping conflicts can force extra `mov`; late insertion after scheduling would require extra `nop`s and degrade output.
- Relative GPR writes are constrained (only cat1 `mov` indirect write), introducing extra moves and dependency complexity.
- Address register (`a0.x`) liveness is fragile; multiple concurrent values can invalidate schedules.
- Several sections (`flow`, `phi`, flow control, register assignment) are TODO, so docs are partial and may omit modern behavior.

### Study notes
- The key compiler strategy is “make RA impossible to fail later” by inserting/legalizing structure before scheduling.
- `collect/split` and neighbor links (`left/right`) are central for texture and array contiguity requirements.
- Depth pass ordering is not just perf-oriented; it is foundational for valid hazard-aware scheduling.

