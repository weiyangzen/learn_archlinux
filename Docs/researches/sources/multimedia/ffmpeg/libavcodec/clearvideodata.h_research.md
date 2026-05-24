# Research: sources/multimedia/ffmpeg/libavcodec/clearvideodata.h

Source group: `group-023317-5c1da7361a12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/cfhd.c`
- **Purpose:** Main GoPro CineForm HD decoder: parses tagged bitstream, decodes low/highpass coeffs, runs inverse wavelet/temporal reconstruction, outputs YUV/GBR/Bayer frames.
- **Important symbols/config:** `CFHDContext`, `cfhd_decode`, `alloc_buffers/free_buffers`, `transform_type` (`0` spatial, `2` 3D), `band_encoding`, `codebook`, `difference_coding`, `peak` handling, `process_alpha`, `process_bayer`.
- **Dependencies:** `cfhd.h`, `cfhddsp.h` DSP callbacks, FFmpeg bytestream/get_bits/thread/frame allocation APIs, pixel-format helpers.
- **Integration role:** Registered as `ff_cfhd_decoder`; cooperates with frame threading via `update_thread_context`; shares VLC tables from `ff_cfhd_init_vlcs`.
- **Risks:** Complex stateful tag order; many validity guards but still high parser complexity; transform type `1` unsupported; `subband_num_actual==255` escape path is subtle; dimension/padding math is easy to regress.
- **Study notes:** Trace one progressive `transform_type=0` frame and one `transform_type=2` sample; verify all `read_ok` gates and `got_buffer` conditions before reconstruction.

### `sources/multimedia/ffmpeg/libavcodec/cfhd.h`
- **Purpose:** Shared CineForm decoder/encoder definitions.
- **Important symbols/config:** `CFHDParam` tag IDs, `CFHDSegment` markers, `SUBBAND_COUNT`/`SUBBAND_COUNT_3D`, `DWT_LEVELS`/`DWT_LEVELS_3D`, `SubBand`, `Plane`, `Peak`, `CFHDContext`.
- **Dependencies:** `avcodec.h`, `bytestream.h`, `cfhddsp.h`.
- **Integration role:** Contract between `cfhd.c` and VLC/DSP modules; central layout of runtime context and per-plane buffers.
- **Risks:** Struct fields are heavily coupled to decode logic; changing enum/tag values or array sizes breaks bitstream compatibility.
- **Study notes:** Keep this header synced with all index assumptions in `cfhd.c` (`subband[]`, `band[][]`, `l_h[]`).

### `sources/multimedia/ffmpeg/libavcodec/cfhddata.c`
- **Purpose:** Builds CineForm run-level VLC decode tables from static codebook specs.
- **Important symbols/config:** `table_9_vlc`, `table_18_vlc`, `cfhd_init_vlc`, `ff_cfhd_init_vlcs`, signed expansion of positive levels.
- **Dependencies:** `cfhd.h`, `vlc.h`, `ff_vlc_init_from_lengths`.
- **Integration role:** Initialization-time data preparation used by `cfhd_decode`’s `GET_RL_VLC` paths.
- **Risks:** Table size assumptions are strict (`av_assert0(vlc.table_size == out_size)`); malformed edits can silently desync run/level mapping.
- **Study notes:** If decode symbols look wrong, validate signed duplication and escape handling first.

### `sources/multimedia/ffmpeg/libavcodec/cfhddsp.c`
- **Purpose:** Software DSP kernels for CineForm inverse wavelet reconstruction.
- **Important symbols/config:** `filter`, `vert_filter`, `horiz_filter`, `horiz_filter_clip`, Bayer variant `horiz_filter_clip_bayer`, `ff_cfhddsp_init`.
- **Dependencies:** `libavutil/common.h` clipping helpers, optional `ff_cfhddsp_init_x86`.
- **Integration role:** Performance-critical reconstruction callbacks invoked by `cfhd.c`.
- **Risks:** Border math and fixed-point constants are correctness-sensitive; clipping path differs for Bayer stride.
- **Study notes:** Compare with encoder-side DSP (`cfhdencdsp.c`) for transform pair consistency.

### `sources/multimedia/ffmpeg/libavcodec/cfhddsp.h`
- **Purpose:** Function-pointer interface for CineForm decoder DSP.
- **Important symbols/config:** `CFHDDSPContext` with `horiz_filter`, `vert_filter`, `horiz_filter_clip`; init functions.
- **Dependencies:** standard integer/ptrdiff types.
- **Integration role:** ABI between decode core and C/x86 optimized kernels.
- **Risks:** Signature mismatches break runtime dispatch.
- **Study notes:** Confirm all call sites pass strides/width semantics consistently (especially output stride doubling).

### `sources/multimedia/ffmpeg/libavcodec/cfhdenc.c`
- **Purpose:** CineForm HD encoder implementation (transform, quantize, entropy coding, packet/tag writing).
- **Important symbols/config:** large static `codebook`/`runbook`, `quantization_per_subband`, `CFHDEncContext`, `cfhd_encode_init/frame/close`, `quality` AVOption set (`film3+`…`low`).
- **Dependencies:** `cfhd.h`, `cfhdencdsp.h`, put_bits/bytestream writers, pixel-format helpers.
- **Integration role:** Registered as `ff_cfhd_encoder`; produces tagged CineForm bitstreams with lowpass and band segments.
- **Risks:** Bitstream writer is stateful and size-sensitive; quantization tuning is heuristic-derived; only selected pix fmts supported (`YUV422P10`, `GBRP12`, `GBRAP12`).
- **Study notes:** Cross-check tag emission order against decoder parser expectations (`BitstreamMarker`, band headers/trailers, sample index table offsets).

### `sources/multimedia/ffmpeg/libavcodec/cfhdencdsp.c`
- **Purpose:** Forward wavelet-like analysis filters for encoder.
- **Important symbols/config:** `filter`, `horiz_filter`, `vert_filter`, `ff_cfhdencdsp_init`.
- **Dependencies:** `libavutil/common.h`; optional x86 init.
- **Integration role:** Feeds subband buffers consumed by entropy coding in `cfhdenc.c`.
- **Risks:** End-condition formulas and clipping can impact round-trip quality/bitstream behavior.
- **Study notes:** Validate inverse correspondence with `cfhddsp.c` when debugging fidelity issues.

### `sources/multimedia/ffmpeg/libavcodec/cfhdencdsp.h`
- **Purpose:** Encoder DSP interface header.
- **Important symbols/config:** `CFHDEncDSPContext` callbacks for horiz/vert filtering; C/x86 init declarations.
- **Dependencies:** stdint/stddef.
- **Integration role:** Dispatch layer between encoder core and optimized kernels.
- **Risks:** Incorrect stride/width conventions propagate subtle artifacts.
- **Study notes:** Keep callback contracts aligned with the 4:2:2/4:4:4 plane handling in `cfhdenc.c`.

### `sources/multimedia/ffmpeg/libavcodec/cga_data.c`
- **Purpose:** Provides fixed CGA/EGA palettes plus 8-pixel-wide PC font blitter.
- **Important symbols/config:** `ff_cga_palette[16]`, `ff_ega_palette[64]`, `ff_draw_pc_font`.
- **Dependencies:** `cga_data.h`.
- **Integration role:** Utility data/functions for codecs or filters emulating legacy PC graphics/text rendering.
- **Risks:** Minimal; correctness mostly palette values and glyph bit unpacking.
- **Study notes:** Fonts themselves live elsewhere (`libavutil/xga_font_data`), this file is palette/blit only.

### `sources/multimedia/ffmpeg/libavcodec/cga_data.h`
- **Purpose:** Public declarations for CGA/EGA palette and font draw helper.
- **Important symbols/config:** extern palette arrays, `ff_draw_pc_font` API docs.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Shared include for modules needing legacy PC palette/text primitives.
- **Risks:** Low; API is small and stable.
- **Study notes:** `linesize` is in pixels (not bytes of packed formats), caller must provide 8-bit indexed destination.

### `sources/multimedia/ffmpeg/libavcodec/cinepak.c`
- **Purpose:** Cinepak decoder (strip/chunk parser, codebook decode, vector block reconstruction), with Sega FILM quirk handling.
- **Important symbols/config:** `CinepakContext`, `cvid_strip`, `cinepak_decode_codebook`, `cinepak_decode_vectors`, `cinepak_predecode_check`, `sega_film_skip_bytes`, palette-vs-RGB path.
- **Dependencies:** FFmpeg decode/buffer/palette helpers; bit/byte read macros.
- **Integration role:** Registered as `ff_cinepak_decoder`; decodes both paletted (`PAL8`) and RGB24-style streams.
- **Risks:** Old format edge cases (non-multiple-of-4 dimensions, malformed strip/chunk sizes); codebook reuse across strips is stateful.
- **Study notes:** Reproduce one Sega FILM sample to verify `skip_bytes` detection path and strip boundary validation.

### `sources/multimedia/ffmpeg/libavcodec/cinepakenc.c`
- **Purpose:** Cinepak encoder with rate-distortion style mode selection, ELBG codebook training, strip-level optimization.
- **Important symbols/config:** `CinepakEncContext`, `mb_info`, `strip_info`, modes (`MODE_V1_ONLY`, `MODE_V1_V4`, `MODE_MC`), `quantize`, `calculate_mode_score`, `rd_strip`, `rd_frame`, strip adaptivity AVOptions.
- **Dependencies:** `elbg.h`, AVOption framework, packet helpers, internal frame buffers.
- **Integration role:** Registered as `ff_cinepak_encoder`; outputs Cinepak chunk/strip/frame headers with adaptive strip count.
- **Risks:** Heavy heuristic/iterative logic; many temporary buffers and mode-state transitions; compatibility flags (`skip_empty_cb`) affect vintage decoder behavior.
- **Study notes:** For tuning, inspect lambda impact + strip adaptivity first; for bugs, verify mode flag packing (`0x30/0x31/0x32`) and codebook/training-set shrink loops.

### `sources/multimedia/ffmpeg/libavcodec/clearvideo.c`
- **Purpose:** Iterated Systems ClearVideo decoder supporting intra DCT blocks and inter tile-based motion/bias refinement.
- **Important symbols/config:** `CLVContext`, `decode_block`, `clv_dct`, `decode_mb`, `decode_tile`, motion predictor (`MVInfo`, `mvi_predict`), `extend_edges`, static VLC init via `clv_init_static`.
- **Dependencies:** `clearvideodata.h` tables, `idctdsp`, bytestream/get_bits, thread-safe one-time init (`ff_thread_once`).
- **Integration role:** Registered as `ff_clearvideo_decoder`; outputs `YUV420P`, handles frame-type split (I vs P/tiled motion).
- **Risks:** Very table-driven bit parsing; tile size from extradata must be power-of-two; multiple copy paths must obey bounds or return invalid data.
- **Study notes:** Debug in two phases: verify VLC decode outputs (dc/ac/mv/bias), then verify tile motion application and predictor row updates.

### `sources/multimedia/ffmpeg/libavcodec/clearvideodata.h`
- **Purpose:** Static Huffman/VLC codebooks and symbol tables for ClearVideo decode.
- **Important symbols/config:** `NUM_DC_CODES`, `NUM_AC_CODES`, DC/AC lens+symbols, flags tables, MV length-count tables + `clv_mv_syms`, bias tables + `clv_bias_syms`, escapes `MV_ESC`/`BIAS_ESC`.
- **Dependencies:** `libavutil/common.h`.
- **Integration role:** Data source consumed by `clv_init_static` to build runtime VLC tables in `clearvideo.c`.
- **Risks:** Any table corruption breaks bitstream decoding globally; sizes/counts must remain internally consistent.
- **Study notes:** When auditing decode failures, first validate that generated VLC table sizes and symbol cursor advancement match these arrays exactly.

