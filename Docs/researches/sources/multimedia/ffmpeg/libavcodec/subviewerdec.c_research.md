# Research: sources/multimedia/ffmpeg/libavcodec/subviewerdec.c

Source group: `group-023382-64443f76d8dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/speexdata.h`
- **Purpose:** Static Speex decode tables: LSP codebooks, excitation shape codebooks, gain quantizers, highband thresholds, QMF/LPC helper constants.
- **Important symbols/config:** `high_lsp_cdbk*`, `exc_*_table`, `gain_cdbk_*`, `cdbk_nb_*`, `hexc*`, `shift_filt`, `vbr_hb_thresh`, `vbr_uhb_thresh`, `h0`, `gc_quant_bound`, `wb_skip_table`, excitation gain quant bound/level arrays.
- **Dependencies:** Includes `libavutil/common.h`; consumed directly by `speexdec.c`.
- **Integration role:** Central numeric payload for narrowband/wideband/unquant paths; decoder behavior and bitstream compatibility are table-driven here.
- **Risks:** Table index math must match bit widths exactly; any accidental edits silently change decoded audio quality/bitstream behavior.
- **Study notes:** Map each table to its reader in `speexdec.c` (LSP, LTP gain, innovation) to understand mode-dependent decode flow.

## FILE: `sources/multimedia/ffmpeg/libavcodec/speexdec.c`
- **Purpose:** Full Speex audio decoder for NB/WB/UWB modes, including bitstream parsing, submode dispatch, LSP/LTP/innovation reconstruction, synthesis, stereo in-band handling.
- **Important symbols/config:** `SpeexContext`, `DecoderState`, `SpeexMode`, `SpeexSubmode`, `ltp_params_*`, `split_cb_*`, constants (`NB_FRAME_SIZE`, `NB_SUBFRAME_SIZE`, `NB_PITCH_*`), decode entrypoints `nb_decode`, `sb_decode`, `speex_decode_frame`.
- **Dependencies:** FFmpeg core (`avcodec.h`, `get_bits.h`, `decode.h`, `codec_internal.h`), float DSP (`avpriv_float_dsp_alloc`), tables from `speexdata.h`.
- **Integration role:** Registered as `ff_speex_decoder`; parses extradata/header, decodes packets to float PCM, optionally reconstructs stereo from in-band params.
- **Risks:** Heavy dependence on valid bitstream lengths; many mode-specific branches. `inner_prod()` assumes `len` multiple of 8. `nb_decode` pitch clamp uses `FFMIN(pit_max, NB_PITCH_START)` (suspicious; worth checking against upstream intent).
- **Study notes:** Start at `speex_decode_frame` → mode decode (`speex_modes[s->mode].decode`) → per-subframe LTP + innovation + LPC synthesis.

## FILE: `sources/multimedia/ffmpeg/libavcodec/srtdec.c`
- **Purpose:** SubRip subtitle decoder converting SRT payload (with optional position side data) into ASS rectangles.
- **Important symbols/config:** `srt_to_ass`, `srt_decode_frame`; position scaling uses `ASS_DEFAULT_PLAYRESX/Y` and assumes DVD-space `720x480`.
- **Dependencies:** `ass.h`, `htmlsubtitles.h`, `avstring`, side-data helpers.
- **Integration role:** Provides both deprecated `ff_srt_decoder` and current `ff_subrip_decoder` (same implementation).
- **Risks:** Position mapping is heuristic; malformed HTML-like markup handling depends on `ff_htmlmarkup_to_ass`.
- **Study notes:** Decoder is intentionally thin; real text transformation is delegated to ASS/HTML subtitle helpers.

## FILE: `sources/multimedia/ffmpeg/libavcodec/srtenc.c`
- **Purpose:** Encodes ASS subtitle events to SubRip (`subrip`/`srt`) or plain `text`, with style/tag translation.
- **Important symbols/config:** `SRTContext`, tag stack (`SRT_STACK_SIZE`), callbacks (`srt_callbacks`, `text_callbacks`), `encode_frame`.
- **Dependencies:** `ass_split.h`, `ass.h`, `AVBPrint`, FFmpeg subtitle codec hooks.
- **Integration role:** Converts parsed ASS override codes into SRT-compatible tags (`<b>`, `<i>`, `<u>`, `<font...>`) and optional `{\anN}` alignment tag.
- **Risks:** Tag stack overflow logs error but continues; nested style cancellation/reopen logic can be tricky for complex ASS scripts.
- **Study notes:** Follow callback pipeline: `ff_ass_split_dialog` → `ff_ass_split_override_codes` → stack-based open/close emission.

## FILE: `sources/multimedia/ffmpeg/libavcodec/startcode.c`
- **Purpose:** Fast scan for candidate zero bytes used by start-code parsers (MPEG/VC-1/H.26x families).
- **Important symbols/config:** `ff_startcode_find_candidate_c`; optimized unaligned 32/64-bit zero-byte detection with bit tricks.
- **Dependencies:** `intreadwrite.h`, `config.h` (`HAVE_FAST_UNALIGNED`, `HAVE_FAST_64BIT`).
- **Integration role:** Low-level primitive used before full start-code matching.
- **Risks:** Correctness depends on guaranteed input padding (`AV_INPUT_BUFFER_PADDING_SIZE`) and architecture macros.
- **Study notes:** Two-phase scan: word-at-a-time fast path, then byte tail fallback.

## FILE: `sources/multimedia/ffmpeg/libavcodec/startcode.h`
- **Purpose:** Public/private declarations for start-code search helpers.
- **Important symbols/config:** `avpriv_find_start_code`, `ff_startcode_find_candidate_c`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Shared header for codec parsers requiring Annex B / start-code style scanning.
- **Risks:** API is tiny; primary risk is misuse of stateful `avpriv_find_start_code`.
- **Study notes:** Pair with implementations in this and adjacent parser modules.

## FILE: `sources/multimedia/ffmpeg/libavcodec/subviewerdec.c`
- **Purpose:** SubViewer subtitle decoder to ASS text.
- **Important symbols/config:** `subviewer_event_to_ass` maps `[br]` and line breaks to `\N`; `subviewer_decode_frame`.
- **Dependencies:** `ass.h`, `AVBPrint`, subtitle codec internals.
- **Integration role:** Registered as `ff_subviewer_decoder`; emits ASS rectangles via `ff_ass_add_rect`.
- **Risks:** Minimal validation; payload is treated as text blob with lightweight token replacement.
- **Study notes:** Simpler than SRT path: no style parsing, mostly newline normalization.

## FILE: `sources/multimedia/ffmpeg/libavcodec/sunrast.c`
- **Purpose:** Decoder for Sun Rasterfile images (`.sun/.ras/...`) with optional palette and RLE.
- **Important symbols/config:** Header parsing (`RAS_MAGIC`, `type`, `maptype`, `depth`), RLE handling for `RT_BYTE_ENCODED`, depth/pix_fmt mapping logic.
- **Dependencies:** `sunrast.h`, FFmpeg decode helpers (`ff_set_dimensions`, `ff_get_buffer`), memory/endianness utils.
- **Integration role:** Registered as `ff_sunrast_decoder`; outputs frame pixels/palette in FFmpeg pixel formats.
- **Risks:** Complex bounds/padding logic; malformed headers can trigger many error exits. Palette + sub-8bpp unpack path is easy to regress.
- **Study notes:** Decode flow: validate header → choose pix_fmt → read palette → decode scanlines (raw or RLE) → bitplane unpack for 1/4bpp paletted.

## FILE: `sources/multimedia/ffmpeg/libavcodec/sunrast.h`
- **Purpose:** Sun Raster constants and enum-like defines.
- **Important symbols/config:** `RAS_MAGIC`, map types (`RMT_*`), raster types (`RT_*`), `RLE_TRIGGER`.
- **Dependencies:** None beyond preprocessor.
- **Integration role:** Shared by sunrast encoder/decoder for format compatibility.
- **Risks:** Incorrect constant edits break interoperability immediately.
- **Study notes:** Useful to align decoder/encoder behavior on supported vs patchwelcome types.

## FILE: `sources/multimedia/ffmpeg/libavcodec/sunrastenc.c`
- **Purpose:** Sun Raster image encoder with optional run-length compression.
- **Important symbols/config:** `SUNRASTContext`, `sunrast_image_write_header`, `sunrast_image_write_image`, AVOption `rle` (mapped to `type`).
- **Dependencies:** `bytestream.h`, `opt.h`, `sunrast.h`, FFmpeg encode API.
- **Integration role:** Registered as `ff_sunrast_encoder`; supports `BGR24`, `PAL8`, `GRAY8`, `MONOWHITE`.
- **Risks:** RLE path recalculates payload length post-write; header length update must stay in sync. Palette writing assumes 256-entry layout for PAL8.
- **Study notes:** Size preallocation uses worst-case formula `32 + map + length * type`; confirm for compressed/uncompressed paths.

## FILE: `sources/multimedia/ffmpeg/libavcodec/svq1.c`
- **Purpose:** Small compilation unit exposing standard frame size table for SVQ1.
- **Important symbols/config:** `ff_svq1_frame_size_table[7][2]`.
- **Dependencies:** `svq1.h`, `svq1_cb.h`, `svq1_vlc.h`.
- **Integration role:** Shared metadata for SVQ1 encoder/decoder modules.
- **Risks:** Low; static table correctness only.
- **Study notes:** Keep aligned with bitstream frame-size codes used in full SVQ1 codec implementation.

## FILE: `sources/multimedia/ffmpeg/libavcodec/svq1.h`
- **Purpose:** SVQ1 shared declarations/macros.
- **Important symbols/config:** Block mode constants (`SVQ1_BLOCK_*`), VLC code/length macros, extern declarations for codebooks/VLC tables/frame-size table.
- **Dependencies:** `attributes_internal.h`.
- **Integration role:** Interface contract between SVQ1 core logic and data-table headers.
- **Risks:** Macro/value mismatches can desynchronize parser and VLC decode.
- **Study notes:** Use this header as map of all external SVQ1 table dependencies.

## FILE: `sources/multimedia/ffmpeg/libavcodec/svq1_cb.h`
- **Purpose:** Massive static SVQ1 vector-quantization codebooks for inter/intra block reconstruction.
- **Important symbols/config:** `svq1_inter_codebook_*`, `svq1_intra_codebook_*`, pointer arrays `ff_svq1_inter_codebooks`, `ff_svq1_intra_codebooks`.
- **Dependencies:** alignment macros (`DECLARE_ALIGNED`), mem_internal helpers.
- **Integration role:** Data backbone for SVQ1 residual/vector decode.
- **Risks:** Any corruption/order shift in arrays catastrophically changes decode output.
- **Study notes:** Treat as immutable reference data; audit only index selection logic in consuming decoder.

## FILE: `sources/multimedia/ffmpeg/libavcodec/svq1_vlc.h`
- **Purpose:** Static VLC tables for SVQ1 block type, multistage codebook selection, and mean values.
- **Important symbols/config:** `ff_svq1_block_type_vlc`, `ff_svq1_intra_multistage_vlc`, `ff_svq1_inter_multistage_vlc`, `ff_svq1_intra_mean_vlc`, `ff_svq1_inter_mean_vlc`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Used by SVQ1 entropy decode paths to map bit patterns to symbols/means.
- **Risks:** Table/value/length mismatches are high-impact and hard to diagnose; comments note required symbol offsets.
- **Study notes:** Keep “adjust by ±offset” comments in mind when tracing decoder outputs back to raw VLC entries.

