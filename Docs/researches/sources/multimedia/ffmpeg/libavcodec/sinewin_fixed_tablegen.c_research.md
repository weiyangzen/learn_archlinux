# Research: sources/multimedia/ffmpeg/libavcodec/sinewin_fixed_tablegen.c

Source group: `group-023379-e5ace6ba14de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/scpr.c`
- **Purpose:** Main ScreenPressor decoder implementation (`ff_scpr_decoder`) for v1/v2 and dispatch into v3 paths.
- **Important symbols/config:** `RangeCoder` ops (`get_freq/decode` and `get_freq0/decode0`), adaptive models (`pixel_model`, `run_model`, `op_model`, etc.), frame-type dispatch by first byte (`2/18/34` keyframe variants, `0/1` delta).
- **Dependencies:** FFmpeg core decode APIs (`ff_get_buffer`, `ff_reget_buffer`, `AVFrame`), bytestream helpers, `scpr.h`, and inlined `scpr3.c`.
- **Integration role:** Owns packet-level decode flow, key/pred frame reconstruction, pixel format handling (16-bit special path), frame buffering/swapping (`current_frame`/`last_frame`), and final output orientation flip.
- **Risks:** Complex arithmetic coder state transitions and model rescaling are fragile; many bounds checks exist but logic is dense (easy to regress); unusual `#include "scpr3.c"` increases coupling and review difficulty.
- **Study notes:** Trace `decode_frame()` first, then `decompress_i()`/`decompress_p()`, then model primitives (`decode_value`, `decode_unit`) to understand entropy path.

### `sources/multimedia/ffmpeg/libavcodec/scpr.h`
- **Purpose:** Shared data structures and helper run-decode routines for ScreenPressor.
- **Important symbols/config:** `SCPRContext` holds all v1/v2 and v3 model state plus function pointers `get_freq`/`decode`; `decode_run_i` and `decode_run_p` implement predictor/run modes `ptype 0..5`.
- **Dependencies:** `avcodec.h`, `bytestream.h`, `scpr3.h`.
- **Integration role:** Header-level static helpers are used by both `scpr.c` and `scpr3.c` to apply reconstructed runs into frame buffers consistently.
- **Risks:** Large context object (many adaptive tables) increases memory footprint; header-embedded logic can hide call sites during debugging.
- **Study notes:** Focus on `ptype` behaviors and context updates (`cx`, `cx1`) because they drive color model conditioning.

### `sources/multimedia/ffmpeg/libavcodec/scpr3.c`
- **Purpose:** ScreenPressor v3-specific entropy/model machinery and I/P frame decode paths.
- **Important symbols/config:** Model lifecycle/type upgrades (`type 0..7`), `decode_unit3`, `decode_value3`, table renew/rescale routines (`renew_table3`, `reinit_tables3`), v3 range-code sync (`sync_code3`).
- **Dependencies:** `scpr.h` context + shared run helpers, bytestream, qsort utility.
- **Integration role:** Provides `decompress_i3`/`decompress_p3` called from `scpr.c` when packet type indicates v3.
- **Risks:** Very high state-machine complexity in model transitions (1→2→…→7), dense arithmetic, and many mutable counters; subtle off-by-one or frequency-table corruption bugs are plausible.
- **Study notes:** Read decode path by model type in `decode_unit3`; then inspect transition helpers (`update_model*`) separately.

### `sources/multimedia/ffmpeg/libavcodec/scpr3.h`
- **Purpose:** Type definitions for ScreenPressor v3 adaptive models.
- **Important symbols/config:** `PixelModel3`, `RunModel3`, `OpModel3`, `FillModel3`, `SxyModel3`, `MVModel3`; fixed `dectab[32]` lookup accelerator pattern.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Embedded inside `SCPRContext` to support v3 decode functions.
- **Risks:** Large per-context memory (notably `pixel_model3[3][4096]` usage from parent context); struct layout tightly coupled to update logic.
- **Study notes:** Compare field semantics (`freqs`, `freqs1`, `cnts`, `cntsum`) against `decode_value3` to map probability representation.

### `sources/multimedia/ffmpeg/libavcodec/screenpresso.c`
- **Purpose:** Decoder for Screenpresso (`SPV1`) frames: zlib inflate + vertical flip + optional delta accumulation.
- **Important symbols/config:** `ScreenpressoContext` with persistent `current` frame and `inflated_buf`; pixel size inferred from packet header byte 1.
- **Dependencies:** zlib `uncompress`, FFmpeg image/frame utilities.
- **Integration role:** Stateless packet decode except for prior-frame accumulation in `current`; outputs I/P flags based on packet keyframe bit.
- **Risks:** Trusts decompressed buffer shape from bitstream metadata; malformed streams can trigger format/size mismatches (guarded by size checks but still narrow).
- **Study notes:** Understand `sum_delta_flipped()`; Screenpresso deltas are additive against already reconstructed current frame.

### `sources/multimedia/ffmpeg/libavcodec/sei.h`
- **Purpose:** Shared SEI payload and frame-packing enums across H.264/H.265/H.266 code.
- **Important symbols/config:** `enum SEIType`, `SEIFpaType`; includes aliasing where payload semantics are shared but IDs differ by standard.
- **Dependencies:** None beyond standard headers.
- **Integration role:** Central constant namespace used by multiple codec parsers/SEI handlers.
- **Risks:** Enum-name ambiguity across standards if used without codec-context checks.
- **Study notes:** Treat this as a registry header; behavior lives in codec-specific SEI parsers.

### `sources/multimedia/ffmpeg/libavcodec/sga.c`
- **Purpose:** Decoder for Digital Pictures SGA tiled/palette video.
- **Important symbols/config:** Packet flags (`HAVE_TILEMAP`, etc.), tile/palette metadata offsets, custom LZSS decompressor (`lzss_decompress`), tile decode variants (`decode_index*`).
- **Dependencies:** bytestream/get_bits utilities, frame buffer APIs.
- **Integration role:** Parses SGA packet layouts, decompresses optional sections, reconstructs indexed image + palette (`AV_PIX_FMT_PAL8`).
- **Risks:** Many offset/size computations and format-type branches (`0xE7`, `0xC*`) make parser brittle; decompressor bounds logic is critical.
- **Study notes:** Start from `sga_decode_frame()` type switch; map each type to compression parameters (`shift`, `plus`, `swap`).

### `sources/multimedia/ffmpeg/libavcodec/sgi.h`
- **Purpose:** SGI image constants shared by SGI encoder/decoder.
- **Important symbols/config:** `SGI_MAGIC`, `SGI_HEADER_SIZE`, channel-mode constants (`SGI_GRAYSCALE/RGB/RGBA`).
- **Dependencies:** None.
- **Integration role:** Simple protocol constants for `sgidec.c` and `sgienc.c`.
- **Risks:** Minimal; constant correctness is the key dependency.
- **Study notes:** Use as reference when reading SGI header parsing/writing.

### `sources/multimedia/ffmpeg/libavcodec/sgidec.c`
- **Purpose:** SGI image decoder with uncompressed and per-row RLE support, 8/16-bit channels.
- **Important symbols/config:** `expand_rle_row8/16`, `read_rle_sgi`, channel mapping macros for planar output (`GBRP/GBRAP` and 16-bit variants).
- **Dependencies:** bytestream helpers, FFmpeg buffer/dimension APIs, `sgi.h`.
- **Integration role:** Converts SGI file payload into FFmpeg planar pixel formats.
- **Risks:** RLE table offsets and row expansion must match file integrity; malformed tables can force invalid seeks (guarded by checks).
- **Study notes:** Follow decode order: header validation → pix_fmt selection → compressed/uncompressed row readers.

### `sources/multimedia/ffmpeg/libavcodec/sgienc.c`
- **Purpose:** SGI image encoder with optional SGI-style RLE.
- **Important symbols/config:** `SgiContext.rle` option, `sgi_rle_encode`, SGI header emission, per-channel planar traversal.
- **Dependencies:** FFmpeg encoding APIs, bytestream writer, `rle.h`, `sgi.h`.
- **Integration role:** Produces SGI files from several RGB/RGBA/GRAY formats (8/16-bit, endian-aware).
- **Risks:** Output-size estimation and writer-space checks are safety-critical; per-format byte-order handling is easy to break.
- **Study notes:** Inspect format switch first, then RLE table generation path (offset/length tables).

### `sources/multimedia/ffmpeg/libavcodec/sgirledec.c`
- **Purpose:** Decoder for SGI RLE 8-bit video (distinct from SGI image codec).
- **Important symbols/config:** `RBG323_TO_BGR8` conversion, opcode handling in `decode_sgirle8` (`run` vs `literal` ranges).
- **Dependencies:** FFmpeg decode buffer APIs; no heavy external libs.
- **Integration role:** Expands MOV/MV embedded SGIRLE packets to `AV_PIX_FMT_BGR8`.
- **Risks:** Opcode edge cases (`v==0` unsupported path) and short source buffers; partial decode may silently stop at frame end.
- **Study notes:** Keep distinction clear: this is video RLE with packed `rbg323`, not SGI still-image `.sgi` format.

### `sources/multimedia/ffmpeg/libavcodec/sheervideo.c`
- **Purpose:** BitJazz SheerVideo decoder supporting many FourCC layouts and predictive VLC-coded residuals.
- **Important symbols/config:** `SheerVideoContext` (`format`, `alt`, two VLC tables, function pointer), large set of format-specific `decode_*` routines (8-bit/10-bit, 4:4:4/4:2:2, alpha variants, progressive/interlaced predictors).
- **Dependencies:** `get_bits`, VLC infrastructure, thread buffer API, `sheervideodata.h` code-length tables.
- **Integration role:** Chooses decode function by packet FourCC, builds/reuses VLCs, reconstructs planar/packed output frame.
- **Risks:** Extremely branch-heavy and repetitive predictor math; format dispatch mismatches or predictor bugs can corrupt output subtly.
- **Study notes:** Start from `decode_frame()` dispatch table, then study one representative family (`ybr` or `rgbx`) before comparing variants.

### `sources/multimedia/ffmpeg/libavcodec/sheervideodata.h`
- **Purpose:** Static entropy coding metadata (code-length distributions) for SheerVideo formats.
- **Important symbols/config:** `SheerTable` (`lens`, `nb_16s`) and many format-specific table pairs (`rgb`, `ybr10`, `rgbx`, etc.).
- **Dependencies:** `libavutil/common.h`.
- **Integration role:** Consumed by `build_vlc()` in `sheervideo.c` to initialize VLC decoding tables.
- **Risks:** Data correctness is critical; any table edit can break decode determinism.
- **Study notes:** Map each FourCC in `sheervideo.c` to its table here for debugging bitrate/symbol issues.

### `sources/multimedia/ffmpeg/libavcodec/shorten.c`
- **Purpose:** Shorten audio decoder with bitstream buffering, header parsing (WAV/AIFF verbatim), and LPC/Rice residual reconstruction.
- **Important symbols/config:** command set (`FN_*`), audio types (`TYPE_*`), dynamic block/channels state, Golomb helpers, `decode_subframe_lpc`.
- **Dependencies:** golomb/get_bits/bytestream, `bswapdsp` for endian swap, FFmpeg audio frame APIs.
- **Integration role:** Parses container-like header embedded in Shorten stream, then decodes channel blocks into planar `U8`/`S16`.
- **Risks:** Stateful incremental buffering (`bitstream_index/size`) and command parsing can desync; many version-specific quirks and bounds checks.
- **Study notes:** Understand lifecycle: `read_header()` once, then loop command stream; non-audio commands can modify decode state midstream.

### `sources/multimedia/ffmpeg/libavcodec/simple_idct.c`
- **Purpose:** C implementations/wrappers for simple IDCT variants, including template-instantiated 8/10/12-bit paths and small-block WMV/DV helpers.
- **Important symbols/config:** includes `simple_idct_template.c` multiple times with different `BIT_DEPTH`/`IN_IDCT_DEPTH`; extra functions `ff_simple_idct248_put`, `84_add`, `48_add`, `44_add`.
- **Dependencies:** `simple_idct_template.c`, clipping/math helpers.
- **Integration role:** Provides fallback/reference IDCT kernels used by multiple video decoders.
- **Risks:** Fixed-point scaling constants and shifts are sensitive; any change risks visible artifacts or overflow.
- **Study notes:** Separate “template-generated core 8x8” from hand-coded special-size transforms.

### `sources/multimedia/ffmpeg/libavcodec/simple_idct.h`
- **Purpose:** Public prototypes for simple IDCT routines.
- **Important symbols/config:** bit-depth specific APIs (`int16_8bit`, `int16_10bit`, `int32_10bit`, `int16_12bit`) and reduced-size add/put variants.
- **Dependencies:** stdint/stddef.
- **Integration role:** Shared interface for decoders selecting this IDCT backend.
- **Risks:** ABI/signature consistency; mismatched function selection by caller can produce bad output.
- **Study notes:** Use this to map available kernels when tracing decoder DSP init.

### `sources/multimedia/ffmpeg/libavcodec/simple_idct_template.c`
- **Purpose:** Macro-template core for generating multiple fixed-point IDCT implementations.
- **Important symbols/config:** bit-depth-specific constants (`W1..W7`, `ROW_SHIFT`, `COL_SHIFT`), core row/column macros (`IDCT_COLS`), DC-only fast path.
- **Dependencies:** `bit_depth_template.c`, math/readwrite macros.
- **Integration role:** Codegen backbone included by `simple_idct.c` with different macro settings.
- **Risks:** Heavy macro indirection complicates review/debugging; shift/multiply tuning is correctness-critical.
- **Study notes:** Read one instantiated configuration (e.g., 8-bit) after macro expansion mentally, then compare 10/12-bit deltas.

### `sources/multimedia/ffmpeg/libavcodec/sinewin.c`
- **Purpose:** Compilation unit that materializes sine-window symbols/functions via included tablegen header.
- **Important symbols/config:** Includes `sinewin.h` and `sinewin_tablegen.h`; no standalone logic.
- **Dependencies:** Sine tablegen infrastructure.
- **Integration role:** Exposes runtime/init table APIs for audio transforms (MDCT-like consumers).
- **Risks:** Mostly build-configuration driven (`CONFIG_HARDCODED_TABLES`).
- **Study notes:** Actual implementation is in `sinewin_tablegen.h`.

### `sources/multimedia/ffmpeg/libavcodec/sinewin.h`
- **Purpose:** API and declarations for sine window tables and initialization.
- **Important symbols/config:** `SINETABLE()` macro, declared sizes 32..8192, `ff_sine_window_init`, `ff_init_ff_sine_windows`, `ff_sine_windows[]`.
- **Dependencies:** config + aligned memory macros.
- **Integration role:** Central header for codecs needing sine windows.
- **Risks:** Build-mode differences (`hardcoded` vs runtime-generated) can affect init assumptions.
- **Study notes:** Check callers for whether they invoke `ff_init_ff_sine_windows()` before use.

### `sources/multimedia/ffmpeg/libavcodec/sinewin_fixed_tablegen.c`
- **Purpose:** Host tool to generate hardcoded fixed-point sine window table source.
- **Important symbols/config:** `BUILD_TABLES`, `CONFIG_HARDCODED_TABLES 0`, `init_sine_windows_fixed()`, outputs tables for specific sizes (96..1024).
- **Dependencies:** `tableprint.h`, `sinewin_fixed_tablegen.h`.
- **Integration role:** Build-time generator, not runtime codec path.
- **Risks:** Generated-data drift if tool and checked-in tables diverge.
- **Study notes:** Useful when regenerating tables after formula/precision changes.

### `sources/multimedia/ffmpeg/libavcodec/sinewin_fixed_tablegen.h`
- **Purpose:** Shared definitions for fixed-point sine table generation or inclusion.
- **Important symbols/config:** `SIN_FIX`, `sine_window_init_fixed`, conditional include of precomputed tables when `CONFIG_HARDCODED_TABLES`.
- **Dependencies:** math + alignment macros, build-mode macros.
- **Integration role:** Supports both runtime generation (tool mode) and compile-time table inclusion.
- **Risks:** Host/target compile differences are explicitly worked around; still sensitive to macro configuration.
- **Study notes:** Note intentional avoidance of `libavutil/libm.h` for host-tool portability.

### `sources/multimedia/ffmpeg/libavcodec/sinewin_tablegen.c`
- **Purpose:** Host tool to generate floating-point sine window hardcoded tables.
- **Important symbols/config:** Iterates indices 5..13 (sizes 32..8192), invokes `ff_init_ff_sine_windows`, prints arrays.
- **Dependencies:** `sinewin_tablegen.h`, `tableprint.h`.
- **Integration role:** Build-time artifact generation for `sinewin_tables.h`.
- **Risks:** None runtime; only table-generation correctness.
- **Study notes:** Mirrors runtime init logic, making it a good reference for expected table contents.

### `sources/multimedia/ffmpeg/libavcodec/sinewin_tablegen.h`
- **Purpose:** Core sine-window implementation and lazy-init plumbing.
- **Important symbols/config:** `ff_sine_window_init`, `ff_sine_windows[]` pointer table, `ff_init_ff_sine_windows`, optional thread-safe one-time init (`ff_thread_once`) when not hardcoded.
- **Dependencies:** `math.h`, FFmpeg threading/attributes/common utilities.
- **Integration role:** Single source of truth for generating/initializing floating sine windows in runtime and build-tool modes.
- **Risks:** Incorrect init order in callers if bypassing `ff_init_ff_sine_windows`; thread-once arrays must stay index-aligned with table list.
- **Study notes:** Index convention is logarithmic (`index` is log2(window_size)); assertion enforces valid range.

