# Research: sources/multimedia/ffmpeg/libavcodec/interplayvideo.c

Source group: `group-023343-0ead75bab21b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/imm4.c`
- **Purpose:** Decoder for Infinity IMM4 intra/inter video into `AV_PIX_FMT_YUV420P` (JPEG range), using custom VLC-coded DCT coefficients and IDCT reconstruction.
- **Important symbols/config:** `IMM4Context`, static VLC tables (`cbplo_tab/cbphi_tab/blktype_tab/block_tab`), `decode_intra()`, `decode_inter()`, `decode_frame()`, `prev_frame` reference management, `hi/lo/factor` quant-like controls.
- **Dependencies:** `GetBitContext`, `BswapDSP` (word swap input), `IDCTDSP` (`idct_put/idct_add`), `copy_block*`, `ff_set_dimensions`, `ff_get_buffer`.
- **Integration role:** Standalone `FFCodec ff_imm4_decoder`; handles dynamic resolution signaling from packet header, with keyframe-only size change support.
- **Risks:** Bitstream-driven loops are bounded but sensitive to malformed VLC values; non-key size change is rejected; P-frames hard-fail without `prev_frame`; custom `hi/lo` paths can produce edge-case coefficient scaling.
- **Study notes:** Trace `type` (`0x19781977` I, `0x12250926` P), then macroblock path (`cbplo/cbphi/blktype`) to understand frame syntax.

### `sources/multimedia/ffmpeg/libavcodec/imm5.c`
- **Purpose:** Wrapper decoder for Infinity IMM5 that normalizes packet payload into H.264 or HEVC and delegates decoding to internal FFmpeg decoders.
- **Important symbols/config:** `IMM5Context` with `h264_avctx`/`hevc_avctx`; hardcoded `IMM5_units` SPS/PPS-like NAL prefixes; `imm5_decode_frame()` packet rewrite logic.
- **Dependencies:** Internal decoders `ff_h264_decoder`, `ff_hevc_decoder`; `avcodec_send_packet/receive_frame`, `av_packet_make_writable`.
- **Integration role:** Bridge codec (`AV_CODEC_ID_IMM5`) to mainstream decode pipelines while copying resulting stream properties back to caller `avctx`.
- **Risks:** Mutates `avpkt->data/size` in place; assumes specific header layout (`size>24`, `data[8]`, `index` mapping); no explicit draining path beyond normal receive behavior.
- **Study notes:** Verify index remap (`17->4`, `18->5`) and codec selector (`data[1]==0xA` => HEVC) against sample files.

### `sources/multimedia/ffmpeg/libavcodec/imx.c`
- **Purpose:** Decoder for Simbiosis IMX paletted video (`320x160`, `PAL8`) with simple opcode-based RLE/copy/history reconstruction.
- **Important symbols/config:** `SimbiosisIMXContext` (`pal`, `history[32768]`, `pos`), opcode handling in `imx_decode_frame()` via top 2 bits of control byte.
- **Dependencies:** `ff_reget_buffer`, `ff_copy_palette`, `GetByteContext` byte parsing.
- **Integration role:** Stateful frame decoder where key/non-key depends on palette updates and skip/copy operations.
- **Risks:** History buffer usage depends on bounded `pos`; malformed streams can force invalid history offsets; frame completeness relies on `x/y` progression logic.
- **Study notes:** Distinguish opcode `1,len==0` (history copy) from `1,len>0` (literal+history write), and opcode `0/3` skip semantics.

### `sources/multimedia/ffmpeg/libavcodec/indeo2.c`
- **Purpose:** Intel Indeo 2 decoder producing `YUV410P`, with VLC-driven per-plane delta reconstruction.
- **Important symbols/config:** `Ir2Context`, static `ir2_vlc`, `ir2_decode_plane()` (intra-like), `ir2_decode_plane_inter()` (inter delta add), `decode_delta` flag from `buf[18]`.
- **Dependencies:** `get_vlc2`, `indeo2data.h` tables (`ir2_tab`, `ir2_delta_table`), frame buffer reuse via `ff_reget_buffer`.
- **Integration role:** Legacy codec path with own entropy and delta model; U/V decoding intentionally swapped in bitstream order.
- **Risks:** Hardcoded payload start (`start=48`); strict code validity checks (`c<=0`, bounds); damaged bitstreams quickly return invalid-data errors.
- **Study notes:** Confirm semantic naming mismatch: comment says “intraframe” when `decode_delta` is true; verify on real streams.

### `sources/multimedia/ffmpeg/libavcodec/indeo2data.h`
- **Purpose:** Static data for Indeo2 entropy and delta reconstruction.
- **Important symbols/config:** `IR2_CODES=143`, `ir2_tab[code,length]` for VLC init, `ir2_delta_table[4][256]` for pixel delta lookup.
- **Dependencies:** Consumed by `indeo2.c` VLC/table-driven decode paths.
- **Integration role:** Pure data header; no runtime logic.
- **Risks:** Table corruption/porting mistakes would silently break decode quality; large constants are hard to audit manually.
- **Study notes:** Treat as authoritative codec constants; validate via bit-exact decode tests rather than line-by-line review.

### `sources/multimedia/ffmpeg/libavcodec/indeo3.c`
- **Purpose:** Full Indeo3 decoder (VQ + RLE + motion compensation + binary tree partitioning), output `YUV410P`.
- **Important symbols/config:** `Indeo3DecodeContext`, `Plane`/`Cell`, recursive `parse_bintree()`, `decode_cell()` with modes `0/1/3/4/10/11`, static `requant_tab`.
- **Dependencies:** `indeo3data.h` VQ tables, `HpelDSP` block copy helpers, bytestream+bitstream mixed parsing, FFmpeg buffer APIs.
- **Integration role:** Self-contained complex decoder with private double-buffered plane storage, then conversion to output frame in `output_plane()`.
- **Risks:** Recursion depth capped (`CELL_STACK_MAX=20`); many mode/RLE edge validations; unsupported features explicitly rejected (`8-bit pel`, halfpel MVs).
- **Study notes:** Start from `decode_frame_headers()` offsets/sizes, then `decode_plane()` and `parse_bintree()` to map control flow.

### `sources/multimedia/ffmpeg/libavcodec/indeo3data.h`
- **Purpose:** Indeo3 vector-quantization delta tables and table descriptors.
- **Important symbols/config:** Macro-compressed tables (`TAB_*`), endianness-aware packing (`PD`), `vqEntry vq_tab[24]` with dyad/quad parameters.
- **Dependencies:** Used directly by `indeo3.c` in `decode_cell_data()`.
- **Integration role:** Central codec model data for mode-dependent delta application.
- **Risks:** Endianness packing macros are correctness-critical; table sizes/indexes must stay aligned with `vq_tab` metadata.
- **Study notes:** Read `vqEntry` fields alongside `decode_cell_data()` to understand dyad vs quad code paths.

### `sources/multimedia/ffmpeg/libavcodec/indeo4.c`
- **Purpose:** Indeo Video Interactive v4 front-end decoder built on shared IVI framework (`ivi.*`), output `YUV410P`.
- **Important symbols/config:** `decode_pic_hdr()`, `decode_band_hdr()`, `decode_mb_info()`, transform map `transforms[]`, frame buffer switching policy.
- **Dependencies:** Heavy use of `ivi.h/ivi_dsp.h` helpers (`ff_ivi_decode_frame`, Huffman descriptors, tile/plane init), `indeo4data.h` scan/quant tables.
- **Integration role:** Supplies Indeo4-specific header parsing, band config, MB semantics; generic IVI engine performs coefficient/block decode.
- **Risks:** Multiple unsupported features rejected (`DCT transforms`, custom scan/quant, non-YVU9 subsampling); strict consistency checks can reject borderline streams.
- **Study notes:** Compare with indeo5 front-end to isolate IVI-common vs codec-specific behavior.

### `sources/multimedia/ffmpeg/libavcodec/indeo4data.h`
- **Purpose:** Indeo4 static constants: common sizes, scan patterns, quant matrices, quant index mapping.
- **Important symbols/config:** `ivi4_common_pic_sizes`, `scan_index_to_tab`, `ivi4_quant_*_{intra,inter}`, `quant_index_to_tab`.
- **Dependencies:** `indeo4.c` band header decode and dequant setup.
- **Integration role:** Data backbone for transform scan/dequant selection.
- **Risks:** Wrong index mapping would cause severe artifacts; mixed 8x8/4x4 table domains require careful index validation.
- **Study notes:** `quant_index_to_tab` is the key indirection to verify when debugging quantization mismatches.

### `sources/multimedia/ffmpeg/libavcodec/indeo5.c`
- **Purpose:** Indeo Video Interactive v5 front-end on shared IVI pipeline, with GOP-level config and frame-type-driven buffer policy.
- **Important symbols/config:** `decode_gop_header()`, `decode_pic_hdr()`, `decode_band_hdr()`, `decode_mb_info()`, frame type enum (`INTRA/INTER/SCAL/NOREF/NULL`).
- **Dependencies:** `ivi.h/ivi_dsp.h`, `indeo5data.h` quant/size tables, shared `ff_ivi_decode_frame`.
- **Integration role:** Defines v5 syntax, scalability gating, per-band inheritance flags, and motion/quant delta signaling.
- **Risks:** GOP invalidation path (`gop_invalid`) impacts subsequent frames; unsupported paths return patchwelcome (e.g., YV12, extended transform info); MV bounds checks are strict.
- **Study notes:** Follow `switch_buffers()` carefully; v5 has more frame-state branching than v4.

### `sources/multimedia/ffmpeg/libavcodec/indeo5data.h`
- **Purpose:** Indeo5 static tables for common sizes and base/scale quant matrices.
- **Important symbols/config:** `ivi5_common_pic_sizes`, `ivi5_base_quant_*`, `ivi5_scale_quant_*` for 8x8 and 4x4 intra/inter.
- **Dependencies:** Used by `indeo5.c` during GOP/band initialization.
- **Integration role:** Parameter source for runtime dequant matrix construction.
- **Risks:** Quant table mismatches propagate to all decoded bands; static arrays must align with expected quant-level ranges.
- **Study notes:** Focus on base+scale dual-table model; unlike indeo4, quant is level-scaled dynamically.

### `sources/multimedia/ffmpeg/libavcodec/intelh263dec.c`
- **Purpose:** Intel-specific H.263 picture header parser feeding FFmpeg’s generic H.263 decode engine.
- **Important symbols/config:** `ff_intel_h263_decode_picture_header()`, custom format handling, `pb_frame`, optional extended format/aspect ratio parsing.
- **Dependencies:** `h263.h/h263dec.h/mpegvideo*`, shared H.263 tables (`ff_h263_format`, `ff_h263_pixel_aspect`), generic decode callback `ff_h263_decode_frame`.
- **Integration role:** Codec variant shim (`AV_CODEC_ID_H263I`) that adapts nonstandard header semantics before standard macroblock decode.
- **Risks:** Many unsupported/ignored flags (SAC unsupported, reserved bits logged only); malformed marker fields trigger early failure.
- **Study notes:** Good candidate for fuzzing header parser because many conditional branches depend on bit-level markers.

### `sources/multimedia/ffmpeg/libavcodec/internal.h`
- **Purpose:** Core internal API/types for libavcodec runtime bookkeeping across encoders/decoders.
- **Important symbols/config:** `AVCodecInternal` (threading flags, packet/frame buffers, drain state, recon frame, hwaccel private), `STRIDE_ALIGN`, helper declarations.
- **Dependencies:** Pulls `avcodec.h`, `config.h`, optional LCMS support.
- **Integration role:** Shared internal contract used by codec core and many codecs; not codec-specific logic.
- **Risks:** ABI/semantic changes here ripple widely; fields like `draining`, `needs_close`, `buffer_pkt/frame` are lifecycle-critical.
- **Study notes:** Understand this struct before tracing generic send/receive behavior or threading bugs.

### `sources/multimedia/ffmpeg/libavcodec/interplayacm.c`
- **Purpose:** Interplay ACM audio decoder using bit-packed coefficient blocks, custom symbol modes, and inverse “juggle” reconstruction into signed 16-bit PCM.
- **Important symbols/config:** `InterplayACMContext`, static lookup builders (`mul_3x3/mul_3x5/mul_2x11`), filler modes (`k13/k24/t27/...`), `juggle_block()`.
- **Dependencies:** bitreader (`GetBitContext`), extradata-driven setup (`level/rows/max_samples`), FFmpeg audio buffer APIs.
- **Integration role:** Stateful packet-accumulating decoder (`bitstream_index/size`) with frame-size-dependent decode and flush behavior.
- **Risks:** Highly sensitive to bitstream integrity; many custom codebooks with explicit bounds; partial-packet buffering can desync if corrupted.
- **Study notes:** Decode path is `decode_block -> fill_block -> juggle_block`; instrument there for artifact/debug analysis.

### `sources/multimedia/ffmpeg/libavcodec/interplayvideo.c`
- **Purpose:** Interplay MVE video decoder supporting block-opcode formats `0x06`, `0x10`, `0x11`, plus 16bpp opcode variants.
- **Important symbols/config:** `IpvideoContext`, frame history (`last_frame`, `second_last_frame`), opcode handlers `0x0..0xF`, motion-copy helper `copy_from()`, format-specific pass logic.
- **Dependencies:** `HpelDSP` copy primitives, bytestream/bitstream readers, palette side-data handling.
- **Integration role:** Codec reconstructs frame from decoding map + payload; relies on demuxer packing map/video/skip regions together.
- **Risks:** Motion vectors are checked but still a major corruption surface; format-specific header sizing is strict; partial/missing maps fail quickly.
- **Study notes:** Start debugging by identifying `frame_format` branch and verifying map sizes/offset math before opcode-level analysis.

