# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/si_vpe.h

Source group: `group-021133-a77b4c6176fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/si_vpe.c`
- Purpose: Implements the radeonsi VPE-backed `pipe_video_codec` processor path, including format/color mapping, scaling/blending/HDR setup, VPE command construction, and command submission.
- Important symbols/configuration: `si_vpe_create_processor`, `si_vpe_processor_process_frame`, `si_vpe_construct_blt`, `si_vpe_processor_check_and_build_settins`, `si_vpe_set_tonemap`, `si_vpe_decide_substage_scal_ratios`; env/debug knobs `AMDGPU_SIVPE_LOG_LEVEL`, `AMDGPU_SIVPE_BUF_NUM`, `AMDGPU_SIVPE_HDR_TONEMAPPING`; static HDR defaults table `Color_Parimaries`.
- Dependencies: Gallium/pipe video types (`pipe_vpp_desc`, `pipe_surface`, `pipe_video_buffer`), radeonsi winsys CS APIs (`cs_create`, `cs_add_buffer`, `cs_flush`, fences), VPE library (`vpe_create`, `vpe_check_support`, `vpe_build_commands`), Lanczos adaptor (`generate_lanczos_coeff`), tone-map adaptor/GMLib (`tm_create`, `tm_generate3DLut`, `tm_generate_formatted_3DLut`), util-format helpers (`util_format_is_yuv`, plane count).
- Integration role: Bridges VA/VPP-like process properties into VPE stream/destination descriptors, then emits VPE commands into AMD command submission. Handles regular blit, global-alpha blending (optionally adding dst as background stream), optional HDR tone mapping via 3D LUT, and multi-pass geometric downscale when ratio exceeds `VPE_MAX_GEOMETRIC_DOWNSCALE`.
- Risks and constraints:
  - Capability gaps are hard-fail or skip paths: DCC/meta surfaces unsupported, unsupported formats rejected, fast-scaling flag rejects geometric scaling fallback.
  - Tone-map LUT is cached (`lut_data`) and not recomputed when stream metadata changes (explicit TODO/comment), so dynamic HDR metadata changes can become stale.
  - Reuse logic compares float scaling ratios directly; repeated exact ratios from integer regions are likely stable, but float equality is still brittle in general.
  - Frequent per-blit `cs_flush` is required for current blending behavior but can hurt batching/perf.
  - Fixed embedded buffer size (`VPE_EMBBUF_SIZE`) may limit complex workloads; overflow is checked only against VPE-reported requirement.
- Study notes:
  - Main control flow: `begin_frame` -> `process_frame` -> (`construct_blt` once or geometric multi-pass) -> `end_frame`.
  - Geometric scaling path uses two temporary `pipe_video_buffer`s and alternating surfaces; first pass preserves source semantics, later passes force src format to dst format (`is_geometric_scaling_round`).
  - Color pipeline mapping is centralized in `si_vpe_set_color_space` and `*_maps_*` helpers; useful anchor for validating color-range/primaries/TF behavior.
  - Logging helpers (`SIVPE_*`) are dense and useful for tracing stream setup and VPE build parameters in debug runs.

### FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/si_vpe.h`
- Purpose: Declares VPE processor constants, per-processor state (`struct vpe_video_processor`), Lanczos cache struct, and factory entrypoint `si_vpe_create_processor`.
- Important symbols/configuration: `VPE_STREAM_MAX_NUM`, `VPE_BUFFERS_NUM`, `VPE_EMBBUF_SIZE`, `VPE_LUT_DIM`, `VPE_LUTLF_DIM`, `VPE_FASTLOAD_SIZE`, `VPE_MAX_GEOMETRIC_DOWNSCALE`, `VPE_FENCE_TIMEOUT_NS`; state fields for CS/fences, emb buffers, LUT resources, geometric buffers, and cached scaling coefficients.
- Dependencies: Gallium screen/video codec headers, `vl_defines.h`, and VPE public API header `vpelib/inc/vpelib.h`.
- Integration role: Defines the object layout used by the `.c` implementation to register a Gallium video processor and retain all runtime resources across frame operations.
- Risks and constraints:
  - Fixed-size constants are compile-time policy; mismatches with VPE library evolution can cause runtime failures/perf ceilings.
  - `gm_handle` is an opaque `void *`, so type safety is deferred to adaptor calls.
  - Stream max is set to 2 to support blending scenario despite note about first-gen limitations; behavior depends on runtime VPE support checks.
- Study notes:
  - Use this header as the inventory of persistent state; most lifetime issues in `.c` map directly to members here.
  - Constants in this file govern LUT memory sizing and multi-pass scaling limits, so they are key when auditing quality/performance tradeoffs.

