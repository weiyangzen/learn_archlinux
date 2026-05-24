# Research: sources/multimedia/ffmpeg/libavcodec/webp_parser.c

Source group: `group-023404-a2304707f101`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/webp.c`
- **Purpose:** Full WebP decoder implementation for still images and (optionally) animated WebP, supporting VP8 (lossy), VP8L (lossless), alpha, ICC/EXIF/XMP side data, and RIFF chunk parsing.
- **Important symbols/config:** `WebPContext`, `AnimatedWebPContext`, `ImageContext`, `HuffReader`; flags like `VP8X_FLAG_*`; transform enums (`PREDICTOR_TRANSFORM`, `COLOR_TRANSFORM`, etc.); `FFCodec ff_webp_decoder` and `ff_webp_anim_decoder` under `CONFIG_WEBP_ANIM_DECODER`.
- **Dependencies:** FFmpeg core decode APIs (`decode.h`, `thread.h`), VP8 decoder (`vp8.h`/`ff_vp8_decode_frame`), bit/byte readers (`get_bits`, `bytestream`), metadata helpers (`exif_internal.h`, side-data APIs), colorspace macros.
- **Integration role:** Central WebP codec entrypoint in `libavcodec`; maps container chunks to decoding paths and publishes decoded frames + metadata side data; animated variant composes subframes onto a canvas.
- **Risks:** Very high parser/bitstream complexity; many bounds/overflow checks but still sensitive to malformed inputs; transform order/state coupling (`nb_transforms`, `reduced_width`); blend/alpha paths are easy regression points; animation disposal/blending semantics must match spec behavior.
- **Study notes:** Trace flow in order: RIFF chunk loop → `vp8_lossy_decode_frame`/`vp8_lossless_decode_frame` → VP8L entropy+transform pipeline → optional alpha decode/filter → metadata attach. For animated files, focus on `prepare_canvas` + `blend_subframe_into_canvas`.

## `sources/multimedia/ffmpeg/libavcodec/webp_parser.c`
- **Purpose:** Packet parser that finds and outputs complete RIFF/WEBP frames from byte stream input.
- **Important symbols/config:** `WebPParseContext` (`ParseContext pc`, `fsize`, `remaining_size`), `webp_parse()`, `ff_webp_parser`.
- **Dependencies:** Generic parser framework (`parser.h`, `parser_internal.h`), endian helpers (`av_bswap32`), frame assembly (`ff_combine_frame`).
- **Integration role:** Upstream framing stage before decode when demuxed packets may be partial/concatenated.
- **Risks:** Stateful sync logic (`frame_start_found`, `state64`) can desync on malformed/trailing junk; size handling must avoid overflow and negative `next` behavior.
- **Study notes:** Verify transitions around `restart:` and handling of `remaining_size` to understand re-sync and incremental buffering.

## `sources/multimedia/ffmpeg/libavcodec/webvttdec.c`
- **Purpose:** Decodes WebVTT cue payload text into ASS subtitle rectangles.
- **Important symbols/config:** `webvtt_event_to_ass()`, replacement tables `webvtt_tag_replace` and `webvtt_valid_tags`, `ff_webvtt_decoder`.
- **Dependencies:** ASS helper layer (`ass.h`, `FFASSDecoderContext`, `ff_ass_add_rect`), `AVBPrint`.
- **Integration role:** Text-subtitle codec bridge from WebVTT syntax to internal ASS-formatted subtitle rendering path.
- **Risks:** Limited tag support (`i/b/u` only), potential behavior gaps for advanced WebVTT markup/settings, entity conversion order sensitivity.
- **Study notes:** Check escaping strategy for `{` and `\` to avoid ASS injection/format conflicts.

## `sources/multimedia/ffmpeg/libavcodec/webvttenc.c`
- **Purpose:** Encodes ASS subtitle events into WebVTT-compatible text markup.
- **Important symbols/config:** `WebVTTContext`, style stack (`WEBVTT_STACK_SIZE`, push/pop/find), callbacks (`webvtt_callbacks`) for ASS override parsing, `ff_webvtt_encoder`.
- **Dependencies:** ASS split/parser utilities (`ass_split.h`, `ff_ass_split_*`), `AVBPrint`.
- **Integration role:** Reverse bridge of decoder path: converts internal ASS dialogue/styling to WebVTT output text.
- **Risks:** Tag stack overflow/imbalance risk (logged), unsupported styles (`strikethrough` ignored), partial style fidelity vs ASS feature set.
- **Study notes:** The callback-driven ASS override walk (`ff_ass_split_override_codes`) is the core; study stack behavior on nested/open-ended tags.

## `sources/multimedia/ffmpeg/libavcodec/wma.c`
- **Purpose:** Shared WMA core routines used by WMA1/2 codec paths: init, VLC table prep, spectral run-level decode, teardown.
- **Important symbols/config:** `ff_wma_init`, `ff_wma_end`, `ff_wma_run_level_decode`, `init_coef_vlc`, `ff_wma_total_gain_to_bits`, `ff_wma_get_large_val`.
- **Dependencies:** WMA headers/tables (`wma.h`, `wma_common.h`, `wma_freqs.h`, `wmadata.h`), MDCT/window setup, VLC init APIs.
- **Integration role:** Common algorithmic substrate for both decoder (`wmadec.c`) and encoder (`wmaenc.c`).
- **Risks:** Many rate/size heuristics and table-selection branches; incorrect parameterization can break decode; RLE escape handling is fragile to malformed bitstreams.
- **Study notes:** Start with `ff_wma_init` (frame/block/exponent/VLC setup), then `ff_wma_run_level_decode` for spectral unpacking semantics.

## `sources/multimedia/ffmpeg/libavcodec/wma.h`
- **Purpose:** Core WMA shared declarations/constants/context structure.
- **Important symbols/config:** `WMACodecContext` (full per-stream state), block constants (`BLOCK_*`), `CoefVLCTable`, APIs declared for init/end/run-level decode.
- **Dependencies:** FFmpeg tx/bitstream/float DSP headers.
- **Integration role:** Contract layer between common code and codec-specific encode/decode implementations.
- **Risks:** Large mutable context with many coupled fields; misuse of block-size/exponent fields can cascade into decode/encode errors.
- **Study notes:** Map field groups: configuration flags, band/exponent tables, coefficient VLC tables, transform buffers, bit-reservoir state.

## `sources/multimedia/ffmpeg/libavcodec/wma_common.c`
- **Purpose:** Utility to compute WMA frame length exponent from sample rate/version/flags.
- **Important symbols/config:** `ff_wma_get_frame_len_bits(sample_rate, version, decode_flags)`.
- **Dependencies:** `wma_common.h`.
- **Integration role:** Used by shared init to derive frame/block sizes consistently.
- **Risks:** Version/flag branch correctness is critical; wrong frame length breaks all downstream bit parsing and MDCT dimensions.
- **Study notes:** Pay attention to version 3 adjustments (`decode_flags & 0x6`) though this file is shared beyond just WMA1/2.

## `sources/multimedia/ffmpeg/libavcodec/wma_common.h`
- **Purpose:** Declaration header for shared WMA common helper(s).
- **Important symbols/config:** Prototype for `ff_wma_get_frame_len_bits`.
- **Dependencies:** None beyond include guards.
- **Integration role:** Minimal interface boundary for common WMA logic.
- **Risks:** Low; mostly API consistency risk.
- **Study notes:** Keep aligned with implementation signature and callers.

## `sources/multimedia/ffmpeg/libavcodec/wma_freqs.c`
- **Purpose:** Defines critical frequency band boundaries used for exponent band construction.
- **Important symbols/config:** `ff_wma_critical_freqs[25]`.
- **Dependencies:** `wma_freqs.h`.
- **Integration role:** Input table for dynamic band partitioning in `ff_wma_init`.
- **Risks:** Table integrity directly affects psychoacoustic band mapping and decode quality.
- **Study notes:** Cross-check usage where sample-rate-scaled band edges are converted to MDCT-bin counts.

## `sources/multimedia/ffmpeg/libavcodec/wma_freqs.h`
- **Purpose:** Declaration header for critical-frequency table.
- **Important symbols/config:** `extern const uint16_t ff_wma_critical_freqs[25];`
- **Dependencies:** stdint + include guards.
- **Integration role:** Small linkage interface for frequency table consumers.
- **Risks:** Low, mostly declaration mismatch risk.
- **Study notes:** None beyond symbol linkage.

## `sources/multimedia/ffmpeg/libavcodec/wmadata.h`
- **Purpose:** Static WMA coding tables: exponent band presets, Huffman codebooks, level/run metadata, and assembled `coef_vlcs`.
- **Important symbols/config:** `exponent_band_*`, `ff_wma_hgain_hufftab`, `ff_wma_lsp_codebook`, `coef{0..5}_huffcodes/huffbits`, `levels{0..5}`, `coef_vlcs[6]`.
- **Dependencies:** `wma.h` constants/types.
- **Integration role:** Data backbone for VLC initialization and exponent handling in both encode/decode.
- **Risks:** Very high sensitivity to corruption or indexing mistakes; tables are large and hard to review manually.
- **Study notes:** Treat as canonical constants; validate usage paths (`init_coef_vlc`, `ff_vlc_init_from_lengths`) rather than line-by-line table auditing first.

## `sources/multimedia/ffmpeg/libavcodec/wmadec.c`
- **Purpose:** WMA v1/v2 decoder implementation: init, block/frame/superframe decode, bit reservoir handling, exponent/coefficient decode, IMDCT/window overlap-add.
- **Important symbols/config:** `wma_decode_init`, `decode_exp_vlc`/`decode_exp_lsp`, `wma_decode_block`, `wma_decode_frame`, `wma_decode_superframe`, `flush`, codec registrations `ff_wmav1_decoder`/`ff_wmav2_decoder`.
- **Dependencies:** Common WMA core (`wma.c/.h`), AAC scalefactor VLC tables, AVTX MDCT, Float DSP ops, bit readers.
- **Integration role:** Main runtime consumer of WMA shared setup/tables; outputs planar float audio.
- **Risks:** Dense bitstream state machine with many conditional branches (`use_bit_reservoir`, variable block len, noise coding, ms stereo); error handling resets reservoir state and can impact stream recovery.
- **Study notes:** Decode path order matters: block-size state → gain/nb_coefs → exponents → spectral RLE → normalization/noise synthesis → MS stereo combine → IMDCT/window/add.

## `sources/multimedia/ffmpeg/libavcodec/wmaenc.c`
- **Purpose:** WMA v1/v2 encoder implementation (FLTP input): MDCT analysis, exponent writing, run-level coding, packet/superframe output.
- **Important symbols/config:** `encode_init`, `apply_window_and_mdct`, `encode_exp_vlc`, `encode_block`, `encode_frame`, `encode_superframe`, codec registrations `ff_wmav1_encoder`/`ff_wmav2_encoder`.
- **Dependencies:** Shared WMA core (`ff_wma_init`, tables in `WMACodecContext`), AVTX MDCT, bit writer APIs.
- **Integration role:** Production encoder path paired with shared WMA internals; sets extradata, block alignment, frame size.
- **Risks:** Several branches explicitly unimplemented (`av_unreachable` for variable block length, bit reservoir, LSP exponent mode); quality/rate control is simplistic (`total_gain` search) and may fail for hard content/low bitrate.
- **Study notes:** This encoder is intentionally constrained; verify assumptions in `encode_init` (`flags2=1`, no reservoir/variable blocks) before extending features.

