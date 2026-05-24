# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv84_video_bsp.c

Source group: `group-021085-b1ea9565610a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_surface.c`
- **Purpose**: Central surface path for NV50 Gallium: resource copy, clear ops, buffer clears, and blit routing (2D engine vs 3D shader path).
- **Important symbols/config**: `nv50_2d_texture_set`, `nv50_resource_copy_region`, `nv50_clear*`, `nv50_blit*`; 2D format capability bitmasks (`NV50_ENG2D_*`); blitter cache (`struct nv50_blitter`) with lazily built fragment programs; condition-mode toggling around clears/blits.
- **Dependencies**: `nv50_context/resource`, pushbuf macros/register headers (`g80_defs.xml.h`, `g80_texture.xml.h`), NIR builder (`nir_builder`, `pipe_shader_from_nir`), common blit helpers in `nv50_blit.h`.
- **Integration role**: Implements `pipe_context` hooks in `nv50_init_surface_functions`; cooperates with `nv50_transfer.c` M2MF helpers for fast rect copies; consumes texture/sampler setup from `nv50_tex.c` during 3D blits.
- **Risks**: Heavy reliance on hardware-specific register sequences and format-faithfulness checks; many fallback branches (M2MF/ENG2D/ENG3D) increase regression surface; explicit FIXME/TODO notes around MSAA, coordinate adjustments, eng2d limitations.
- **Study notes**: Follow decision tree in `nv50_blit` first, then compare state save/restore in `nv50_blitctx_pre_blit/post_blit`; validate status-bit transitions (`GPU_WRITING/GPU_READING`) for hazard handling.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_tex.c`
- **Purpose**: Texture image control (TIC) and texture sampler control (TSC) creation/validation/binding for graphics + compute stages.
- **Important symbols/config**: `nv50_create_texture_view`, `nv50_validate_tic`, `nv50_validate_tsc`; swizzle mapping via `nv50_tic_swizzle`; MSAA info upload (`nv50_upload_ms_info`); mandatory TSC slot-0 binding workaround for TXF.
- **Dependencies**: `nv50_format_table`, util format descriptors, screen TIC/TSC allocators/locks, `nv50_sifc_linear_u8` from transfer code for uploading descriptors to `txc`.
- **Integration role**: Called by state validation before draw/dispatch; writes TIC/TSC descriptors into shared GPU table BO and binds per-stage handles.
- **Risks**: Descriptor packing has class-dependent behavior (`class_3d > NV50_3D_CLASS`), linear-vs-tiled split paths, and subtle normalized-coordinate/mipmap interactions; aliasing between 3D and compute texture/sampler state requires explicit CP dirties.
- **Study notes**: Track lifecycle: view creation (`id=-1`) → allocation/upload in validate → lock bits set each submit; inspect cache flush triggers (`TIC_FLUSH`, `TSC_FLUSH`, `TEX_CACHE_CTL`).

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_transfer.c`
- **Purpose**: Resource transfer/mapping and copy infrastructure using M2MF/2D engines, including staging BO map/unmap flow.
- **Important symbols/config**: `nv50_m2mf_rect_setup`, `nv50_m2mf_transfer_rect`, `nv50_miptree_transfer_map/unmap`, `nv50_sifc_linear_u8`, `nv50_m2mf_copy_linear`, `nv50_cb_push`.
- **Dependencies**: `nv50_context`, format block helpers, pushbuf/bufctx references, `nv50_transfer.h` rectangle metadata.
- **Integration role**: Backend for texture transfer API and internal copies; also used by surface/resource copy paths and constant-buffer update fast path.
- **Risks**: 64K-boundary workaround forces eng2d for some tiled RGBA32 cases; chunked line-copy loops and offset arithmetic are sensitive; asynchronous writeback handled via `nouveau_fence_work`, so lifetime bugs are possible if sequencing changes.
- **Study notes**: Compare eng2d fallback (`nv50_2d_transfer_rect`) vs native M2MF for correctness/perf tradeoffs; verify base/offset handling when BO offset differs from resource address.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_transfer.h`
- **Purpose**: Shared transfer rectangle descriptor and setup declaration.
- **Important symbols/config**: `struct nv50_m2mf_rect` fields (`base/pitch/width/height/z/tile_mode/cpp`) encode enough for linear or tiled copies.
- **Dependencies**: `pipe/p_state.h`, nouveau BO types (via included users).
- **Integration role**: Contract between surface copy code and transfer implementation.
- **Risks**: Compact struct with mixed widths (`uint16_t` and `uint32_t`) can hide overflow/packing assumptions.
- **Study notes**: Treat this as the canonical geometry/memory representation for copy engines in nv50 driver code.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_vbo.c`
- **Purpose**: Vertex array state creation/validation and draw submission (arrays, indexed, inline user indices, stream-output draw).
- **Important symbols/config**: `nv50_vertex_state_create`, `nv50_vertex_arrays_validate`, `nv50_draw_vbo`; format fallback conversion via `translate`; user-buffer upload/push heuristics (`vbo_fifo`, `vbo_push_hint`); primitive restart and index-bias programming.
- **Dependencies**: Gallium draw utilities, translate module, nv50 query/state/resource subsystems, pushbuf packet helpers.
- **Integration role**: Main draw path bridge from Gallium draw info to NV50 3D commands; coordinates vertex/constant/texture coherence flushes before draw.
- **Risks**: Many performance-sensitive branches (push vs upload vs GPU fetch), implicit synchronization for GPU-written index/VBO data, per-instance/user-buffer bounds logic; legacy hardware differences (pre-NVA0 streamout behavior) complicate correctness.
- **Study notes**: Start at `nv50_draw_vbo` control flow; inspect `nv50_vertex_arrays_validate` for state programming diff logic and constant-attribute handling.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv50_winsys.h`
- **Purpose**: NV50-specific winsys helpers/macros for bufctx residency, subchannel/method encoding, and packet helpers.
- **Important symbols/config**: `BCTX_REFN*` macros, `NV50_3D/NV50_2D/NV50_M2MF/NV50_CP` method wrappers, `NV50_FIFO_PKHDR*`, `BEGIN_NL50`, `nouveau_bo_memtype`.
- **Dependencies**: nouveau winsys/buffer headers, pipe defines.
- **Integration role**: Shared low-level glue used by most NV50 driver C files for command emission.
- **Risks**: Macro-heavy API can obscure side effects and make misuse hard to detect; packet-size assumptions rely on `NV04_PFIFO_MAX_PACKET_LEN`.
- **Study notes**: Understanding these macros is prerequisite for reading all pushbuf command sequences in this driver.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv84_video.c`
- **Purpose**: NV84 video decode frontend (H.264 + MPEG-1/2) and NV12 video-buffer allocation/capability exposure.
- **Important symbols/config**: firmware loaders (`nv84_load_*`), decoder creation (`nv84_create_decoder`), profile/cap checks (`firmware_present`, `nv84_screen_get_video_param`), custom interlaced NV12 buffer packing.
- **Dependencies**: `nv84_video.h`, Gallium video APIs, firmware files under `/lib/firmware/nouveau/*`, nv50 clear path for buffer initialization.
- **Integration role**: Wires codec callbacks (`decode_bitstream`, `begin/end_frame`, macroblock path), creates BSP/VP channels/pushbufs, allocates decode work buffers/fence/semaphores.
- **Risks**: Strong dependence on external firmware presence and exact sizes; many hardcoded offsets/sizes and engine methods; error paths are large and resource-heavy.
- **Study notes**: Map lifecycle: create decoder → load firmware/BOs → initialize engines → per-frame BSP+VP execution; inspect firmware gating logic for supported profiles.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv84_video.h`
- **Purpose**: Shared structures/APIs for NV84 video decode and buffer management.
- **Important symbols/config**: `struct nv84_video_buffer`, `struct nv84_decoder`, helper macros `mb/mb_half`, BSP/VP subchannel macros.
- **Dependencies**: VL video buffer/types, MPEG12 bitstream helper, nv50 context.
- **Integration role**: Defines cross-file ABI for `nv84_video*.c` implementations.
- **Risks**: Decoder struct encodes many buffer layout assumptions (vpring partitions, matrix storage), so size/offset mismatches would be severe.
- **Study notes**: Use this header as field map when reading BSP/VP command builders.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv84_video_bsp.c`
- **Purpose**: Builds H.264 BSP-side parameter blob/bitstream packaging and kicks BSP engine.
- **Important symbols/config**: private `struct iparm` layout, `nv84_decoder_bsp`; fence wait/write protocol (wait for `1`, write `2`), reference-frame index bookkeeping.
- **Dependencies**: `nv84_video.h`, H.264 picture descriptors, BSP pushbuf channel.
- **Integration role**: First decode stage for NV84 H.264 pipeline; prepares data consumed by VP stage.
- **Risks**: Large opaque firmware-facing structs with magic offsets must remain exact (`STATIC_ASSERT` helps); frame-number wrap handling is subtle; bitstream buffer bounds rely on asserts.
- **Study notes**: Verify how `desc->ref[]` maps into `refs[16]` records and `mvidx`; semaphore transitions coordinate with VP execution.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv84_video_vp.c`
- **Purpose**: NV84 VP execution for H.264 and MPEG12, including MPEG12 macroblock data packing and quantization handling.
- **Important symbols/config**: `nv84_decoder_vp_h264`, `nv84_decoder_vp_mpeg12_mb`, `nv84_decoder_vp_mpeg12`; SSE-optimized sparse block scan path; `inverse_quantize`.
- **Dependencies**: `nv84_video.h`, optional SSE intrinsics, data prepared by BSP or VL MPEG12 bitstream helper.
- **Integration role**: Second decode stage that writes decoded surfaces and updates resource status flags.
- **Risks**: Architecture-specific SIMD path divergence, many firmware command constants, and bit-exact MPEG semantics (oddification/clamping/end-of-block flags) that are easy to break.
- **Study notes**: Compare SIMD/non-SIMD code paths for identical output intent; note status marking on destination miptrees for later synchronization.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv98_video.c`
- **Purpose**: VP3-class (NV98+) decoder creation and top-level bitstream decode orchestration (BSP→VP→PPP).
- **Important symbols/config**: class selection tables (`nv98_decoder_msvld/mspdec/msppp`), `nv98_create_decoder`, `nv98_decoder_decode_bitstream`; codec-specific sizing and firmware load.
- **Dependencies**: `nv98_video.h`, common VP3 helpers (`nouveau_vp3_*`), nvif class definitions.
- **Integration role**: Constructs decoder objects/channels/pushbufs/BOs and hooks Gallium decode callback.
- **Risks**: Multi-engine setup with shared channels and many allocations; per-codec buffer-size formulas are critical; failure handling depends on complete cleanup via `destroy`.
- **Study notes**: Read alongside common VP3 helper code to resolve opaque constants/cap flows.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv98_video.h`
- **Purpose**: Interface declarations for NV98 BSP/VP/PPP stages.
- **Important symbols/config**: prototypes for `nv98_decoder_bsp`, `nv98_decoder_vp`, `nv98_decoder_ppp`; includes shared VP3 decoder/video-buffer types.
- **Dependencies**: nv50 context/screen, `nouveau_vp3_video.h`, video type headers.
- **Integration role**: Cross-file contract for NV98 decode pipeline.
- **Risks**: Minimal by itself; correctness depends on matching semantics of shared `union pipe_desc` and reference arrays.
- **Study notes**: Use as quick map of three-stage decode architecture.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv98_video_bsp.c`
- **Purpose**: VP3 BSP stage submission, including dynamic BSP/intermediate BO resizing and command emission.
- **Important symbols/config**: `nv98_decoder_bsp`; reserved-size accounting (`NOUVEAU_VP3_BSP_RESERVED_SIZE`), inter-size computation (`nouveau_vp3_inter_sizes`), codec-dependent method payloads.
- **Dependencies**: `nv98_video.h`, VP3 BSP helper routines (`nouveau_vp3_bsp_*`, `nouveau_vp3_vp_caps`).
- **Integration role**: Produces parse/intermediate data and VP caps used by subsequent VP stage.
- **Risks**: Runtime reallocation paths add fragility; command differences between AVC and non-AVC are subtle; debug-fence and normal paths diverge.
- **Study notes**: Track address-space units (`>> 8` everywhere) and queue-depth index selection (`comm_seq % QDEPTH`).

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv98_video_ppp.c`
- **Purpose**: VP3 PPP post-processing submission from decoded reference surfaces into output planes.
- **Important symbols/config**: `nv98_decoder_setup_ppp`, `nv98_decoder_ppp`, VC1-specific tweak `nv98_decoder_vc1_ppp`; `low700` mode selector values (`0x1410/12/13`).
- **Dependencies**: `nv98_video.h`, VP3 helper for Y/CbCr offsets and video addresses.
- **Integration role**: Final stage after VP, writing to target miptree resources and marking them GPU-writing.
- **Risks**: Format/stride assumptions (macroblock-based), codec-mode magic constants, and dependence on prior VP-produced reference layout.
- **Study notes**: Compare codec switch behavior to ensure PPP caps/modes align with BSP+VP codec selection.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/nv50/nv98_video_vp.c`
- **Purpose**: VP3 VP-stage command emission: reference addressing, firmware/intermediate setup, and decode kick.
- **Important symbols/config**: `nv98_decoder_vp`, reference tracking helper `nv98_decoder_kick_ref`; per-codec extra commands (AVC slice count at `0x438`, extra refs at `0x400+`).
- **Dependencies**: `nv98_video.h`, VP3 helper APIs for inter sizes and reference/video addresses.
- **Integration role**: Middle stage in NV98 pipeline; consumes BSP output and prepares data for PPP.
- **Risks**: Reference-slot validity and `last_addr/null_addr` fallback logic are delicate; max-reference scaling impacts register payload size; debug and release paths differ.
- **Study notes**: Follow how `refs[16]` from BSP maps to `pic_addr[]`; ensure understanding of non-reference frame eviction path (`kick_ref`).

