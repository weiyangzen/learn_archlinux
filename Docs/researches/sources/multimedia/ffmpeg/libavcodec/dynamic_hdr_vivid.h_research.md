# Research: sources/multimedia/ffmpeg/libavcodec/dynamic_hdr_vivid.h

Source group: `group-023327-c3a3cc26fe89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/dxtory.c`
- **Purpose:** Software decoder for Dxtory video packets, supporting multiple pixel formats and two bitstream generations (`v1` raw-ish blocks, `v2` LRU/unary-coded slices).
- **Important symbols/config:** `decode_frame()` dispatches by 32-bit type tag; `dxtory_decode_v1_*` and `dxtory_decode_v2_*`; `do_vflip()` handles in-place vertical orientation via negative `linesize`; `FFCodec ff_dxtory_decoder`.
- **Dependencies:** `get_bits`, `unary`, `bytestream2`, FFmpeg thread buffer API (`ff_thread_get_buffer`), pixel-format enums/macros.
- **Integration role:** Registers `AV_CODEC_ID_DXTORY` decoder and outputs standard `AVFrame` planes/packed RGB into FFmpeg pipeline.
- **Risks:** Complex edge handling for odd widths/heights in 4:2:0/4:1:0 paths; suspicious margin indexing in `dxtory_decode_v1_420` (`Y1[width + 1]`) is easy to get wrong; slice-size checks tolerate mismatches (logs but continues in one case), so malformed streams may degrade rather than hard-fail.
- **Study notes:** Understand packet header type matrix first, then compare `v1` raw copy logic vs `v2` entropy+slice decode; track luma/chroma indexing carefully for subsampled formats.

### `sources/multimedia/ffmpeg/libavcodec/dxv.c`
- **Purpose:** Resolume DXV decoder handling DXT1/DXT5 and YCoCg-family variants (`YCG6`, `YG10`) with custom intermediate compression before GPU-block decompression.
- **Important symbols/config:** `DXVContext`; `dxv_decode()` format/header switch; decompressors (`dxv_decompress_dxt1/dxt5/yo/cocg/cgo/opcodes/lzf/raw`); `CHECKPOINT` macro; threaded block expansion via `ff_texturedsp_exec_decompress_threads`.
- **Dependencies:** `dxv.h` tags, `texturedsp`, `lzf`, `bytestream2`, thread APIs, `av_fast_realloc`.
- **Integration role:** Decodes DXV payload into RGBA or YUV/YUVA frames, including multithreaded BCn block reconstruction.
- **Risks:** Highly stateful custom opcode engine and hash-table-like backref tables are hard to audit; many manual offset/size calculations can underflow/overflow if checks regress.
- **Study notes:** Follow decode in layers: container header -> intermediate decompress -> texture block decode; opcode-table construction (`fill_ltable`, `fill_optable`, `get_opcodes`) is key for non-raw paths.

### `sources/multimedia/ffmpeg/libavcodec/dxv.h`
- **Purpose:** Shared DXV format constants.
- **Important symbols/config:** `DXVTextureFormat` enum with big-endian tags (`DXT1`, `DXT5`, `YCG6`, `YG10`).
- **Dependencies:** `MKBETAG` from `libavutil/macros.h`.
- **Integration role:** Common ABI contract between `dxv.c` decoder and `dxvenc.c` encoder.
- **Risks:** Minimal; correctness depends on tag parity with stream spec.
- **Study notes:** Treat as authoritative tag list for dispatch.

### `sources/multimedia/ffmpeg/libavcodec/dxva2.c`
- **Purpose:** Core DXVA2/D3D11VA hardware decode infrastructure: mode selection, decoder creation, buffer submission, frame lifecycle.
- **Important symbols/config:** GUID tables (`dxva_modes`), `ff_dxva2_decode_init/uninit`, `ff_dxva2_common_frame_params`, `ff_dxva2_common_end_frame`, `ff_dxva2_commit_buffer`, lock/unlock helpers.
- **Dependencies:** `dxva2_internal.h`, Windows COM/DXVA/D3D11 APIs, FFmpeg HW frames contexts.
- **Integration role:** Shared backend used by codec-specific hwaccel modules (H264/HEVC/VP9/AV1/MPEG2/VC1).
- **Risks:** Platform/API branching (`CONFIG_DXVA2` vs `CONFIG_D3D11VA` vs `D3D12`) plus COM resource lifetime complexity; surface index mismatches can cause silent decode corruption.
- **Study notes:** Read in order: GUID selection -> decoder/config creation -> common end-frame commit path; that explains most codec-specific wrappers.

### `sources/multimedia/ffmpeg/libavcodec/dxva2.h`
- **Purpose:** Public DXVA2 hwaccel context definition for applications using `AVCodecContext.hwaccel_context`.
- **Important symbols/config:** `struct dxva_context` with decoder pointer, config, surface list/count, workaround flags, report id.
- **Dependencies:** Windows DXVA2 headers (`d3d9.h`, `dxva2api.h`).
- **Integration role:** External API bridge for legacy/manual DXVA2 integration.
- **Risks:** ABI-sensitive on Windows SDK types; misuse of surface array or workaround flags can break decode.
- **Study notes:** Distinguish this public struct from internal shared context (`FFDXVASharedContext`).

### `sources/multimedia/ffmpeg/libavcodec/dxva2_av1.c`
- **Purpose:** AV1 DXVA2/D3D11VA hwaccel glue: maps FFmpeg AV1 parser state into DXVA AV1 picture/tile buffers and submits them.
- **Important symbols/config:** `ff_dxva2_av1_fill_picture_parameters`, `dxva2_av1_decode_slice`, `commit_bitstream_and_slice_buffer`, hwaccel registrations for `dxva2/d3d11va/d3d11va2`.
- **Dependencies:** `AV1DecContext`, `DXVA_PicParams_AV1`, shared helpers from `dxva2_internal.h`.
- **Integration role:** Codec-specific adapter on top of `ff_dxva2_common_end_frame`.
- **Risks:** Tile-group assembly path can reallocate/copy many fragments; strict tile count cap (`MAX_TILES=256`) rejects extreme streams.
- **Study notes:** Verify mapping between AV1 syntax fields and DXVA struct bitfields; tile offsets are the most failure-prone area.

### `sources/multimedia/ffmpeg/libavcodec/dxva2_h264.c`
- **Purpose:** H.264 DXVA2/D3D11VA hwaccel implementation.
- **Important symbols/config:** `ff_dxva2_h264_fill_picture_parameters`, `ff_dxva2_h264_fill_scaling_lists`, short/long slice control handling based on `ConfigBitstreamRaw`, `commit_bitstream_and_slice_buffer`.
- **Dependencies:** H.264 decoder internals (`h264dec.h`, PPS/SPS/slice context), zigzag scan tables.
- **Integration role:** Converts parsed H.264 frame/slice state to DXVA buffers and executes via common backend.
- **Risks:** Reference list mapping and slice type/weight packing are subtle; workaround-dependent behavior (Intel ClearVideo, zigzag scaling-list mode) can affect correctness on specific GPUs.
- **Study notes:** Pay attention to short vs long slice mode differences and start-code reconstruction.

### `sources/multimedia/ffmpeg/libavcodec/dxva2_hevc.c`
- **Purpose:** HEVC DXVA2/D3D11VA hwaccel adapter.
- **Important symbols/config:** `ff_dxva2_hevc_fill_picture_parameters`, `ff_dxva2_hevc_fill_scaling_lists`, short-slice packing, conditional QM submission based on scaling-list flag.
- **Dependencies:** HEVC internal context/SPS/PPS/RPS data, DXVA HEVC structs.
- **Integration role:** HEVC-specific mapping layer to shared DXVA execution path.
- **Risks:** Bitfield packing of many SPS/PPS flags is dense and driver-sensitive; DPB/ref list population logic must stay in lockstep with HEVC decoder internals.
- **Study notes:** Trace `RefPicList` and `ref_list` generation carefully; those indices are central for hardware reference resolution.

### `sources/multimedia/ffmpeg/libavcodec/dxva2_internal.h`
- **Purpose:** Internal abstraction layer unifying DXVA2, D3D11VA, and optional D3D12VA access patterns/macros.
- **Important symbols/config:** `FFDXVASharedContext`, `AVDXVAContext` union, `DXVA_CONTEXT_*` macros, workaround flags (`SCALING_LIST_ZIGZAG`, `INTEL_CLEARVIDEO`), shared helper prototypes.
- **Dependencies:** Build-time config macros and multiple platform hwcontext headers.
- **Integration role:** Common contract across all DXVA hwaccel codec modules and `dxva2.c`.
- **Risks:** Macro-heavy polymorphism can hide type/field mistakes; behavior changes strongly with compile-time flags.
- **Study notes:** Understand macro expansion paths for each pixel format to debug cross-backend issues.

### `sources/multimedia/ffmpeg/libavcodec/dxva2_mpeg2.c`
- **Purpose:** MPEG-2 DXVA2/D3D11VA hwaccel implementation.
- **Important symbols/config:** Picture/QM/slice fillers (`ff_dxva2_mpeg2_fill_*`), `MAX_SLICES=1024`, bitstream repack and slice MB-count finalization.
- **Dependencies:** MPEG decoder internals (`mpegvideodec.h`, scan tables, bit reader).
- **Integration role:** Legacy codec hw offload module using common DXVA frame submission.
- **Risks:** Slice overflow handling is hard-fail; relies on precise MB indexing for final `wNumberMBsInSlice`.
- **Study notes:** This is a simpler reference implementation for understanding the generic DXVA codec pattern.

### `sources/multimedia/ffmpeg/libavcodec/dxva2_vc1.c`
- **Purpose:** VC-1/WMV3 DXVA2/D3D11VA hwaccel adapter.
- **Important symbols/config:** `ff_dxva2_vc1_fill_picture_parameters`, `ff_dxva2_vc1_fill_slice`, start-code injection logic in commit path (`0x0d/0x0c/0x0b` handling).
- **Dependencies:** VC-1 + MPEG common decoder structs, DXVA helpers.
- **Integration role:** Hardware submission path for VC-1 family with profile-/field-mode-specific parameter mapping.
- **Risks:** Many packed legacy flags (intensity compensation, interlace modes, range maps) are easy to regress; start-code rewriting can desync slice offsets if changed carelessly.
- **Study notes:** Compare with MPEG-2 module to isolate VC-1-specific quirks (markers, bfraction, field handling).

### `sources/multimedia/ffmpeg/libavcodec/dxva2_vp9.c`
- **Purpose:** VP9 DXVA2/D3D11VA hwaccel implementation.
- **Important symbols/config:** `ff_dxva2_vp9_fill_picture_parameters`, single short slice descriptor, reference map population, segmentation fields.
- **Dependencies:** `VP9SharedContext`, pixel format descriptor (`av_pix_fmt_desc_get`) for subsampling/bitdepth.
- **Integration role:** VP9-specific parameter marshal + common buffer submit.
- **Risks:** Assumes frame data contiguous enough for single slice metadata; incorrect `sw_pix_fmt` mapping breaks bitdepth/subsampling flags.
- **Study notes:** Good example of “single-slice full-frame” DXVA flow vs multi-slice codecs.

### `sources/multimedia/ffmpeg/libavcodec/dxvenc.c`
- **Purpose:** Resolume DXV encoder (currently DXT1 path), including texture compression and DXV opcode stream generation.
- **Important symbols/config:** `DXVEncContext`, `dxv_encode`, `dxv_compress_dxt1`, `PUSH_OP` macro (inverse of decoder `CHECKPOINT`), `DXV_ALIGN`, AVOption `format=dxt1`.
- **Dependencies:** `texturedsp` encoder hooks, FF hashtable utility, bytestream writer, `dxv.h`.
- **Integration role:** Produces `AV_CODEC_ID_DXV` packets with 12-byte header + compressed payload.
- **Risks:** Encoder supports only `DXV_FMT_DXT1`; buffer sizing heuristic is approximate; hash-table lookback tuning (`LOOKBACK_*`) affects compression/speed tradeoff.
- **Study notes:** Pair this with `dxv.c` to understand symmetry between encoder op emission and decoder op consumption.

### `sources/multimedia/ffmpeg/libavcodec/dynamic_hdr_vivid.c`
- **Purpose:** Parser from ITU-T T.35 payload bytes to `AVDynamicHDRVivid` metadata structures.
- **Important symbols/config:** `ff_parse_itu_t_t35_to_dynamic_hdr_vivid`, denominator constants for rational fields, nested parsing of tone-mapping/spline/saturation blocks.
- **Dependencies:** `get_bits` reader and `AVDynamicHDRVivid` schema.
- **Integration role:** Metadata ingestion utility for dynamic HDR Vivid side data processing.
- **Risks:** Bit-length checks are numerous and essential; there is a likely ordering bug where `tm_params->three_Spline_num` is used in a bounds check before being read from bitstream.
- **Study notes:** Validate parser against spec tables and fuzz malformed payloads; this code is sensitive to off-by-one/read-order issues.

### `sources/multimedia/ffmpeg/libavcodec/dynamic_hdr_vivid.h`
- **Purpose:** Public declaration for HDR Vivid T.35 parser helper.
- **Important symbols/config:** `ff_parse_itu_t_t35_to_dynamic_hdr_vivid(...)`.
- **Dependencies:** `libavutil/hdr_dynamic_vivid_metadata.h`.
- **Integration role:** Header interface consumed by callers that parse or attach HDR Vivid metadata.
- **Risks:** Minimal; correctness depends on caller-provided buffer validity and parser implementation.
- **Study notes:** Keep API contract in sync if metadata struct evolves.

