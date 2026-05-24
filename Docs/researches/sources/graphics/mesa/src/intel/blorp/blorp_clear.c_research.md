# Research: sources/graphics/mesa/src/intel/blorp/blorp_clear.c

Source group: `group-021462-038c267d06eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/blorp/blorp.c`

- **Purpose**: Core BLORP runtime plumbing. It maps BLORP ops/shader types to names/telemetry enums, initializes/tears down `blorp_context` and `blorp_batch`, builds normalized `blorp_surface_info`, and implements HiZ aux operations dispatch (`blorp_hiz_op`).
- **Important symbols/configuration**:
  - `blorp_op_to_intel_measure_snapshot`, `blorp_op_to_name`: op-to-metadata/string mapping tables.
  - `blorp_init` / `blorp_finish`, `blorp_batch_init` / `blorp_batch_finish`: lifecycle hooks.
  - `blorp_surface_info_init`: key surface/view setup, aux wiring, tile-offset handling, and unpadded-source page bounds (`page_base/page_limit`).
  - `blorp_hiz_op`: maps `ISL_AUX_OP_*` to BLORP HiZ ops, enforces 8x4 alignment, applies gen-specific assertions/workarounds, then calls `blorp->exec`.
- **Dependencies**: `blorp_priv.h`, ISL surface/format/view model, device info (`intel_device_info`), utility math helpers, driver callback `get_surface_address`.
- **Integration role**: Shared foundation used by blit/copy/clear paths before backend-specific emit/compile; normalizes surface state regardless of render vs compute execution.
- **Risks/edge cases**:
  - Heavy reliance on `assert` for invariants (levels/layers, tiling constraints, aux expectations); release behavior depends on callers being correct.
  - Gen-specific HiZ rules (esp. gfx8/9 ambiguate with nonzero LOD) can silently fail if upstream constraints drift.
  - Unpadded source path requires correct address alignment semantics from driver callback.
- **Study notes**:
  - `tile_x_sa/tile_y_sa` logic is central: BLORP often expands logical surface extents and compensates in shader coordinates instead of using HW X/Y offsets.
  - HiZ op path is per-layer and mutates `params` repeatedly; useful for tracing layer-related bugs.

---

## `sources/graphics/mesa/src/intel/blorp/blorp.h`

- **Purpose**: Public BLORP API contract and shared data model.
- **Important symbols/configuration**:
  - Enums: `blorp_op`, `blorp_batch_flags`, `blorp_filter`, `blorp_dynamic_state`.
  - Core structs: `blorp_context`, `blorp_batch`, `blorp_surf`, `blorp_address`, `blorp_config`.
  - Driver callback vtable in `blorp_context`: shader cache/upload, dynamic-state upload, GPU address resolve, execution entrypoint.
  - API entrypoints: blit/copy/clear/depth-stencil/HiZ/CCS/MCS ops plus support-query helpers (`*_supports_compute`, `*_supports_blitter`).
- **Dependencies**: ISL types (`isl_surf`, formats, swizzles, aux usage/op), NIR shader forward type, backend compilers (`brw_compiler`, `elk_compiler`).
- **Integration role**: Boundary between generic BLORP logic and driver/backend implementation; all command paths flow through these types and callbacks.
- **Risks/edge cases**:
  - Mis-set batch flags can fundamentally change execution path (render vs compute vs blitter) and usage bits.
  - `blorp_surf` allows subtle combinations (aux, clear-color indirection, tile offsets) that require strict caller discipline.
- **Study notes**:
  - `blorp_batch_isl_copy_usage()` is a compact but important policy function for deciding ISL usage flags based on batch mode.
  - Header makes BLORP intentionally backend-agnostic; real hardware behavior is deferred to callbacks and per-backend compile logic.

---

## `sources/graphics/mesa/src/intel/blorp/blorp_blit.c`

- **Purpose**: Main implementation for BLORP blit/copy/buffer-copy, including NIR shader generation, format handling, tiling/MSAA coordinate transforms, and hardware-limit splitting/shrinking.
- **Important symbols/configuration**:
  - Shader build pipeline: `blorp_build_nir_shader`, `blorp_get_blit_kernel_fs/cs`.
  - Coordinate/tiling/MSAA transforms: `blorp_nir_encode_msaa`, `blorp_nir_decode_msaa`, `blorp_nir_retile_y_to_w`, `blorp_nir_retile_w_to_y`.
  - Sampling/conversion helpers: `blorp_nir_txf[_ms/_buf]`, `blorp_nir_tex`, `blorp_nir_combine_samples`, `bit_cast_color`, `convert_color`, swizzle helpers.
  - Surface redescription helpers: `blorp_surf_convert_to_single_slice`, `blorp_surf_convert_to_single_level_tile`, `blorp_surf_retile_w_to_y`, `blorp_surf_convert_to_uncompressed`, format scaling (`format_scale_copy`).
  - Execution orchestration: `try_blorp_blit`, `do_blorp_blit`, split/shrink machinery and support checks (`blorp_blit_supports_compute`, `blorp_copy_supports_blitter`).
- **Dependencies**: NIR builder/intrinsics, ISL layout/tiling/query helpers, Intel device-gen checks, BLORP compiler/cache callbacks, auxiliary compression semantics (CCS/MCS/HiZ).
- **Integration role**: Largest “policy + implementation” layer translating high-level copy/blit requests into valid GPU operations across many generations and surface layouts.
- **Risks/edge cases**:
  - High complexity from many conditional paths (gen, aux mode, tiling, MSAA, format class) increases regression risk.
  - Split-blit and surface-shrink logic mutates coordinates/surfaces dynamically; precision/rounding bugs can become off-by-one artifacts.
  - Format reinterpretation/bit-cast paths depend on strict bpb/channel-layout assumptions.
  - Unpadded source workaround (`BLORP_BATCH_SRC_UNPADDED`) relies on accurate overfetch/page-bound calculations.
- **Study notes**:
  - Start debugging from `try_blorp_blit` and `blorp_build_nir_shader`: they encode most decision branches.
  - The long comments are effectively a spec for BLORP’s coordinate-space emulation; they are essential for understanding W/Y tiling and IMS/MSAA remapping.
  - `do_blorp_blit` is the fallback reliability layer when hardware size limits are exceeded.

---

## `sources/graphics/mesa/src/intel/blorp/blorp_brw.c`

- **Purpose**: Intel `brw` backend binding for BLORP shader compilation and backend-specific lowering.
- **Important symbols/configuration**:
  - Backend compile entrypoints: `blorp_compile_fs_brw`, `blorp_compile_vs_brw`, `blorp_compile_cs_brw`.
  - NIR lowering passes: `lower_load_uniform`, `lower_base_workgroup_id`, plus BRW CS lowering passes.
  - Debug capture: `blorp_debug_archiver_open` (gated by `DEBUG_MDA` + `DEBUG_BLORP`).
  - Layered clear helper VS generation: `blorp_params_get_layer_offset_vs_brw`.
  - Initialization wiring: `blorp_init_brw` sets compiler callbacks in `blorp->compiler`.
- **Dependencies**: BRW compiler APIs, BRW NIR preprocess/lower passes, Intel debug archiver, BLORP NIR helpers.
- **Integration role**: Concrete backend implementation of the abstract compile hooks declared in BLORP core; without this, BLORP cannot produce executable kernels for BRW.
- **Risks/edge cases**:
  - Uniform-loading lowering diverges for newer compute (`verx10 >= 125`) via indirect shader data; backend mismatch can break push/indirect constants.
  - Layer-offset VS depends on FS varying count (`num_varying_inputs`) and must stay synchronized with FS interface assumptions.
- **Study notes**:
  - Good file for tracing how BLORP NIR becomes BRW binaries and where debug artifacts are generated.
  - CS path has the densest backend-specific lowering; useful when compute BLORP behavior diverges from render path.

---

## `sources/graphics/mesa/src/intel/blorp/blorp_clear.c`

- **Purpose**: Implements color/depth/stencil clear, fast clear, HiZ clear, CCS/MCS resolve/ambiguate, and clear-kernel generation (FS/CS).
- **Important symbols/configuration**:
  - Kernel builders: `blorp_params_get_clear_kernel_fs/cs`, unified `blorp_params_get_clear_kernel`.
  - Fast-clear geometry policy: `get_fast_clear_rect` with extensive generation-specific alignment/scaledown rules.
  - Core clear entrypoints: `blorp_fast_clear`, `blorp_clear`, `blorp_clear_depth_stencil`, `blorp_hiz_clear_depth_stencil`, `blorp_clear_attachments`.
  - Aux maintenance ops: `blorp_ccs_resolve`, `blorp_ccs_ambiguate`, `blorp_mcs_partial_resolve`, `blorp_mcs_ambiguate`.
- **Dependencies**: ISL aux semantics/formats/tiling, NIR builder, Intel device info/debug, BLORP shader compile/upload helpers.
- **Integration role**: Clear/resolve control-plane for BLORP; handles many hardware quirks and decides when to use shader/batch tricks for correctness/perf.
- **Risks/edge cases**:
  - Fast-clear restrictions are highly generation- and tiling-dependent; wrong rectangle alignment can produce partial or incorrect clear state.
  - Special format handling (`R9G9B9E5`, `L8_UNORM_SRGB`, `A4B4G4R4`, RGB-as-red emulation) is easy to regress.
  - Multiple fallback paths for stencil and aux operations require tight consistency with surface redescription helpers.
- **Study notes**:
  - `get_fast_clear_rect` is the key reference for clear rectangle math and should be cross-checked first in fast-clear bugs.
  - CCS/MCS ambiguate/resolve code documents implicit aux-state machine expectations that drivers rely on.

