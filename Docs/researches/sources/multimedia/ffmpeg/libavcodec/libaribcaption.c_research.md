# Research: sources/multimedia/ffmpeg/libavcodec/libaribcaption.c

Source group: `group-023348-359b597b55cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/lcldec.c`
- **Purpose:** Decoder for LCL video variants (`MSZH`, `ZLIB`) with multiple pixel organizations (RGB24 and several YUV layouts), optional PNG-like delta filter, and colorspace unpacking into FFmpeg frames.
- **Important symbols/config:** `LclDecContext`, `mszh_decomp()`, `zlib_decomp()`, `decode_frame()`, `decode_init()/decode_end()`, flags like `FLAG_MULTITHREAD`, `FLAG_PNGFILTER`, and image/compression enums from `lcl.h`.
- **Dependencies:** FFmpeg core decode/thread/buffer APIs, `libavutil` memory/pixel helpers, optional zlib (`CONFIG_ZLIB_DECODER`, `zlib_wrapper.h`).
- **Integration role:** Registers `ff_mszh_decoder` and `ff_zlib_decoder`; consumes stream `extradata` to determine format/compression and fills planar/interleaved output.
- **Risks:** Many bitstream-shape assumptions and manual bounds logic; legacy edge-case acceptance (`YUV420 306x306 missing 2 bytes`) may hide malformed inputs; custom back-reference decompressor is sensitive to offset/count correctness.
- **Study notes:** Focus on `decode_init()` (dimension/pixfmt validation) and `decode_frame()`’s three phases: decompress, optional PNG filter reverse transform, per-imgtype unpack.

### `sources/multimedia/ffmpeg/libavcodec/lclenc.c`
- **Purpose:** Experimental LCL ZLIB encoder for `BGR24`.
- **Important symbols/config:** `LclEncContext`, `encode_init()`, `encode_frame()`, `encode_end()`, `ff_zlib_encoder`.
- **Dependencies:** zlib deflate via `ff_deflate_init`/`deflate*`, FFmpeg packet alloc and codec registration.
- **Integration role:** Produces LCL-compatible extradata (8 bytes) and zlib-compressed scanlines (bottom-up order).
- **Risks:** Hardcoded pixel format support (`AV_PIX_FMT_BGR24` only); returns generic `-1` on several errors (less diagnostic fidelity); no advanced rate/quality controls beyond zlib compression level.
- **Study notes:** Encoder mirrors decoder’s RGB24 expectations; verify extradata fields `[4..7]` for interoperability.

### `sources/multimedia/ffmpeg/libavcodec/leaddata.h`
- **Purpose:** Static Huffman code-length tables for LEAD MCMP decoder.
- **Important symbols/config:** `luma_dc_len`, `chroma_dc_len`, `luma_ac_len`, `chroma_ac_len`.
- **Dependencies:** Consumed by `leaddec.c` VLC table initialization.
- **Integration role:** Codec-specific entropy model definition.
- **Risks:** Table corruption or mismatch would break VLC build/bitstream decode determinism.
- **Study notes:** AC arrays are long and mostly `16` tails; cross-check against format spec or reference implementation when debugging decode mismatches.

### `sources/multimedia/ffmpeg/libavcodec/leaddec.c`
- **Purpose:** Decoder for LEAD MCMP video, JPEG-like block entropy + dequant + IDCT path.
- **Important symbols/config:** static VLC tables, `lead_init_static_data()`, `calc_dequant()`, `decode_block()`, `lead_decode_frame()`, `ff_lead_decoder`.
- **Dependencies:** FFmpeg bitstream/VLC, JPEG quant/value tables (`ff_mjpeg_*`), block DSP + IDCT DSP, `copy_block8`.
- **Integration role:** Translates LEAD packets into `YUV420P`/`YUV444P`, handling special format variants (`zero`, `fields`, `yuv20p_half`).
- **Risks:** Complex format branching and edge clipping paths (notably partial chroma rows) are easy regression points; low-level bitstream transforms (`^0x80`, stuffed `0xFF00`) must remain exact.
- **Study notes:** Start from format switch (`buf+4`) then follow macroblock traversal differences per mode.

### `sources/multimedia/ffmpeg/libavcodec/leb.h`
- **Purpose:** Inline helpers to parse unsigned LEB128-like values from `GetBitContext`.
- **Important symbols/config:** `get_leb()` (truncates above `UINT_MAX`), `get_leb128()` (`int64_t`).
- **Dependencies:** `get_bits.h`.
- **Integration role:** Shared utility header for codecs/parsers needing compact varint decode.
- **Risks:** Silent truncation behavior in `get_leb()` can hide oversize encoded values unless caller validates ranges.
- **Study notes:** Both functions cap reads to 8 bytes; semantics differ mainly in output width and truncation policy.

### `sources/multimedia/ffmpeg/libavcodec/libaom.c`
- **Purpose:** Small shared helper for libaom wrappers.
- **Important symbols/config:** `ff_aom_image_copy_16_to_8()`.
- **Dependencies:** `AVPixFmtDescriptor`, `aom_image`.
- **Integration role:** Handles libaom edge case where high-bitdepth storage is used for 8-bit output.
- **Risks:** Implicit truncation from 16-bit samples to 8-bit; assumes plane layout/strides are coherent.
- **Study notes:** Used by both decode and recon-frame encode paths.

### `sources/multimedia/ffmpeg/libavcodec/libaom.h`
- **Purpose:** Declaration header for shared libaom helper(s).
- **Important symbols/config:** `ff_aom_image_copy_16_to_8()`.
- **Dependencies:** libaom `aom_image.h`, FFmpeg `AVFrame`.
- **Integration role:** Common ABI between `libaom.c`, `libaomdec.c`, `libaomenc.c`.
- **Risks:** Minimal; mostly interface consistency.
- **Study notes:** Keep in sync with helper implementation and include ordering.

### `sources/multimedia/ffmpeg/libavcodec/libaomdec.c`
- **Purpose:** AV1 decoder wrapper over libaom (`libaom-av1`).
- **Important symbols/config:** `aom_init()`, `set_pix_fmt()`, `decode_metadata_*()`, `aom_decode()`, `ff_libaom_av1_decoder`.
- **Dependencies:** libaom decode API, FFmpeg frame/buffer/color APIs, ITU-T T.35 metadata parsing, HDR10+ side data.
- **Integration role:** Converts `aom_image` to FFmpeg frames, maps pixel formats/profiles/range/color metadata, handles dynamic resolution changes.
- **Risks:** Pixfmt/profile mapping drift with new libaom formats; metadata decode failures are fatal for frame output; thread cap hard-limited to 16.
- **Study notes:** Metadata path currently meaningful for ITU-T T.35 HDR10+ payloads; color/profile logic is centralized in `set_pix_fmt()`.

### `sources/multimedia/ffmpeg/libavcodec/libaomenc.c`
- **Purpose:** AV1 encoder wrapper over libaom (`libaom-av1`) with extensive option surface.
- **Important symbols/config:** `AOMContext`, large AVOption table, `aom_init()`, tiling logic (`choose_tiling()`), frame queue/output (`queue_frames()`), metadata injection (`add_hdr_plus`, `add_hdr_smpte2094_app5`, DoVi).
- **Dependencies:** libaom encode/control APIs, FFmpeg rate-control/BSF/side-data paths, Dolby Vision and HDR metadata helpers.
- **Integration role:** Main glue translating FFmpeg encode settings to libaom config/controls, emitting packets/stats/recon frames.
- **Risks:** Large feature matrix + many codecctl knobs can create version/ABI fragility; tiling/superblock constraints are error-prone; two-pass stats decode/encode path must stay consistent.
- **Study notes:** Read in layers: config defaults -> FFmpeg overrides -> `aom_codec_enc_init` -> control calls -> packet queueing.

### `sources/multimedia/ffmpeg/libavcodec/libaribb24.c`
- **Purpose:** ARIB STD-B24 subtitle decoder wrapper using `libaribb24`, outputting ASS.
- **Important symbols/config:** `Libaribb24Context`, profile-dependent ASS header generation, region styling in `libaribb24_handle_regions()`, options (`aribb24-base-path`, `aribb24-skip-ruby-text`, `default_profile`).
- **Dependencies:** `aribb24` parser/decoder APIs, FFmpeg ASS subtitle helpers.
- **Integration role:** Parses PES caption data, decodes regions, maps style/color/font-scale into ASS events.
- **Risks:** Region linked-list growth requires explicit decoder finalize per packet (already done); profile mismatch causes hard failure; styling is partial (positioning TODO).
- **Study notes:** End-display-time is driven by library time; ruby suppression is optional and profile-font-size based.

### `sources/multimedia/ffmpeg/libavcodec/libaribcaption.c`
- **Purpose:** ARIB STD-B24 subtitle decoder wrapper using `libaribcaption`, supporting `text`, `ASS`, and `bitmap` subtitle outputs.
- **Important symbols/config:** `ARIBCaptionContext`, CLUT management functions, transfer functions (`aribcaption_trans_*`), renderer/decoder init, rich AVOptions (`sub_type`, `caption_encoding`, font/stroke/ruby/background controls, canvas size).
- **Dependencies:** libaribcaption decoder/renderer APIs, FFmpeg subtitle/ASS utilities, buffer/print helpers.
- **Integration role:** Full-feature subtitle pipeline with optional rendering and style transformation, including profile-aware geometry handling.
- **Risks:** Bitmap CLUT quantization/overflow can degrade color fidelity; many option interactions (stroke/background/ruby) can produce unexpected style output; memory paths are complex in fail branches.
- **Study notes:** Distinguish decode stage (caption objects) from render/emit stage (subtitle rectangles). ASS single-rect mode is a compatibility workaround.

### `sources/multimedia/ffmpeg/libavcodec/libavcodec.v`
- **Purpose:** Linker version script controlling symbol visibility for `libavcodec`.
- **Important symbols/config:** exports `av_*`, `avcodec_*`, `avpriv_*`, `avsubtitle_free`; localizes everything else.
- **Dependencies:** Toolchain linker support for version scripts.
- **Integration role:** ABI surface governance and symbol hiding.
- **Risks:** Over-exporting (`avpriv_*`) can accidentally broaden external dependency surface; script changes can break downstream link expectations.
- **Study notes:** Critical for shared-library ABI hygiene, not runtime codec logic.

### `sources/multimedia/ffmpeg/libavcodec/libcelt_dec.c`
- **Purpose:** File unavailable in provided workspace snapshot.
- **Important symbols/config:** Not inspectable (`No such file or directory`).
- **Dependencies:** Unknown from this work item.
- **Integration role:** Likely optional external decoder wrapper given naming, but not confirmable here.
- **Risks:** Manifest/worktree mismatch; research completeness gap.
- **Study notes:** Reconcile source tree revision or path before further analysis.

### `sources/multimedia/ffmpeg/libavcodec/libcodec2.c`
- **Purpose:** Wrapper encoder/decoder for Codec2 speech codec (`libcodec2`).
- **Important symbols/config:** `LibCodec2Context`, shared init `libcodec2_init_common()`, mode handling via extradata/options (`codec2utils.h`), `ff_libcodec2_decoder/encoder`.
- **Dependencies:** `codec2/codec2.h`, FFmpeg audio encode/decode helpers, channel-layout APIs.
- **Integration role:** Bridges FFmpeg `AV_CODEC_ID_CODEC2` streams to libcodec2 modes, enforces mono/8kHz S16 framing.
- **Risks:** Mode compatibility depends on linked libcodec2 version; packet decode truncates to full frames (`pkt->size / block_align`) with no residual handling.
- **Study notes:** Decoder mode comes from extradata; encoder writes mode into extradata for downstream decode.

### `sources/multimedia/ffmpeg/libavcodec/libdav1d.c`
- **Purpose:** AV1 decoder wrapper for dav1d (`libdav1d`), including metadata side-data extraction.
- **Important symbols/config:** `Libdav1dContext`, custom picture allocator/pool, extradata parser, receive loop (`libdav1d_receive_frame_internal`), T.35 metadata parser (A53 CC, HDR10+, DoVi, SMPTE 2094-40, LCEVC), options (`max_frame_delay`, `oppoint`, `alllayers`).
- **Dependencies:** dav1d API, FFmpeg AV1/metadata helpers, DoVi parser/attach, buffer pool/image helpers.
- **Integration role:** High-performance external AV1 decode path with rich side-data propagation and optional grain behavior.
- **Risks:** API-version conditionals (`FF_DAV1D_VERSION_AT_LEAST`) create behavior differences across builds; allocator alignment/pool sizing must stay correct; metadata parsing branches are complex and partially permissive.
- **Study notes:** Good reference for robust packet->frame plumbing and side-data attachment in receive-frame style decoders.

### `sources/multimedia/ffmpeg/libavcodec/libdavs2.c`
- **Purpose:** AVS2 video decoder wrapper using `davs2`.
- **Important symbols/config:** `DAVS2Context`, `davs2_init()`, `davs2_decode_frame()`, `davs2_dump_frames()`, delayed-frame flush handling.
- **Dependencies:** davs2 API (`davs2.h`), AVS2 framerate table (`avs2.h`), FFmpeg decode APIs.
- **Integration role:** Sends packets to external decoder, copies returned planes into FFmpeg-owned buffers, maps frame type/pixfmt/timing.
- **Risks:** Extra frame copy cost (no zero-copy); limited error granularity (`AVERROR_EXTERNAL` on many failures); relies on library header info for dimensions/format.
- **Study notes:** `davs2_dump_frames()` handles both header-only and frame output paths; watch `has_b_frames` heuristic.

### `sources/multimedia/ffmpeg/libavcodec/libfdk-aacdec.c`
- **Purpose:** AAC decoder wrapper over Fraunhofer FDK AAC library.
- **Important symbols/config:** `FDKAACDecContext`, option set (concealment, DRC knobs, downmix, limiter), init via `aacDecoder_Open/ConfigRaw/SetParam`, decode loop (`aacDecoder_Fill` + `aacDecoder_DecodeFrame`), stream-info channel mapping.
- **Dependencies:** `fdk-aac` API, FFmpeg channel-layout/frame APIs, compile-time feature gates by library version.
- **Integration role:** External AAC decode backend with configurable DRC/downmix behavior and FFmpeg frame emission.
- **Risks:** Channel layout derivation from FDK channel types can fall back to `UNSPEC`; version-dependent behavior (`outputDelay`, limiter, extra DRC controls) changes runtime semantics.
- **Study notes:** Delay compensation path (FDK >= 2.5.10) explicitly drops initial samples and flushes tail samples; important for sync-sensitive workflows.

