# Research: sources/graphics/mesa/src/imagination/vulkan/rogue/pvr_dump_csb.c

Source group: `group-021451-c1209da4f09f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/imagination/vulkan/rogue/pvr_blit.c`

- Purpose: records Vulkan transfer-style commands (blit/copy/resolve/clear/fill/update) as `pvr_transfer_cmd` objects for Rogue backend execution.
- Important symbols/config:
  - `PVR_MAX_TRANSFER_SIZE_IN_TEXELS` limits per-transfer rectangle chunking for buffer copy/fill path.
  - `PVR_RESOLVE_DEFAULT` and per-source `resolve_op` drive resolve behavior.
  - Core setup helpers: `pvr_setup_transfer_surface()`, `pvr_setup_buffer_surface()`, `pvr_setup_surface_for_image()`.
  - Format adaptation helpers: `pvr_get_raw_copy_format()`, `pvr_get_copy_format()`, `pvr_get_copy_or_resolve_format()`.
  - Main Vulkan entrypoints: `pvr_rogue_CmdBlitImage2`, `CmdCopyImage2`, `CmdCopyBufferToImage2`, `CmdCopyImageToBuffer2`, `CmdClearColorImage`, `CmdClearDepthStencilImage`, `CmdCopyBuffer2`, `CmdFillBuffer`, `CmdUpdateBuffer`, `CmdResolveImage2`, `CmdClearAttachments`.
- Dependencies:
  - Internal: command buffer/job plumbing (`pvr_cmd_buffer.h`, `pvr_job_transfer.h`), image layout math (`pvr_image.h`), clear/static clear helpers (`pvr_clear.h`), CSB emission and pass info (`pvr_csb.h`, `pvr_pass.h`).
  - Utility/Vulkan: format/block helpers (`vk_format.h`, `util_format_*`), allocator/error helpers (`vk_alloc.h`, `vk_command_buffer_set_error`).
- Integration role:
  - Sits at the Vulkan API boundary and translates region/layer/depth/aspect semantics into backend transfer commands via `pvr_arch_cmd_buffer_add_transfer_cmd()`.
  - Bridges graphics clears (`CmdClearAttachments`) with static clear pipeline setup in `pvr_clear.c` and deferred-clear fallback paths.
- Risks/edge cases:
  - High command count/perf pressure from per-slice/per-layer allocations (`TODO` notes mention batching).
  - Heavy reliance on asserts/spec invariants (layer/aspect/size assumptions); release behavior differs from debug assertions.
  - Complex compressed/planar/depth-stencil format remapping paths are correctness-sensitive.
  - `dst_align` in `pvr_cmd_copy_buffer_region()` is computed with `src_offset`; worth verifying this is intentional.
  - RTA clear fallback (no `gs_rta_support`) introduces deferred/unbound-clear complexity.
- Study notes:
  - Trace one full path end-to-end: API call → surface setup → transfer command queueing.
  - Focus on DS merge flags (`PVR_TRANSFER_CMD_FLAGS_DSMERGE`, `PICKD`, `FILL`) and when they are set.
  - Review 3D twiddled handling (`z_position` vs `depthPitch` address stepping) for copy/blit correctness.

### `sources/graphics/mesa/src/imagination/vulkan/rogue/pvr_clear.c`

- Purpose: builds and owns static clear rendering infrastructure (PPP templates, USC/PDS programs, VDM words), plus helper upload/packing functions used by clear command recording.
- Important symbols/config:
  - `PVR_STATIC_CLEAR_PDS_STATE_COUNT` + static assert guard PPP PDS state layout assumptions.
  - Template initialization: `pvr_device_setup_graphics_static_clear_ppp_templates()` across aspect combinations.
  - Emission path: `pvr_emit_ppp_from_template()`.
  - Device lifecycle: `pvr_device_init_graphics_static_clear_state()` / `pvr_device_finish_graphics_static_clear_state()`.
  - Clear-attach shader generation/upload: `pvr_device_init_clear_attachment_programs()`.
  - PDS helpers: `pvr_pds_clear_vertex_shader_program_*`, including RTA variant with instance-id iteration.
  - VDM packing: `pvr_pack_clear_vdm_state()`.
- Dependencies:
  - Hardware defs and CSB packing (`rogue_hw_utils`, `pvr_csb_*`).
  - Compiler/precompiled shader data (`pco_data.h`, `pco_uscgen_programs.h`, `pco_usclib_common`).
  - Memory/upload utilities (`pvr_gpu_upload_*`, BO suballoc, `vk_alloc`).
- Integration role:
  - Provides reusable static GPU state consumed at command-record time by clear paths in `pvr_blit.c` (`pvr_clear_attachments`, render-init clears).
  - Encapsulates hardware-specific clear draw programming so higher-level clear code can stay mostly semantic.
- Risks/edge cases:
  - Multiple hard-coded assumptions called out by TODOs (alignment, fixed output register sizing, dedup opportunities).
  - Feature-gated behavior (`gs_rta_support`) changes code/data upload and instance handling paths.
  - Large multi-step init with manual unwind; correctness depends on precise cleanup ordering.
- Study notes:
  - Map each template bit (`COLOR/DEPTH/STENCIL`) to emitted ISP/PDS/PPP state.
  - Compare non-RTA and RTA PDS upload flows to understand per-rect/per-layer cost.
  - Verify how `vs_output_size_in_bytes` and `layer_count` propagate into `pvr_pack_clear_vdm_state()`.

### `sources/graphics/mesa/src/imagination/vulkan/rogue/pvr_dump_csb.c`

- Purpose: decodes and prints Rogue control stream buffers (CDMCTRL/VDMCTRL/PPP) for debugging, with structured field dumps plus raw hexdump.
- Important symbols/config:
  - Context stack helpers: `pvr_dump_csb_ctx_push/pop`, block ctx push/pop/take macros.
  - Block decoders for each stream type (compute `CDMCTRL_*`, graphics `VDMCTRL_*`, nested `PPP` state blocks).
  - Recursive/nested buffer decode via `print_sub_buffer()` using BO lookup and optional expected sizes.
  - Top-level entry: `pvr_csb_dump()`.
- Dependencies:
  - Dump framework (`pvr_dump*`), BO lookup/store (`pvr_bo_store_lookup`, `pvr_bo_list_dump`), packed command enums/unpackers (`pvr_csb.h`, enum helper tables).
  - Device/heaps for address rebasing when printing PDS/PPP sub-buffers.
- Integration role:
  - Pure diagnostics layer; validates/inspects command streams generated by rendering/transfer paths (including clear/blit code above).
  - Useful for correlating driver state emission with hardware packets and memory addresses.
- Risks/limitations:
  - Multi-buffer CSB dumping is not implemented; only first BO is decoded.
  - Many sub-buffer sizes are unknown when code/data disassembly isn’t available (`FIXME` paths).
  - Decode robustness depends on header-presence bits; malformed streams can cause ambiguity/errors (explicitly reported).
- Study notes:
  - Start with `dump_first_buffer()` dispatch, then follow per-block discriminant parsing.
  - Use PPP decode path (`print_ppp_buffer`) to understand how template emissions appear on the wire.
  - Keep an eye on “not fatal” missing-BO handling in `print_sub_buffer()`; dumps may continue with partial fidelity.

