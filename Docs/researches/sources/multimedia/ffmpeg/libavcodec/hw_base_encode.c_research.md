# Research: sources/multimedia/ffmpeg/libavcodec/hw_base_encode.c

Source group: `group-023341-faf1d16010c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/hqxvlc.h`
- **Purpose:** Static VLC/RL-VLC table definitions and one-time initializer for the Canopus HQX decoder path.
- **Key symbols/config:**
  - `HQX_DC_VLC_BITS` (`9`), `enum HQXACMode`, `HQXAC { bits, lut }`.
  - Large static code/length tables: `dc9_vlc_*`, `dc10_vlc_*`, `dc11_vlc_*`.
  - AC packing macro `E(level, run)` and packed tables `hqx_ac_run_level`, `hqx_ac_lens`, `hqx_ac_nb_elems`.
  - Shared table storage `cbp_vlc`, pointers `dc_vlc[]`, `hqx_ac[]`, and `hqx_init_static()`.
- **Dependencies:** `vlc.h` (`VLCInitState`, `VLCElem`, `RL_VLC_ELEM`, `ff_vlc_init_tables*`), `libavutil` macros/attributes.
- **Integration role:** Supplies precomputed entropy tables consumed by HQX decode logic; `hqx_init_static()` converts generic VLC entries into run/level LUT entries.
- **Risks:** Table-size/count mismatches are catastrophic; static/global init ordering/thread-safety must be handled by caller; conversion logic (`len < 0` path) is easy to break during refactors.
- **Study notes:** Understand `E()` bit packing (`level<<7 | run+1`) and why AC tables are split by quantization mode (`Q0..Q128`).

### FILE: `sources/multimedia/ffmpeg/libavcodec/htmlsubtitles.c`
- **Purpose:** Converts loose HTML-like subtitle markup into ASS override syntax while preserving visible text.
- **Key symbols/config:**
  - `ff_htmlmarkup_to_ass()` main state machine.
  - Fast scanners: `scanbraces()` (ASS alignment token), `scantag()` (safe tag parse without `sscanf`).
  - Font-state stack `struct font_tag stack[16]` for nested `<font ...>`.
  - Tag handling for `<b><i><s><u>`, `<br>`, `<font ...>`, and brace styles.
- **Dependencies:** `AVBPrint`, `av_parse_color`, `av_strcasecmp/strncasecmp`, `av_log`, `ctype`.
- **Integration role:** Shared utility for subtitle demux/decoding paths that need ASS-normalized text output.
- **Risks:** Heuristic “likely tag” detection can misclassify malformed text; only partial HTML is supported; stack depth is capped (deep nesting silently stops getting stacked).
- **Study notes:** Important policy is “mask bad syntax, keep text content”; newline logic ends paragraph on empty line and trims trailing spaces.

### FILE: `sources/multimedia/ffmpeg/libavcodec/htmlsubtitles.h`
- **Purpose:** Public interface for HTML-to-ASS conversion helper.
- **Key symbols:** `int ff_htmlmarkup_to_ass(void *log_ctx, AVBPrint *dst, const char *in);`
- **Dependencies:** `libavutil/bprint.h`.
- **Integration role:** Lightweight contract used by subtitle components without exposing parser internals.
- **Risks:** None in header itself; behavior complexity lives in `.c`.
- **Study notes:** `log_ctx` is used for warnings on unrecognized tags.

### FILE: `sources/multimedia/ffmpeg/libavcodec/huffman.c`
- **Purpose:** Generic Huffman utilities: generate length tables from symbol stats and build VLC decode tables from tree nodes.
- **Key symbols/config:**
  - `ff_huff_gen_len_table()` heap-based construction; retries with `offset <<= 1` until max code length `< 32`.
  - `ff_huff_build_tree()` builds sorted node list and internal nodes using `Node.count`.
  - Flags: `FF_HUFFMAN_FLAG_ZERO_COUNT`, `FF_HUFFMAN_FLAG_HNODE_FIRST`.
- **Dependencies:** `huffman.h`, `vlc.h`, `libavutil` alloc/log/qsort/macros.
- **Integration role:** Reused by codecs (notably HuffYUV encoder path) to derive canonical-like coding lengths from collected statistics.
- **Risks:** Assumes bounded frequency sums (`sum >> 31` guard); caller must provide properly sized node buffers (`2*nb_codes`).
- **Study notes:** `get_tree_codes()` traverses constructed binary tree to produce `(length, symbol)` arrays for `ff_vlc_init_from_lengths()`.

### FILE: `sources/multimedia/ffmpeg/libavcodec/huffman.h`
- **Purpose:** API/types for generic Huffman builder helpers.
- **Key symbols:** `Node { sym, n0, count }`, comparator typedef `HuffCmp`, exported helpers `ff_huff_build_tree()`, `ff_huff_gen_len_table()`.
- **Dependencies:** `vlc.h`, `<stdint.h>`.
- **Integration role:** Shared internal header for codecs needing runtime Huffman model generation.
- **Risks:** `Node` fields are narrow (`int16_t` for indices/symbols), so caller ranges must remain valid.
- **Study notes:** `n0` stores first child index; second child is `n0 + 1`.

### FILE: `sources/multimedia/ffmpeg/libavcodec/huffyuv.c`
- **Purpose:** Small shared HuffYUV helper: derive Huffman codewords from a length table.
- **Key symbols/config:** `ff_huffyuv_generate_bits_table()` with `lens[33]` / `codes[33]`; validates canonical tree consistency via parity check.
- **Dependencies:** `huffyuv.h`, `libavutil/log`, `AVERROR_INVALIDDATA`.
- **Integration role:** Called by both HuffYUV decoder and encoder after reading/generating length tables.
- **Risks:** Invalid length distributions fail hard; no partial recovery.
- **Study notes:** `codes[i-1] = (lens[i] + codes[i]) >> 1` is the canonical reverse accumulation step.

### FILE: `sources/multimedia/ffmpeg/libavcodec/huffyuv.h`
- **Purpose:** Shared HuffYUV constants/types/macros.
- **Key symbols/config:**
  - Endian-dependent channel indices `B,G,R,A`.
  - Limits: `MAX_BITS`, `MAX_N`, `MAX_VLC_N`.
  - `Predictor` enum: `LEFT`, `PLANE`, `MEDIAN`.
- **Dependencies:** `config.h`, `<stdint.h>`.
- **Integration role:** Common contract for encoder/decoder and DSP helpers.
- **Risks:** Channel-index macros are compile-time ABI assumptions across many call sites.
- **Study notes:** `MAX_VLC_N` caps table sizes even when bit depth grows.

### FILE: `sources/multimedia/ffmpeg/libavcodec/huffyuvdec.c`
- **Purpose:** Full HuffYUV/FFVHUFF/HYMT decoder implementation.
- **Key symbols/config:**
  - `HYuvDecContext` stores predictor mode, format metadata, VLC tables, DSP contexts, temp buffers.
  - Table readers: `read_len_table()`, `read_huffman_tables()`, `read_old_huffman_tables()`.
  - Fast decode macros (`VLC_INTERN`, `GET_VLC_DUAL`, `READ_2PIX*`) and per-format decode paths (`decode_422_bitstream`, `decode_plane_bitstream`, `decode_bgr_bitstream`, etc.).
  - `decode_init()` parses extradata to select version/pixel format and constraints.
- **Dependencies:** bitstream/bytestream/VLC modules, `huffyuv*.h`, DSP backends, `lossless_videodsp`, threading helpers.
- **Integration role:** Registered as decoders for `huffyuv`, `ffvhuff`, and `hymt`; handles legacy and newer bitstreams plus many pixel formats.
- **Risks:** Complex macro-heavy bitstream logic is fragile; several strict width/predictor constraints; some outputs are explicitly unsupported (`YUY2`, `BGR24` paths return `PATCHWELCOME`).
- **Study notes:** Decoder mirrors encoder predictor stages (left/plane/median) and supports per-frame table context mode.

### FILE: `sources/multimedia/ffmpeg/libavcodec/huffyuvdsp.c`
- **Purpose:** C fallback implementations of HuffYUV decode-side DSP primitives, with arch-specific override hooks.
- **Key symbols/config:** `add_int16_c`, `add_hfyu_median_pred_int16_c`, `add_hfyu_left_pred_bgr32_c`, `ff_huffyuvdsp_init()`.
- **Dependencies:** `mathops.h` (`mid_pred`), `huffyuv.h` channel macros, arch init functions.
- **Integration role:** Used by decoder hot paths for prediction reconstruction.
- **Risks:** Word-sized aliasing/alignment assumptions in `add_int16_c`; correctness depends on mask arithmetic for >8-bit data.
- **Study notes:** `pw_1` trick enables packed-lane arithmetic without SIMD intrinsics.

### FILE: `sources/multimedia/ffmpeg/libavcodec/huffyuvdsp.h`
- **Purpose:** Function-pointer interface for HuffYUV decode DSP layer.
- **Key symbols:** `HuffYUVDSPContext` with `add_int16`, `add_hfyu_median_pred_int16`, `add_hfyu_left_pred_bgr32`; init entrypoints for generic and arch backends.
- **Dependencies:** `libavutil/pixfmt.h`, `<stdint.h>`.
- **Integration role:** Decouples core decoder logic from CPU-specific optimization code.
- **Risks:** ABI contract on argument alignment/comments must match optimized implementations.
- **Study notes:** `pix_fmt` is passed into init for architecture-specific dispatch decisions.

### FILE: `sources/multimedia/ffmpeg/libavcodec/huffyuvenc.c`
- **Purpose:** Full HuffYUV/FFVHUFF encoder implementation with predictor transforms, stats collection, and Huffman table emission.
- **Key symbols/config:**
  - `HYuvEncContext` (options/state/stats/VLC tables/DSP).
  - Initialization: format capability checks, version selection (`2` vs `3`), extradata layout, table generation (`store_huffman_tables()`).
  - Core encode paths for YUV/RGB/planar >8-bit; predictor-specific transforms (`LEFT/PLANE/MEDIAN`).
  - AVOptions: `context`, `non_deterministic`, `pred`.
- **Dependencies:** `huffman.*`, `huffyuv.*`, encode/put_bits APIs, DSP layers, pixel-format descriptors.
- **Integration role:** Registers `huffyuv` and `ffvhuff` encoders; counterpart to decoder with optional per-frame adaptive tables (`context=1`).
- **Risks:** `context=1` incompatible with 2-pass mode; packet-size pressure on pathological content; multithread nondeterminism tradeoff when enabled.
- **Study notes:** Two-pass stats string format (`stats_out/stats_in`) directly drives Huffman table regeneration.

### FILE: `sources/multimedia/ffmpeg/libavcodec/huffyuvencdsp.c`
- **Purpose:** C fallback encode-side DSP for diff/median-subtraction on 16-bit paths.
- **Key symbols/config:** `diff_int16_c`, `sub_hfyu_median_pred_int16_c`, `ff_huffyuvencdsp_init()`.
- **Dependencies:** `mathops.h`, `libavutil/intreadwrite.h`, optional x86 init.
- **Integration role:** Used by encoder pre-entropy transforms, especially high-bit-depth planar modes.
- **Risks:** Mixed aligned/unaligned code paths are sensitive to platform assumptions.
- **Study notes:** Uses native-word lane tricks (`BITS`, `RN/WNA`, `pw_1`) to speed scalar C.

### FILE: `sources/multimedia/ffmpeg/libavcodec/huffyuvencdsp.h`
- **Purpose:** Function-pointer interface for HuffYUV encoder DSP primitives.
- **Key symbols:** `HuffYUVEncDSPContext` with `diff_int16` and `sub_hfyu_median_pred_int16`; generic/x86 init functions.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Enables runtime selection of optimized transform kernels.
- **Risks:** Callers assume semantics on masking and alignment; mismatch breaks bitstream determinism.
- **Study notes:** `width`/`bpp` passed to init lets backend specialize.

### FILE: `sources/multimedia/ffmpeg/libavcodec/hw_base_encode.c`
- **Purpose:** Generic hardware-encoder scheduling core: picture queueing, GOP/B-frame decisioning, reference tracking, async issue/output, timestamp mapping.
- **Key symbols/config:**
  - Lifecycle helpers: `ff_hw_base_encode_init/close`.
  - Main loop: `ff_hw_base_encode_receive_packet()`.
  - GOP/reference logic: `hw_base_encode_pick_next()`, `hw_base_encode_set_b_pictures()`, `hw_base_encode_add_ref()/remove_refs()`.
  - Output timing: `ff_hw_base_encode_set_output_property()`.
- **Dependencies:** AVCodec/encode APIs, HW frames/device APIs, FIFO, logging/asserts.
- **Integration role:** Backend-independent engine used by specific HW encoders through `FFHWEncodePictureOperation` hooks (`init/issue/output/free`).
- **Risks:** Reference-count invariants are assert-heavy; subtle GOP/IDR/closed-GOP corner cases; async FIFO sequencing and EOS flushing are complex.
- **Study notes:** Two-level ref removal (`level 0/1`) separates direct dependencies from indirect DPB-held dependencies.

### FILE: `sources/multimedia/ffmpeg/libavcodec/hw_base_encode.h`
- **Purpose:** Shared types/constants/API for hardware base encode framework.
- **Key symbols/config:**
  - Limits (`MAX_DPB_SIZE`, `MAX_PICTURE_REFERENCES`, `MAX_ASYNC_DEPTH`, etc.).
  - Picture type enums (`IDR/I/P/B`) and capability flags (`FF_HW_FLAG_*`).
  - Core structs: `FFHWBaseEncodePicture`, `FFHWEncodePictureOperation`, `FFHWBaseEncodeContext`.
  - Public helper prototypes and common option macro.
- **Dependencies:** `avcodec.h`, `libavutil/hwcontext.h`, `libavutil/fifo.h`.
- **Integration role:** Contract between codec-specific HW encoders and shared scheduling/runtime logic.
- **Risks:** Fixed-size arrays imply hard limits; callers must honor counts and lifetime rules for refs/DPB.
- **Study notes:** Context tracks both display-order and encode-order timelines, plus ring-buffered timestamps for reorder handling.

