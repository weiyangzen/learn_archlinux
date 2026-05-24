# Research: sources/graphics/mesa/src/amd/vpelib/src/core/vpelib.c

Source group: `group-020762-f45b9cfd33ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/vpelib/src/core/vpelib.c`

**Purpose**
- Core orchestration layer for AMD VPE library lifecycle and command generation.
- Owns `vpe` object creation/destruction, capability/support checks, stream context population (input + virtual streams), and final command buffer emission.

**Important symbols and configuration**
- Lifecycle:
  - `vpe_create`, `vpe_destroy`
  - `vpe_create_engine`, `vpe_destroy_engine`
- Validation/build pipeline:
  - `vpe_check_support` gates all later build operations and caches output/input context.
  - `vpe_build_commands` consumes cached support state and emits HW command + embedded buffers.
  - `ops_support` is a one-shot guard: set true after successful `check_support`, reset false at end of `build_commands`.
- Stream modeling:
  - `populate_input_streams`, `populate_virtual_streams`
  - Virtual stream types: background generation (`VPE_STREAM_TYPE_BG_GEN`) and destination stream for multipass blending (`VPE_STREAM_TYPE_DESTINATION`).
  - `get_required_virtual_stream_count` decides whether synthetic streams are needed.
- Debug/behavior overrides:
  - `override_debug_option` applies only flagged user debug fields.
  - Debug flags can alter functional paths (e.g., `bg_color_fill_only`, `bypass_per_pixel_alpha`, `disable_3dlut_fl`, assert-on-failure).
- Collaboration/predication commands:
  - `verify_collaboration_mode` (IP-level-gated, random sync index seed for 1.1 mode).
  - `vpe_build_set_predication` prepends predication command metadata.
- Utility command builders:
  - `vpe_build_noops`, `vpe_build_timestamp`, `vpe_build_resolve_query`.
  - `vpe_get_optimal_num_of_taps` delegates to DPP capability function.

**Dependencies**
- Heavy dependency on resource layer (`vpe_construct_resource`, `vpe_destroy_resource`, `resource.*` callbacks).
- Uses command builder interface (`cmd_builder`) for actual packet emission.
- Uses color pipeline helpers (`vpe_color_update_*`, background color conversion).
- Uses vector allocator (`vpe_vector_*`) for cached command/config records.
- Uses ASIC/IP capability descriptors (`caps`, IP level parsing, check funcs setup).

**Integration role**
- Sits between client API inputs (`vpe_build_param`) and low-level command packet output.
- Caches validated state from `vpe_check_support` into `vpe_priv`/`output_ctx`, then `vpe_build_commands` materializes command streams.
- Coordinates feature checks across alpha fill, input/output support, tone-map/3DLUT/histogram/blending, segmentation, FROD, geometric scaling.
- Bridges public API objects (`struct vpe`, `struct vpe_engine`) with internal private structs and resource backends.

**Risks / edge cases**
- Stateful API contract: calling `vpe_build_commands` without a successful prior `vpe_check_support` returns not-supported path.
- `ops_support` reset after build can surprise callers expecting reusable support state.
- Collaboration sync index uses `rand()/srand(time)`; nondeterministic and time-seeded behavior.
- Many early-return validation branches; caller must handle partial buffer-size negotiation pattern (`size==0` returns required size).
- Virtual stream insertion changes total stream count; misuse of BG-replace stream ordering/flags yields param-check errors.
- Debug flags can silently bypass safety/quality paths (alpha, LUT, checks), affecting reproducibility.

**Study notes**
- Read this file as a two-phase state machine: `check_support` (validate/cache) -> `build_commands` (emit/reset).
- Track `vpe_priv` fields mutated across phases: `stream_ctx`, `num_*streams`, `output_ctx`, `bufs_required`, `ops_support`.
- For feature debugging, inspect stream-type assignment logic first (`populate_input_streams` + virtual stream population), then resource callback decisions.
- For command-size issues, follow predication offset handling and final used-size recomputation in `vpe_build_commands`.

