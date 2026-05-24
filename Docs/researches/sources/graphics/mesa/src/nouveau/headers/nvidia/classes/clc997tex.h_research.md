# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc997tex.h

Source group: `group-021685-6a470ec5239c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc997tex.h`
- **Purpose:** Auto-generated register/bitfield map for NVIDIA texture headers and sampler state (`NVC997_*`), covering descriptor layouts for blocklinear, blocklinear+color-key, 1D buffer, pitch, and pitch+color-key.
- **Important symbols/configuration:**  
  `NVC997_TEXHEAD_*_COMPONENTS_SIZES_*` (format enum set, including uncompressed, BCn, ETC2/EAC, ASTC, depth/stencil);  
  per-channel numeric type fields (`*_R/G/B/A_DATA_TYPE_*`);  
  channel swizzles (`*_X/Y/Z/W_SOURCE_*`);  
  addressing and layout fields (`*_ADDRESS_*`, `*_GOBS_PER_BLOCK_*`, `*_TILE_WIDTH_IN_GOBS`, `*_TEXTURE_TYPE_*`);  
  sampling quality knobs (`*_MIP_LOD_BIAS`, `*_MAX_ANISOTROPY`, `*_MIN_LOD_CLAMP`, spread/quality fields);  
  sampler words `NVC997_TEXSAMP0..7` (wrap modes, compare func, filters, LOD clamp, border colors).
- **Dependencies:** Relies on bitfield macros like `MW(high:low)` and `x:y` encodings defined elsewhere in the NVIDIA header stack; no local include besides header guard.
- **Integration role:** Used by nouveau/NVIDIA class packers to build GPU texture descriptors and sampler state words written into command streams or descriptor memory.
- **Risks:** Very high duplication across descriptor variants; easy to set incompatible combinations (format/type/swizzle/layout); many `RESERVED*` bits must remain correct; alias/overlapping semantic enums can cause subtle decode/sampling bugs.
- **Study notes:** Treat each `TEXHEAD_*` family as a separate wire layout selected by `*_HEADER_VERSION_*`; confirm which path (pitch vs blocklinear vs 1D buffer) your callsite emits before mapping fields.

## FILE: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc9b0.h`
- **Purpose:** Method and error definitions for class `NVC9B0_VIDEO_DECODER` (NVDEC-style engine control interface).
- **Important symbols/configuration:**  
  execution/sync primitives (`NVC9B0_EXECUTE`, `SEMAPHORE_A..D`, predication, watchdog, ctx-switch);  
  codec/app routing via `SET_APPLICATION_ID` and `SET_CONTROL_PARAMS_CODEC_TYPE_*` (MPEG/VC1/H264/HEVC/VP9/AV1 etc.);  
  large set of buffer-offset methods for pic setup, luma/chroma refs, codec-specific scratch/prob/filter/history/status buffers;  
  protected/decrypt flows (`PR_*`, `SET_SESSION_KEY`, `SET_CONTENT_KEY`, `DH_KE_*`).
- **Dependencies:** Includes `nvtypes.h`; plain macro register map consumed by pushbuffer builders and firmware interface code.
- **Integration role:** Central contract between driver command submission and decoder firmware/hardware for per-picture setup, bitstream buffers, output surfaces, and signaling.
- **Risks:** Offset-heavy ABI with many codec-specific buffers is fragile; wrong codec/app ID or buffer alignment/size likely maps to listed `*_ERR_*`; security-related methods imply strict sequencing and memory isolation requirements.
- **Study notes:** Read in three passes: engine control methods, per-codec buffer programming block, then error code taxonomy (OS vs codec/parser vs firmware decode errors).

## FILE: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc9b5.h`
- **Purpose:** Method map for `BLACKWELL_DMA_COPY_A` (`NVC9B5`) copy engine class.
- **Important symbols/configuration:**  
  launch control in `NVC9B5_LAUNCH_DMA` (pipelined/non-pipelined, flush, interrupt, semaphore release/reduction, src/dst layout/type, secure/VPR/scrub, payload size);  
  address/geometry programming (`OFFSET_IN/OUT`, pitches, line length/count, origins, block sizes, layers/depth);  
  physical-memory targeting (`SET_SRC_PHYS_MODE`, `SET_DST_PHYS_MODE`) including local FB/sysmem/peer;  
  remap pipeline (`SET_REMAP_CONST_*`, `SET_REMAP_COMPONENTS`);  
  secure copy metadata addresses (auth tag / IV / decrypt compare).
- **Dependencies:** Includes `nvtypes.h`; macros are consumed by low-level DMA copy submission code.
- **Integration role:** Provides GPU-side blit/copy path for linear or blocklinear surfaces, synchronization with semaphores/fences, and optional secure copy operations.
- **Risks:** Bitfield mode interactions are dense (layout/type/remap/secure); mistakes can corrupt memory silently; physical/peer modes increase blast radius; enum aliases in semaphore mode naming can confuse implementation intent.
- **Study notes:** Build a validation matrix for `LAUNCH_DMA` combinations (layout, src/dst type, remap, semaphore mode) and map each to the minimum required setup registers.

## FILE: `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc9b7.h`
- **Purpose:** Method and error definitions for class `NVC9B7_VIDEO_ENCODER` (NVENC-style engine control interface).
- **Important symbols/configuration:**  
  execution/sync primitives mirror decode class (`EXECUTE`, semaphores, predication, watchdog);  
  app selection (`SET_APPLICATION_ID_ID_NVENC_*` for H264/VP8/H265/VP9/AV1/RC/OFS);  
  extensive input/output buffer offset programming for refs/current frame, coloc, bitstream, RC/history/status, AV1/VP9-specific side buffers, task status and per-core tile outputs;  
  encoding behavior in `SET_CONTROL_PARAMS` (subframe mode, RC flags, encryption, debug/stat controls).
- **Dependencies:** Includes `nvtypes.h`; consumed by encode command construction layers.
- **Integration role:** ABI surface for programming per-frame encode jobs and collecting output/statistics across possibly multi-core encode paths.
- **Risks:** Large number of mandatory offsets with codec-dependent meaning; control flag combinations can alter output timing/format; potential header quirk exists (`NVC9B7_SEMAPHORE_D_PAYLOAD_SIZE` appears to overlap bit definitions), so callsites should verify against generator/spec usage.
- **Study notes:** Separate baseline encode path (common buffers + `EXECUTE`) from codec extensions (AV1/VP9 blocks) and from multi-core path (`SET_PER_CORE_*` indexed methods).

