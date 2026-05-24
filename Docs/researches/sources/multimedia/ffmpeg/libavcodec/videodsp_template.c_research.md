# Research: sources/multimedia/ffmpeg/libavcodec/videodsp_template.c

Source group: `group-023392-434146da0659`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/vc2enc.c`
- **Purpose:** Full SMPTE VC-2 (Dirac HQ) encoder implementation: headers/parse units, DWT-based transform coding, per-slice quant/rate control, and packet output.
- **Important symbols/config:** `VC2EncContext`, `Plane/SubBand`, `SliceArgs`, `TransformArgs`; base format table `base_video_fmts`; options `tolerance`, `slice_width/height`, `wavelet_depth`, `wavelet_type`, `qm`; macros `SSIZE_ROUND`, `SLICE_REDIST_TOTAL`.
- **Dependencies:** FFmpeg core encode API (`AVCodecContext`, `PutBitContext`, threading `execute`), Dirac tables (`ff_dirac_qscale_tab`, `ff_dirac_default_qmat`), local DWT module (`vc2enc_dwt.h`).
- **Integration role:** Registers `ff_vc2_encoder` (`AV_CODEC_ID_DIRAC`), supports slice threading, emits strict/non-strict VC-2 metadata depending on format compliance.
- **Risks:** Tight bit-budget logic (`rate_control`, `calc_slice_sizes`) is sensitive to rounding; strict-compliance gating can reject many format combos; interlaced path encodes two fields and depends on correct field handling.
- **Study notes:** Trace pipeline `vc2_encode_frame -> encode_frame -> dwt_plane/calc_slice_sizes/encode_slices`; inspect quant matrix selection (`init_quant_matrix`) and qmagic LUT generation for coefficient quantization.

### `sources/multimedia/ffmpeg/libavcodec/vc2enc_dwt.c`
- **Purpose:** Wavelet transform backend used by VC-2 encoder (9/7, 5/3, Haar, Haar-shift) plus coefficient deinterleaving.
- **Important symbols/config:** `deinterleave`, `vc2_subband_dwt_97`, `vc2_subband_dwt_53`, `dwt_haar`; init/free APIs `ff_vc2enc_init_transforms`, `ff_vc2enc_free_transforms`.
- **Dependencies:** `VC2TransformContext` and `dwtcoef` from `vc2enc_dwt.h`; memory alloc via `av_calloc/av_free`.
- **Integration role:** Function-pointer dispatch table per transform type, called repeatedly from `vc2enc.c` `dwt_plane`.
- **Risks:** Complex boundary math in lifting stages; buffer padding assumptions must match slice/wavelet constraints; large intermediate values can stress integer range.
- **Study notes:** Validate edge-handling loops in 9/7 vertical stages and compare against reference equations if touching correctness/perf.

### `sources/multimedia/ffmpeg/libavcodec/vc2enc_dwt.h`
- **Purpose:** Internal VC-2 DWT type/ABI definition.
- **Important symbols/config:** `dwtcoef` (`int32_t`), `enum VC2TransformType`, `VC2TransformContext` with `buffer`, `padding`, and transform function table.
- **Dependencies:** Used by `vc2enc.c` and `vc2enc_dwt.c`.
- **Integration role:** Contract between encoder core and transform backend.
- **Risks:** Enum includes transform IDs not implemented in this C file (only selected types wired at init); callers must validate option ranges.
- **Study notes:** Keep transform enum alignment with external option parsing (`wavelet_type`).

### `sources/multimedia/ffmpeg/libavcodec/vcr1.c`
- **Purpose:** Decoder for legacy ATI VCR1 format.
- **Important symbols/config:** `VCR1Context` (`delta[16]`, `offset[4]`), `vcr1_decode_init`, `vcr1_decode_frame`.
- **Dependencies:** FFmpeg decode buffer API (`ff_get_buffer`), pixel format `AV_PIX_FMT_YUV410P`.
- **Integration role:** Registers `ff_vcr1_decoder`.
- **Risks:** Minimal validation beyond size guard and `av_assert0`; malformed streams could still trigger assert paths in debug builds.
- **Study notes:** Decode pattern is nibble-based delta reconstruction with chroma embedded every 4 lines; useful for format reverse-engineering.

### `sources/multimedia/ffmpeg/libavcodec/vdpau.c`
- **Purpose:** Shared VDPAU hwaccel infrastructure (device/capability checks, decoder lifecycle, frame submission, bitstream buffer management).
- **Important symbols/config:** `vdpau_error`, `av_vdpau_get_surface_parameters`, `ff_vdpau_common_init/uninit/end_frame`, `ff_vdpau_add_buffer`, `av_vdpau_bind_context`.
- **Dependencies:** VDPAU API function pointers, FFmpeg HW frames/device APIs, codec hwaccel internals.
- **Integration role:** Common backend used by codec-specific VDPAU modules (H.264/HEVC/VP9/AV1/MPEG/VC1...).
- **Risks:** Driver quirks (explicit NVIDIA HEVC workaround), profile/level/chroma capability mismatches, dynamic reinit on resolution changes.
- **Study notes:** Understand dual path: user-supplied `hwaccel_context` vs FFmpeg-managed `hw_frames_ctx`.

### `sources/multimedia/ffmpeg/libavcodec/vdpau.h`
- **Purpose:** Public libavcodec VDPAU API header.
- **Important symbols/config:** `AVVDPAUContext`, callback type `AVVDPAU_Render2`, APIs `av_vdpau_bind_context`, `av_vdpau_get_surface_parameters`.
- **Dependencies:** Public `vdpau/vdpau.h`, `AVCodecContext`.
- **Integration role:** User-facing bridge for binding VDPAU device/context.
- **Risks:** Struct size not ABI-stable for external direct sizing; API usage requires correct `get_format` selection.
- **Study notes:** Check notes about decoder vs presentation responsibilities when integrating apps.

### `sources/multimedia/ffmpeg/libavcodec/vdpau_av1.c`
- **Purpose:** AV1-to-VDPAU picture info mapping and slice buffer submission.
- **Important symbols/config:** `vdpau_av1_start_frame/decode_slice/end_frame/init`, `get_bit_depth_from_seq`; fills `VdpPictureInfoAV1`.
- **Dependencies:** `AV1DecContext` internals, shared VDPAU helpers, AV1 raw headers/film grain structs.
- **Integration role:** Registers `ff_av1_vdpau_hwaccel`.
- **Risks:** Very field-dense mapping; tile offset accumulation across tile groups is easy to break; assumes internal AV1 parser state is consistent.
- **Study notes:** Verify `tile_info` indexing and reference-surface mapping when debugging decode corruption.

### `sources/multimedia/ffmpeg/libavcodec/vdpau_h264.c`
- **Purpose:** H.264 hwaccel adapter for VDPAU.
- **Important symbols/config:** reference-frame packing (`vdpau_h264_set_reference_frames`), `VdpPictureInfoH264` fill, start-code prefix insertion per slice.
- **Dependencies:** `H264Context`, PPS/SPS internals, shared VDPAU APIs.
- **Integration role:** Registers `ff_h264_vdpau_hwaccel`.
- **Risks:** Reference dedup/field flags are subtle; profile fallback behavior depends on VDPAU headers and driver support.
- **Study notes:** Focus on how short/long refs become `referenceFrames[]`; that’s central for interlaced/B-frame correctness.

### `sources/multimedia/ffmpeg/libavcodec/vdpau_hevc.c`
- **Purpose:** HEVC hwaccel adapter for VDPAU including range-extension profile handling.
- **Important symbols/config:** massive `VdpPictureInfoHEVC` population, DPB/RPS mapping, `vdpau_hevc_parse_rext_profile`, `ptl_convert`.
- **Dependencies:** HEVC decoder internals (`HEVCContext`, SPS/PPS/sh/rps), H.265 profile descriptor helper.
- **Integration role:** Registers `ff_hevc_vdpau_hwaccel`.
- **Risks:** Vendor limits (16 DPB refs, 8 refs per RPS list) produce warnings and possible artifacts; long-term flag intentionally forced off due to NVIDIA glitches.
- **Study notes:** If fixing decode mismatches, inspect RPS index mapping to `RefPics[]` first.

### `sources/multimedia/ffmpeg/libavcodec/vdpau_internal.h`
- **Purpose:** Internal VDPAU shared types and helper declarations.
- **Important symbols/config:** `ff_vdpau_get_surface_id`, `union VDPAUPictureInfo`, `VDPAUHWContext`, `VDPAUContext`, `vdpau_picture_context`.
- **Dependencies:** libavutil frame/hwcontext, VDPAU headers, public `vdpau.h`.
- **Integration role:** Common internal contract for all VDPAU hwaccel files.
- **Risks:** Relies on `AVFrame->data[3]` carrying surface handle; misuse in non-VDPAU frames would be invalid.
- **Study notes:** Good anchor header for understanding cross-file VDPAU data flow.

### `sources/multimedia/ffmpeg/libavcodec/vdpau_mpeg12.c`
- **Purpose:** MPEG-1/2 VDPAU hwaccel glue.
- **Important symbols/config:** `vdpau_mpeg_start_frame`, `vdpau_mpeg_decode_slice`, codec-specific init/profile picks.
- **Dependencies:** `MpegEncContext`/`MPVPicture`, shared VDPAU helpers.
- **Integration role:** Registers `ff_mpeg1_vdpau_hwaccel` and `ff_mpeg2_vdpau_hwaccel` (guarded by config).
- **Risks:** Depends on correct reference picture availability; matrix permutation handling is codec-internal and easy to regress.
- **Study notes:** Slice count increments here drive VDPAU decode submission metadata.

### `sources/multimedia/ffmpeg/libavcodec/vdpau_mpeg4.c`
- **Purpose:** MPEG-4 Part 2/H.263 VDPAU hwaccel glue.
- **Important symbols/config:** `vdpau_mpeg4_start_frame` populates `VdpPictureInfoMPEG4Part2`; `decode_slice` is no-op because buffer appended in start.
- **Dependencies:** `Mpeg4DecContext`/`MPVContext`, shared VDPAU helpers.
- **Integration role:** Registers `ff_mpeg4_vdpau_hwaccel`.
- **Risks:** Non-obvious buffering model (slice callback unused) can confuse future maintenance.
- **Study notes:** Profile selection defaults unknown profile to ASP for compatibility.

### `sources/multimedia/ffmpeg/libavcodec/vdpau_vc1.c`
- **Purpose:** VC-1/WMV3 VDPAU hwaccel glue.
- **Important symbols/config:** `vdpau_vc1_start_frame`, `vdpau_vc1_decode_slice`, profile switch in `vdpau_vc1_init`.
- **Dependencies:** `VC1Context` + `MpegEncContext`, shared VDPAU helpers.
- **Integration role:** Registers `ff_vc1_vdpau_hwaccel` and optional `ff_wmv3_vdpau_hwaccel`.
- **Risks:** Reference surfaces may be absent on some B/P frames; robustness relies on parser state.
- **Study notes:** Picture type remap logic (`bi_type`/`pict_type`) is worth checking when debugging wrong frame types.

### `sources/multimedia/ffmpeg/libavcodec/vdpau_vp9.c`
- **Purpose:** VP9 VDPAU hwaccel adapter.
- **Important symbols/config:** `vdpau_vp9_start_frame` fills `VdpPictureInfoVP9`, `decode_slice` prepends Annex-B style start code, `init` profile mapping.
- **Dependencies:** `VP9Context/VP9SharedContext`, pixdesc for subsampling/depth, shared VDPAU helpers.
- **Integration role:** Registers `ff_vp9_vdpau_hwaccel`.
- **Risks:** Uses internal ref frame validity checks via `private_ref`; wrong ref state leads to invalid handles.
- **Study notes:** Color space enum mapping is explicit and a common interop hotspot.

### `sources/multimedia/ffmpeg/libavcodec/version.c`
- **Purpose:** libavcodec runtime version/config/license query functions.
- **Important symbols/config:** `av_codec_ffversion`, `avcodec_version`, `avcodec_configuration`, `avcodec_license`; static asserts on codec ID ordering and micro version floor.
- **Dependencies:** build-time config/version headers.
- **Integration role:** Public API metadata for applications and ABI sanity.
- **Risks:** Static asserts intentionally break build if codec IDs inserted incorrectly.
- **Study notes:** Good place to see policy guardrails for codec ID list maintenance.

### `sources/multimedia/ffmpeg/libavcodec/version.h`
- **Purpose:** libavcodec version macros and identifiers.
- **Important symbols/config:** `LIBAVCODEC_VERSION_MAJOR/MINOR/MICRO`, `LIBAVCODEC_VERSION_INT`, `LIBAVCODEC_IDENT`.
- **Dependencies:** `version_major.h`, libavutil version macros.
- **Integration role:** Included broadly across libavcodec and external consumers.
- **Risks:** Manual bump errors can desync ABI/version reporting.
- **Study notes:** `LIBAVCODEC_IDENT` is used in encoder metadata (e.g., VC-2 aux string).

### `sources/multimedia/ffmpeg/libavcodec/version_major.h`
- **Purpose:** Defines current major version and deprecation toggles (`FF_API_*`).
- **Important symbols/config:** `LIBAVCODEC_VERSION_MAJOR 62`; many feature-removal guards keyed to `< 63`.
- **Dependencies:** Included by `version.h`.
- **Integration role:** Controls compile-time visibility of transitional APIs.
- **Risks:** Major bump requires coordinated cleanup of all guarded APIs.
- **Study notes:** Comments describe recommended staged deprecation strategy for bisectability.

### `sources/multimedia/ffmpeg/libavcodec/videodsp.c`
- **Purpose:** Initializes generic video DSP helpers and arch-specific overrides.
- **Important symbols/config:** template instantiations for 8/16-bit edge emulation; `ff_videodsp_init`; default `prefetch` stub.
- **Dependencies:** `videodsp_template.c`, per-arch init entry points.
- **Integration role:** Shared low-level utility for motion compensation edge padding.
- **Risks:** Wrong bpc selection can pick mismatched edge function.
- **Study notes:** Arch dispatch order is compile-time macro gated; useful when tracing optimized paths.

### `sources/multimedia/ffmpeg/libavcodec/videodsp.h`
- **Purpose:** Public/internal struct and prototypes for video DSP helper functions.
- **Important symbols/config:** `VideoDSPContext` with `emulated_edge_mc` and `prefetch` function pointers; `ff_videodsp_init`.
- **Dependencies:** Used by codecs needing edge emulation utilities.
- **Integration role:** Abstraction boundary between generic code and CPU-specific implementations.
- **Risks:** Function pointer contract must remain consistent across all arch backends.
- **Study notes:** The comments precisely define coordinate/stride semantics for `emulated_edge_mc`.

### `sources/multimedia/ffmpeg/libavcodec/videodsp_template.c`
- **Purpose:** Bit-depth templated implementation of `emulated_edge_mc`.
- **Important symbols/config:** `FUNC(emulated_edge_mc)` created per `BIT_DEPTH`; clamps source window, copies valid area, replicates borders.
- **Dependencies:** `bit_depth_template.c` macro machinery and `pixel` type.
- **Integration role:** Core fallback implementation used unless arch assembly overrides.
- **Risks:** Coordinate edge cases (`src_x/src_y` far outside frame) are subtle; assertions depend on valid block dimensions.
- **Study notes:** Read with `BIT_DEPTH` instantiations in `videodsp.c` to understand concrete symbol names.

### `sources/multimedia/ffmpeg/libavcodec/videotoolbox.c`
- **Purpose:** Main VideoToolbox hwaccel infrastructure for multiple codecs (H.264/HEVC/MPEG/VP9/AV1/ProRes/etc.).
- **Important symbols/config:** `VTContext` bitstream management helpers, frame allocation/postproc, extradata builders (`avcC/hvcC/esds/vpcC/av1C`), session start/stop/reconfig, common init/uninit/end-frame, HWAccel registrations.
- **Dependencies:** Apple VideoToolbox/CoreMedia/CoreVideo APIs, FFmpeg hwcontext/decoder internals, codec-specific parser state.
- **Integration role:** Central Apple-platform hardware decode bridge and per-codec callback wiring.
- **Risks:** Session reconfiguration on SPS changes/failures is complex; many codec-specific data paths (Annex-B vs length-prefixed) can drift; platform availability macros affect runtime behavior.
- **Study notes:** Follow `ff_videotoolbox_common_init -> videotoolbox_start -> *_decode_slice -> ff_videotoolbox_common_end_frame`; this is the critical lifecycle.

### `sources/multimedia/ffmpeg/libavcodec/videotoolbox.h`
- **Purpose:** Public API header for VideoToolbox decode context.
- **Important symbols/config:** `AVVideotoolboxContext` (`session`, `cv_pix_fmt_type`, `cm_fmt_desc`, `cm_codec_type`).
- **Dependencies:** Apple VideoToolbox headers, libavcodec public types.
- **Integration role:** User-visible context for configuring VT decoding.
- **Risks:** Struct size not ABI-stable for manual allocation; must use allocator helper from API docs.
- **Study notes:** Keep in sync with internal `videotoolbox_get_context` behavior in implementation.

### `sources/multimedia/ffmpeg/libavcodec/videotoolbox_av1.c`
- **Purpose:** AV1-specific VideoToolbox glue and AV1C extradata creation.
- **Important symbols/config:** `ff_videotoolbox_av1c_extradata_create`; `videotoolbox_av1_end_frame` appends OBUs from parsed unit list before common decode submit.
- **Dependencies:** `AV1DecContext`, VT common helpers.
- **Integration role:** Registers `ff_av1_videotoolbox_hwaccel`.
- **Risks:** Assumes parsed OBU unit boundaries (`start_unit..nb_unit`) are valid; start/decode callbacks are intentionally no-op.
- **Study notes:** AV1 path differs from H.264/HEVC by building frame payload at `end_frame`, not per-slice callbacks.

### `sources/multimedia/ffmpeg/libavcodec/videotoolbox_vp9.c`
- **Purpose:** VP9-specific VideoToolbox glue and VPCC extradata builder.
- **Important symbols/config:** `ff_videotoolbox_vpcc_extradata_create`, chroma subsampling helper `get_vpx_chroma_subsampling`, simple buffer-copy decode path.
- **Dependencies:** `VP9SharedContext`, VT common helpers, pixel/chroma metadata from `AVCodecContext`.
- **Integration role:** Registers `ff_vp9_videotoolbox_hwaccel`.
- **Risks:** VPCC creation fails for unsupported pixel/chroma combos; level/profile metadata must match stream.
- **Study notes:** Unlike AV1 VT path, VP9 submits one copied bitstream buffer directly in `decode_slice`.

