# Research: sources/graphics/mesa/src/amd/vulkan/radv_video_enc.c

Source group: `group-020778-3e50767634b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vulkan/radv_video_enc.c`

- **Purpose:** Core RADV Vulkan video encode implementation for AMD VCN hardware. It translates Vulkan encode/session control APIs into VCN firmware command streams for H.264, H.265, and AV1.
- **Important symbols/config:**
  - Hardware/fw gating: `radv_init_physical_device_encoder`, `radv_probe_video_encode`, `enc_hw_ver`, `encoder_interface_version`, `RENCODE_V*_FW_INTERFACE_*`.
  - Command packet helpers: `RADEON_ENC_BEGIN/END`, `RADEON_ENC_CS`.
  - Bitstream/header writing primitives: `radv_enc_code_fixed_bits`, `radv_enc_code_ue/se/ns`, `radv_enc_flush_headers`, AV1 OBU helpers.
  - Per-codec setup paths:
    - H.264: `radv_enc_slice_control`, `radv_enc_spec_misc_h264`, `radv_enc_slice_header`, `radv_enc_params_h264`.
    - H.265: `radv_enc_slice_control_hevc`, `radv_enc_spec_misc_hevc`, `radv_enc_slice_header_hevc`, `radv_enc_params_hevc`.
    - AV1: `radv_enc_spec_misc_av1`, `radv_enc_av1_obu_instruction`, `radv_enc_params_av1`, `radv_enc_cdf_default_table`.
  - Rate control/session control: `radv_video_enc_control_video_coding`, `radv_enc_rc_*`, `radv_enc_op_*`.
  - Memory requirements/layout: `radv_video_get_encode_session_memory_requirements`, `radv_video_get_enc_dpb_image`, `dpb_image_sizes`.
- **Dependencies:**
  - Internal RADV subsystems: command stream (`radv_cs`), device memory/buffers/images, query pools, video session state.
  - AMD encode interfaces/constants from `ac_vcn_enc.h` and AV1 default CDF table.
  - Vulkan video structs/extensions (KHR/VALVE encode structs and std header types).
- **Integration role:** This is the encode backend invoked by `radv_CmdEncodeVideoKHR`; it also patches session parameters, answers quality-level property queries, exports encoded session parameter blobs, and computes required memory bindings used by session creation.
- **Risks/fragility points:**
  - Heavy hardware-version branching (`HW_1_2`..`HW_5`) increases regression surface.
  - Manual bit writing and template-instruction assembly are error-prone (alignment/bit counts/order dependencies).
  - Assumptions/fallbacks for app-provided slice/tile data (compat hacks for copied slice arrays) can mask invalid inputs.
  - Many codec/profile/format conditionals; unsupported or partially supported paths can silently degrade behavior.
- **Study notes:**
  - Start from `radv_vcn_encode_video` to understand command emission order.
  - Then trace one codec end-to-end (H.264 easiest), then AV1 (most complex due to OBU/tile/CDF paths).
  - Track differences between `radv_enc_ctx` and `radv_enc_ctx2` (pre-V5 vs V5 context layout).
  - Correlate session control (`radv_video_enc_control_video_coding`) with per-frame encode behavior for RC and quality presets.

### `sources/graphics/mesa/src/amd/vulkan/radv_wsi.c`

- **Purpose:** RADV WSI integration layer: initializes/finalizes Mesa `wsi_device` hooks and provides RADV-specific callbacks for proc lookup, memory ownership, and optional private blit queue selection.
- **Important symbols/config:**
  - `radv_init_wsi` / `radv_finish_wsi`: lifecycle wiring for `pdev->wsi_device`.
  - Callback glue:
    - `radv_wsi_proc_addr` for instance proc resolution.
    - `radv_wsi_set_memory_ownership` for BO residency toggling.
    - `radv_wsi_get_prime_blit_queue` for lazily creating private SDMA/transfer queue (GFX9+, unless `RADV_DEBUG_NO_DMA_BLIT`).
  - Feature flags: `supports_modifiers` (GFX9+), `supports_protected` (from `radv_tmz_enabled`), syncobj fd setup.
- **Dependencies:**
  - Mesa WSI common (`wsi_common.h`, `wsi_device_init/setup_syncobj_fd/finish`).
  - RADV queue/device/instance/physical-device internals and winsys BO residency API.
- **Integration role:** Bridges RADV physical device into cross-platform WSI subsystem; plugs WSI callbacks into Vulkan device presentation/swapchain flow via `pdev->vk.wsi_device`.
- **Risks/fragility points:**
  - Lazy queue creation under mutex must remain race-safe and cleanup-safe.
  - Queue-family mutation (`pdev->num_queues`, `vk_queue_to_radv`) during runtime is subtle and depends on assumptions about queue-family bookkeeping.
  - Behavior changes under debug flags can alter present/blit path performance and diagnostics.
- **Study notes:**
  - Follow call sites of `radv_init_wsi` in physical-device bring-up.
  - Verify how `private_sdma_queue` lifecycle is destroyed elsewhere (not in this file).
  - Check WSI modifier/protected capability propagation into surface/swapchain capability queries.

### `sources/graphics/mesa/src/amd/vulkan/radv_wsi.h`

- **Purpose:** Minimal WSI interface header for RADV physical-device WSI init/shutdown.
- **Important symbols/config:**
  - `RADV_USE_WSI_PLATFORM` macro is enabled when any supported platform define is present (`WAYLAND`, `XCB`, `XLIB`, `DISPLAY`).
  - Public declarations: `radv_init_wsi`, `radv_finish_wsi`.
- **Dependencies:** Includes `radv_physical_device.h`; compile-time platform macros from Vulkan platform headers/toolchain.
- **Integration role:** Compile-time gate and declaration point used by RADV device/instance setup code.
- **Risks/fragility points:** Platform-macro-driven behavior can diverge across build configs; missing expected platform defines can disable WSI paths.
- **Study notes:** Confirm where `RADV_USE_WSI_PLATFORM` is consumed to understand platform-conditional compilation boundaries.

