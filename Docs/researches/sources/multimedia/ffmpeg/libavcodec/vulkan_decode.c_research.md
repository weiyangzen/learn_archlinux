# Research: sources/multimedia/ffmpeg/libavcodec/vulkan_decode.c

Source group: `group-023400-c263a47b2740`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/vp9prob.c`
- **Purpose:** Adapts VP9 entropy probabilities after decoding a frame, using observed symbol counts.
- **Important symbols/config:** `adapt_prob()` (weighted probability update), `ff_vp9_adapt_probs()`, frame-context selection via `framectxid`, update factor `uf` (`112` for key/intra/first-keyframe path, else `128`).
- **Dependencies:** `VP9Context`, `ProbContext`, per-tile/thread counts (`s->td[0].counts`), VP9 enums/modes (`PRED_SWITCHABLE`, `TX_SWITCHABLE`, etc.).
- **Integration role:** Runs between frames to update decoder probability state used by subsequent entropy decoding.
- **Risks:** Uses only `td[0]` counts (design assumption about merged counts); many hand-unrolled probability-tree updates are fragile to maintenance mistakes.
- **Study notes:** This mirrors VP9 spec binary-tree probability adaptation; key/intra frames partially reset state (`skip/tx*`) instead of adapting all fields.

## `sources/multimedia/ffmpeg/libavcodec/vp9recon.c`
- **Purpose:** VP9 reconstruction pipeline for intra/inter blocks, including intra prediction edge setup, motion compensation, and inverse-transform add.
- **Important symbols/config:** `check_intra_mode()`, `intra_recon()`, `inter_recon()`, `mc_*_unscaled`, `mc_*_scaled`, template-generated predictors via `vp9_mc_template.c` for 8bpp/16bpp and scaled/unscaled variants.
- **Dependencies:** VP9 DSP tables (`s->dsp.*`, `s->vdsp.emulated_edge_mc`), frame progress sync (`ff_progress_frame_await`), block metadata (`VP9Block`, EOB buffers), chroma subsampling flags.
- **Integration role:** Core pixel-domain reconstruction stage invoked per block/tile after entropy decode; feeds final frame buffers.
- **Risks:** Edge handling is complex and architecture-sensitive (explicit ARM/AArch64 overread notes); wrong boundary logic can cause OOB reads/writes or visual corruption.
- **Study notes:** Read with `vp9_mc_template.c` and DSP init files to understand actual callable function set and SIMD specialization mapping.

## `sources/multimedia/ffmpeg/libavcodec/vp9shared.h`
- **Purpose:** Shared VP9 decoder data model: frame/header state, enums, and reference-frame container structs.
- **Important symbols/config:** `VP9BitstreamHeader`, `VP9Frame`, `VP9SharedContext`, enums (`BlockSize`, `CompPredMode`, etc.), `CUR_FRAME/REF_FRAME_*` indices.
- **Dependencies:** `progressframe.h`, `cbs_vp9.h`, `vp9.h`, FFmpeg aligned memory macros.
- **Integration role:** Contract layer between parsing, decode logic, and frame-reference management.
- **Risks:** Large packed header struct is easy to misuse across modules if fields are partially initialized.
- **Study notes:** Useful anchor for tracing how parsed VP9 syntax elements propagate into reconstruction/probability code.

## `sources/multimedia/ffmpeg/libavcodec/vpx_rac.c`
- **Purpose:** Defines VPx range-decoder normalization table and initialization.
- **Important symbols/config:** `ff_vpx_norm_shift[256]`, `ff_vpx_init_range_decoder()`.
- **Dependencies:** `bytestream_get_be24`, `VPXRangeCoder` from `vpx_rac.h`.
- **Integration role:** Low-level entropy decode bootstrap used by VP5/6/8/9 components.
- **Risks:** Minimal; relies on caller-provided buffer validity and size.
- **Study notes:** `bits = -16` convention is intentional for cheaper renorm math in hot paths.

## `sources/multimedia/ffmpeg/libavcodec/vpx_rac.h`
- **Purpose:** Inline VPx range-decoder operations (renorm + probabilistic bit extraction).
- **Important symbols/config:** `VPXRangeCoder`, `vpx_rac_renorm()`, `vpx_rac_get_prob()`, `vpx_rac_get_prob_branchy()`, `vpx_rac_get()`, `vpx_rac_is_end()`.
- **Dependencies:** optional arch overrides (`arm/vpx_arith.h`, `x86/vpx_arith.h`), `ff_vpx_norm_shift`.
- **Integration role:** Performance-critical primitive for boolean arithmetic decoding in VPx decoders.
- **Risks:** Subtle arithmetic/state bugs would silently desynchronize bitstream decode; `vpx_rac_is_end()` heuristic (`>10`) is non-obvious and protocol-specific.
- **Study notes:** Compare branchless vs branchy variants in contexts where decoded bit immediately controls control flow.

## `sources/multimedia/ffmpeg/libavcodec/vqavideo.c`
- **Purpose:** Decoder for Westwood VQA video (PAL8 and RGB555 paths), including codebook handling and Format80 RLE-like decompression.
- **Important symbols/config:** `VqaContext`, `decode_format80()`, `vqa_decode_frame_pal8()`, `vqa_decode_frame_hicolor()`, chunk tags (`CBF0/CBFZ/CBP0/CBPZ/CPL0/CPLZ/VPTZ/VPTR/VPRZ`).
- **Dependencies:** FFmpeg bytestream APIs, frame allocation/buffer APIs, codec registration (`ff_vqa_decoder`).
- **Integration role:** Full software decode module for legacy game-video format.
- **Risks:** Complex chunk-state machine; partial-codebook accumulation logic is fragile. `CPLZ` palette decompression is explicitly unimplemented in this file path.
- **Study notes:** Decoder behavior is intentionally permissive in some malformed cases (e.g., non-fatal size-fill behavior in `decode_format80`).

## `sources/multimedia/ffmpeg/libavcodec/vqcdec.c`
- **Purpose:** ViewQuest VQC software decoder producing `YUV420P`.
- **Important symbols/config:** static VLC setup (`vector_vlc`), seeded codebooks (`seed_codebooks()`), vector decode (`decode_vectors()`), coefficient loading and 2-stage transforms (`transform1/transform2`, `decode_strip`, `decode_frame`).
- **Dependencies:** bitreader/VLC infra (`get_bits`, `get_vlc2`), thread-safe one-time static init (`ff_thread_once`), FFmpeg frame lifecycle.
- **Integration role:** End-to-end legacy codec implementation from packet bitstream to planar output frame.
- **Risks:** Tight assumptions (`width` multiple of 16), non-trivial custom transform math where off-by-one/index errors would be hard to detect.
- **Study notes:** Seed extraction from 24-bit packed header is format-specific and central to reconstruction quality.

## `sources/multimedia/ffmpeg/libavcodec/vt_internal.h`
- **Purpose:** Internal VideoToolbox helper context/prototype definitions shared by VT hwaccel paths.
- **Important symbols/config:** `VTContext` fields for bitstream staging, CoreVideo frame handle, cached hwframes ctx, SPS tracking and reconfig flag.
- **Dependencies:** Apple VideoToolbox/CoreFoundation types via `videotoolbox.h`, FFmpeg `AVCodecContext/AVFrame`.
- **Integration role:** Common ABI for VT helper functions used by codec-specific VT frontends.
- **Risks:** Cross-API ownership/lifetime management (CoreFoundation refs + FFmpeg buffers) is sensitive.
- **Study notes:** Track `reconfig_needed` and SPS bytes to understand decoder restart triggers on parameter-set changes.

## `sources/multimedia/ffmpeg/libavcodec/vulkan.c`
- **Purpose:** Re-exports shared Vulkan utility implementation into `libavcodec` build context.
- **Important symbols/config:** single include of `libavutil/vulkan.c`.
- **Dependencies:** `libavutil` Vulkan core helpers.
- **Integration role:** Build/link convenience bridge; no codec-specific logic.
- **Risks:** Low functional risk; mostly compile-unit organization concern.
- **Study notes:** Real logic is in the included `libavutil/vulkan.c`.

## `sources/multimedia/ffmpeg/libavcodec/vulkan_apv.c`
- **Purpose:** Vulkan compute hwaccel backend for APV decode, including decode and iDCT compute passes.
- **Important symbols/config:** `ff_vk_dec_apv_desc`, `APVVulkanDecodePicture/Context`, push constants (`DecodePushData`), frame lifecycle hooks (`vk_apv_start_frame/decode_slice/end_frame`), shader init (`init_decode_shader`, `init_idct_shader`), hwaccel registration (`ff_apv_vulkan_hwaccel`).
- **Dependencies:** generic Vulkan decode framework (`vulkan_decode.h`), APV parser/headers, SPIR-V blobs (`ff_apv_decode_comp_spv_data`, `ff_apv_idct_comp_spv_data`), FFVk exec/shader APIs.
- **Integration role:** Software-defined Vulkan decode path (compute queue) for APV into Vulkan frames.
- **Risks:** Synchronization and barrier correctness are critical; push-constant/layout mismatch with shaders would break decode silently.
- **Study notes:** Two-stage pipeline is explicit: tile decode writes intermediates, then iDCT pass finalizes image planes.

## `sources/multimedia/ffmpeg/libavcodec/vulkan_av1.c`
- **Purpose:** Vulkan Video decode hwaccel backend for AV1.
- **Important symbols/config:** `ff_vk_dec_av1_desc`, `AV1VulkanDecodePicture`, `vk_av1_start_frame/decode_slice/end_frame`, per-frame `StdVideo*` structs population, reference slot setup, optional inline params under `VK_KHR_video_maintenance2`.
- **Dependencies:** AV1 decoder state (`av1dec.h`), generic Vulkan decode core, Vulkan AV1 std extension structs.
- **Integration role:** Maps FFmpeg AV1 parsed syntax and references into Vulkan decode session structures and submits decode work.
- **Risks:** Very high struct-mapping complexity; driver quirks (`quirk_av1_offset`) and reference-slot dedup logic are easy failure points.
- **Study notes:** Focus on `vk_av1_fill_pict()` and `vk_av1_start_frame()` to understand DPB slot identity/lifetime and picture metadata wiring.

## `sources/multimedia/ffmpeg/libavcodec/vulkan_decode.c`
- **Purpose:** Core shared Vulkan decode framework used by multiple codec hwaccels (session/profile setup, frame prep, slice buffer handling, submit, teardown).
- **Important symbols/config:** codec descriptor registry (`dec_descs`), `ff_vk_decode_init/uninit`, `ff_vk_frame_params`, `ff_vk_decode_prepare_frame*`, `ff_vk_decode_add_slice`, `ff_vk_decode_frame`, profile/capability probing, DPB mode selection, decode reset path.
- **Dependencies:** Vulkan loader/functions, FFmpeg hwframe/hwcontext APIs, codec-specific descriptors (H264/HEVC/VP9/AV1/FFV1/ProRes/DPX/APV).
- **Integration role:** Central abstraction layer enabling both Vulkan Video decode and compute-based SDR decode backends.
- **Risks:** High complexity in synchronization, memory alignment, and capability negotiation; subtle driver-specific workarounds included (e.g., NVIDIA AV1 quirk).
- **Study notes:** DPB strategy (`dedicated_dpb` vs coincide vs layered) is the key architectural branch affecting nearly all frame/view/barrier logic.

## `sources/multimedia/ffmpeg/libavcodec/vulkan_decode.h`
- **Purpose:** Public internal header defining Vulkan decode shared types and API.
- **Important symbols/config:** `FFVulkanDecodeDescriptor`, `FFVulkanDecodeShared`, `FFVulkanDecodeContext`, `FFVulkanDecodePicture`, function prototypes for init/frame/slice/submit/params lifecycle.
- **Dependencies:** `vulkan_video.h`, codec/hwaccel internals.
- **Integration role:** Contract between codec-specific Vulkan hwaccel implementations and the shared decode engine.
- **Risks:** ABI drift between this header and `vulkan_decode.c`/callers can break multiple codecs.
- **Study notes:** Useful map of what codec backends must provide vs what framework provides.

## `sources/multimedia/ffmpeg/libavcodec/vulkan_dpx.c`
- **Purpose:** Vulkan compute hwaccel backend for DPX decode/unpack into Vulkan images.
- **Important symbols/config:** `ff_vk_dec_dpx_desc`, `vk_dpx_start_frame/decode_slice/end_frame`, compute push constants (`DecodePushData`), shader selection (`copy` vs `unpack`) based on bit depth/packing, hwaccel registration (`ff_dpx_vulkan_hwaccel`).
- **Dependencies:** DPX decoder context (`dpx.h`), shared Vulkan decode framework, SPIR-V shaders (`ff_dpx_unpack_comp_spv_data`, `ff_dpx_copy_comp_spv_data`).
- **Integration role:** Bridges parsed DPX bitstream data to GPU compute conversion/write path.
- **Risks:** Format/pixfmt restrictions are explicit; unsupported packing/layout combinations return `ENOTSUP`. Endianness/bit packing flags must match shader specialization constants.
- **Study notes:** This is an SDR compute path, not Vulkan Video decode; compare with APV compute backend for shared patterns.

