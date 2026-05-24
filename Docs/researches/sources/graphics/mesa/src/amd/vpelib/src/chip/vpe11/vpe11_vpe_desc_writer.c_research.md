# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe11/vpe11_vpe_desc_writer.c

Source group: `group-020752-121898e47587`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe11/vpe11_cmd_builder.c`
- **Purpose:** Wires VPE11 command-builder vtable and implements the VPE11-specific collaborate-sync command packet emission.
- **Important symbols/configuration:**
  - `vpe11_construct_cmd_builder`: mostly reuses VPE10 builders (`noops`, `vpe_cmd`, `plane_descriptor`) and overrides only `build_collaborate_sync_cmd`.
  - `vpe11_build_collaborate_sync_cmd`: writes 2 dwords:
    - header: `VPE_COLLABORATE_SYNC_CMD_HEADER`
    - payload: `VPE_COLLABORATE_SYNC_DATA_MASK(vpe_priv->collaborate_sync_index)`
  - Advances `cmd_buf` pointers/sizes and increments `collaborate_sync_index` on success.
- **Dependencies:** `vpe_priv`, `vpe_build_bufs`, command macros from `vpe11_command.h`, legacy builders from `vpe10_cmd_builder.h`.
- **Integration role:** Minimal VPE11 delta layer on top of VPE10 command flow; injects collaboration synchronization token into command stream.
- **Risks:**
  - Buffer safety is size-checked, but no explicit alignment/assert checks before casting `cpu_va` to `uint32_t *`.
  - Local variable typo (`collarborate_sync_data`) is harmless but easy to propagate/confuse in maintenance.
  - Sync index rollover behavior is implicit (uint32 wrap), not documented here.
- **Study notes:** Confirms VPE11 strategy of high reuse from VPE10 with narrow feature override.

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe11/vpe11_resource.c`
- **Purpose:** Defines VPE11 capabilities, constructs/destroys hardware resource objects, sets resource callbacks, segment allocation policy, and cached-parameter validation.
- **Important symbols/configuration:**
  - `static struct vpe_caps caps`: central capability table.
    - Geometry limits: input/output up to `16384x16384`, min `1x1`.
    - Pipe/resources: `num_dpp=1`, `num_opp=1`, `num_mpc_3dlut=1`, `num_queue=8`, `num_cdc_be=1`.
    - Format support and scaling bounds (`max_upscale_factor=64000`, downscale `167`, alignments `256`, viewport width `1024`).
    - Color/LUT support: 17^3 LUT sizing (`LUT_BUFFER_SIZE`), shaper/3DLUT DMA caps mostly disabled.
    - Multiple features explicitly off (rotation, DCC, histogram, FROD, alpha blending, etc.).
  - `vpe11_construct_resource`: allocates FE/DPP/MPC/BE/OPP blocks (via VPE10 creators), installs writers/builders, sets function pointers, and marks `internal_hdr_normalization=1`.
  - `vpe11_destroy_resource`: symmetric free of allocated block wrappers.
  - `vpe11_set_num_segments`: caps segment width by line-buffer/taps, aligns segment count to instance count when needed, allocates segment contexts.
  - `vpe11_validate_cached_param`: strict memcmp-based cache validity checks over streams/output state after clipping.
  - `vpe11_setup_check_funcs`: all check hooks delegated to VPE10 implementations.
- **Dependencies:** Heavy reliance on VPE10 modules (`vpec/cdc_fe/dpp/mpc/cdc_be/opp`, writers, checks, math/helpers) plus shared background helpers and VPE11 writer/builder glue.
- **Integration role:** Main VPE11 platform binding layer; exposes chip capabilities and stitches common pipeline logic through function pointers.
- **Risks:**
  - Extensive `memcmp` on structs can be fragile if padding/uninitialized fields exist.
  - Capability table is static and dense; drift vs hardware/firmware expectations is easy if not centrally validated.
  - Error path depends on all partial allocations being compatible with `container_of` free pattern.
  - Segment math depends on `v_taps` and line-buffer assumptions; edge cases need strong test coverage.
- **Study notes:** This file is the best entry point for “what VPE11 can do” and “which behavior is inherited from VPE10 vs overridden.”

## FILE: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe11/vpe11_vpe_desc_writer.c`
- **Purpose:** Initializes VPE11 descriptor-writer vtable and defines VPE11 descriptor stream header emission.
- **Important symbols/configuration:**
  - `vpe11_construct_vpe_desc_writer`: only `init` is VPE11-specific; `add_plane_desc`, `add_config_desc`, and `complete` reuse VPE10 implementations.
  - `vpe11_vpe_desc_writer_init`:
    - Initializes writer state (`base_cpu_va/gpu_va`, `buf`, counters/flags/status).
    - Requires 1 dword space, writes `VPE_DESC_CMD_HEADER(cd)`.
    - Advances buffer pointers and remaining size.
- **Dependencies:** Shared writer struct/contracts, VPE10 descriptor append/completion logic, VPE11 command header macro.
- **Integration role:** Entry-point packet/header adaptation for VPE11 descriptor command format while preserving mature VPE10 descriptor assembly flow.
- **Risks:**
  - Only overflow is checked; no explicit validation of `cd` range in this layer.
  - Correctness of downstream descriptors depends on VPE10 writer behavior and consistent buffer accounting across mixed-version functions.
- **Study notes:** Another thin VPE11 shim pattern; useful for mapping exact chip-specific packet header differences.

