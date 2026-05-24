# Research: sources/multimedia/ffmpeg/libavcodec/pel_template.c

Source group: `group-023367-fdfccd1144b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/pdvenc.c`
- **Purpose:** Implements experimental `pdv` video encoder (PlayDate Video) for `AV_PIX_FMT_MONOBLACK` 1-bit frames.
- **Important symbols/config:** `PDVEncContext` stores zlib stream, previous/work frame buffers, GOP tracking (`frame_number`, `last_keyframe`); keyframe logic uses `gop_size`; compression uses `compression_level` (clipped 0..9 or default).
- **Dependencies:** FFmpeg encode API (`ff_get_encode_buffer`, `FF_CODEC_ENCODE_CB`), zlib via `zlib_wrapper.h` (`ff_deflate_init/end`, `deflateReset`, `deflate`).
- **Integration role:** Produces zlib-compressed full frame (keyframe) or XOR delta against previous frame (inter frames), then swaps frame buffers.
- **Risks:** Assumes input lines contain packed mono bytes (`row_size=(w+7)>>3`); overflow guard only for `frame_number==INT_MAX`; failure paths after packet allocation rely on caller cleanup of packet buffer.
- **Study notes:** Delta path mutates previous buffer in-place (`prev[i] ^= curr[i]`) then swaps pointers; decode side must apply matching XOR reconstruction.

### `sources/multimedia/ffmpeg/libavcodec/pel_template.c`
- **Purpose:** Template-generated pixel block ops (`put`/`avg`) for 2/4/8/16 pixel widths.
- **Important symbols/config:** `DEF_PEL` macro emits `*_pixels2/4/8/16`; uses `pixel`/`pixel2`/`pixel4` types from `bit_depth_template.c`; `op_avg` uses `rnd_avg_pixel4`.
- **Dependencies:** `pixels.h` (`CALL_2X_PIXELS`), `libavutil/intreadwrite.h` (`AV_RN*P`), `rnd_avg.h`.
- **Integration role:** Low-level motion compensation/blending helpers reused by codecs through bit-depth-specialized builds.
- **Risks:** Heavy macro indirection; alignment/type assumptions (`(pixel4*)block`) must match platform rules.
- **Study notes:** `pixels16` is composed from two `pixels8` calls via macro expansion, reducing duplicate code.

### `sources/multimedia/ffmpeg/libavcodec/pgssubdec.c`
- **Purpose:** Decoder for HDMV PGS bitmap subtitles (`pgssub`).
- **Important symbols/config:** Segment parsers for palette/object/presentation/display; cache structs (`PGSSubPalettes`, `PGSSubObjects`); AVOption `forced_subs_only`.
- **Dependencies:** Bytestream parsing, subtitle APIs (`AVSubtitleRect`, `SUBTITLE_BITMAP`), colorspace YUV→RGB macros.
- **Integration role:** Accumulates epoch state across packets, builds subtitle rects at `DISPLAY_SEGMENT`, decodes RLE bitmap into PAL8 + palette.
- **Risks:** Strict bounds/consistency checks can still leave partial rects when not exploding; object/palette limits hard-coded (`MAX_*`); cropping fields parsed but effectively TODO for rendering semantics.
- **Study notes:** Epoch state reset occurs on presentation state bits (`01/10/11`), so object/palette lifetimes are stream-driven, not packet-local.

### `sources/multimedia/ffmpeg/libavcodec/pgxdec.c`
- **Purpose:** Decoder for PGX (JPEG2000 test image format), grayscale only.
- **Important symbols/config:** `pgx_decode_header` parses signedness/depth/width/height; `WRITE_FRAME` macro emits 8-bit and 16-bit writers; sets `bits_per_raw_sample=depth`.
- **Dependencies:** `GetByteContext`/`bytestream2`, FFmpeg decode buffer API.
- **Integration role:** Converts raw big-endian sample stream into `GRAY8` or `GRAY16`, handling signed data via midpoint XOR offset.
- **Risks:** Rejects depth >16 (`AVERROR_PATCHWELCOME`); minimal header robustness beyond numeric parsing.
- **Study notes:** Pixel values are left-shifted to container depth (`D-depth`) so low-bit-depth sources are normalized upward.

### `sources/multimedia/ffmpeg/libavcodec/photocd.c`
- **Purpose:** Decoder for Kodak PhotoCD/ImagePac up to high resolutions.
- **Important symbols/config:** `PhotoCDContext` with lowres option, stream position, 3 VLC tables; `img_info[]` resolution map; `lowres` AVOption.
- **Dependencies:** Bytestream + bitreader + VLC APIs, threading buffer API.
- **Integration role:** Handles low-res direct read path and high-res reconstruction path (interpolation + Huffman residual decode), outputs `YUV420P`.
- **Risks:** Complex stream-position arithmetic/alignment (`0x6000`, `0x7ff`, etc.) is fragile; many format assumptions, limited recovery.
- **Study notes:** Chroma planes are post-shift corrected (`-28`, `-9`) after reconstruction, so color bias compensation is format-specific.

### `sources/multimedia/ffmpeg/libavcodec/pictordec.c`
- **Purpose:** Decoder for Pictor/PC Paint images with palette and RLE/RAW modes.
- **Important symbols/config:** `picmemset_8bpp`/`picmemset` run expansion across scanlines/planes; palette mode handling via `etype`/`esize`.
- **Dependencies:** `cga_data.h` palettes (`ff_cga_palette`, `ff_ega_palette`), bytestream APIs.
- **Integration role:** Parses header/bitplane layout, builds PAL8 frame and palette, decodes compressed or raw bitmap data bottom-up.
- **Risks:** Bitplane fill logic is intricate; malformed runs/blocks may lead to partial fills; only some bit-depth combos supported (`PATCHWELCOME` otherwise).
- **Study notes:** Contains fast back-reference fill path for single-plane packed formats to speed long runs.

### `sources/multimedia/ffmpeg/libavcodec/pixblockdsp.c`
- **Purpose:** C fallback pixel-block DSP for 8x8 get/diff operations used by transform codecs.
- **Important symbols/config:** `get_pixels_16_c`, `get_pixels_8_c`, `diff_pixels_c`; runtime selection by `bits_per_raw_sample`.
- **Dependencies:** Architecture hooks (`ff_pixblockdsp_init_*`) and `config.h`.
- **Integration role:** Initializes function pointers in `PixblockDSPContext`, then arch-specific code may override with SIMD.
- **Risks:** Alignment-sensitive copy macros for high-bit-depth paths; performance limited in pure C path.
- **Study notes:** `diff_pixels` and `diff_pixels_unaligned` both default to same C implementation unless arch overrides.

### `sources/multimedia/ffmpeg/libavcodec/pixblockdsp.h`
- **Purpose:** Interface for pixel-block DSP context and arch init entry points.
- **Important symbols/config:** `PixblockDSPContext` function pointers; `PIXBLOCKDSP_8BPP_GET_PIXELS_SUPPORTS_UNALIGNED` compile-time capability macro.
- **Dependencies:** Arch macros (`ARCH_*`) from global build config.
- **Integration role:** Shared contract between generic codec code and per-arch optimized implementations.
- **Risks:** Caller must satisfy documented alignment expectations unless using unaligned variants.
- **Study notes:** Separation of aligned/unaligned entry points enables faster paths without penalizing generic callers.

### `sources/multimedia/ffmpeg/libavcodec/pixels.h`
- **Purpose:** Macro utilities to generate “operate on two adjacent pixel blocks” wrappers.
- **Important symbols/config:** `CALL_2X_PIXELS_MACRO`, `CALL_2X_PIXELS`, `CALL_2X_PIXELS_EXPORT`.
- **Dependencies:** None beyond stdint/ptrdiff types.
- **Integration role:** Reduces boilerplate in templated pixel operation files (`pel_template.c` and similar).
- **Risks:** Macro-generated functions can obscure debugging and type errors.
- **Study notes:** `n` parameter controls byte offset for second invocation, not element count.

### `sources/multimedia/ffmpeg/libavcodec/pixlet.c`
- **Purpose:** Decoder for Apple Pixlet wavelet-based codec, output `YUV420P16`.
- **Important symbols/config:** `PixletContext` stores band geometry, scaling factors, LUT, prediction/filter buffers; fixed `NB_LEVELS=4`, magic `0xDEADBEEF`.
- **Dependencies:** Bytestream + bitreader + unary coder, thread buffers, math helpers.
- **Integration role:** Reads low/high-pass coefficients per plane, predicts/reconstructs multilevel wavelet bands, postprocesses luma/chroma to 16-bit output.
- **Risks:** Highly stateful entropy decode with many edge conditions; invalid stream parameters can propagate quickly; memory sized off aligned dimensions.
- **Study notes:** Luma undergoes nonlinear LUT mapping (`i*i/max^2`), while chroma is centered and clipped around mid-range.

### `sources/multimedia/ffmpeg/libavcodec/png.c`
- **Purpose:** Shared PNG helpers/constants for pass geometry and channel counting.
- **Important symbols/config:** `ff_png_pass_ymask`, internal pass x tables, `ff_png_get_nb_channels`, `ff_png_pass_row_size`.
- **Dependencies:** `png.h`.
- **Integration role:** Used by PNG encoder/decoder and parser for Adam7 pass sizing and format interpretation.
- **Risks:** Incorrect pass math would break both encode/decode interlacing paths.
- **Study notes:** `ff_png_pass_row_size` returns byte length of one interlaced pass row, including bit-packed cases.

### `sources/multimedia/ffmpeg/libavcodec/png.h`
- **Purpose:** Public internal header for PNG/APNG constants and shared APIs.
- **Important symbols/config:** Color-type/filter constants, signatures (`PNGSIG`, `MNGSIG`), `NB_PASSES`, function declarations.
- **Dependencies:** `pngdsp.h`.
- **Integration role:** Central contract across parser/decoder/encoder/dsp modules.
- **Risks:** Constant mismatches would silently desync chunk/filter handling.
- **Study notes:** Includes LOCO filter type constant (`64`) used by some PNG extensions/legacy paths.

### `sources/multimedia/ffmpeg/libavcodec/png_parser.c`
- **Purpose:** Frame parser for PNG streams; finds complete PNG image boundaries by chunk walk.
- **Important symbols/config:** `PNGParseContext` tracks current chunk length/remaining bytes; detects end at `IEND`.
- **Dependencies:** Generic parser framework (`ParseContext`, `ff_combine_frame`), PNG signatures/constants.
- **Integration role:** Supplies packetized full PNG frame to decoder when input is stream-oriented.
- **Risks:** Chunk-length trust capped at `0x7fffffff` but still parser-state-sensitive; malformed streams can cause repeated resync attempts.
- **Study notes:** Handles split `IEND` across buffers via `chunk_pos == -1` sentinel logic.

### `sources/multimedia/ffmpeg/libavcodec/pngdec.c`
- **Purpose:** Full PNG/APNG decoder with metadata, color-management, interlace/filter reconstruction, and APNG compositing/disposal.
- **Important symbols/config:** `PNGDecContext` holds zlib state, chunk state, pass/row buffers, palette, metadata/ICC/EXIF, APNG frame refs; major chunk handlers (`IHDR`, `PLTE`, `IDAT/fdAT`, `tRNS`, `iCCP`, `cICP`, `mDCV`, etc.).
- **Dependencies:** zlib wrapper, PNGDSP, thread/progressframe APIs, EXIF and side-data helpers, CRC utilities.
- **Integration role:** Core decode path for both static PNG and animated APNG; maps chunks to `AVFrame`, side data, metadata, and frame blending/disposal behavior.
- **Risks:** Very large surface area: chunk order/state correctness, interlace passes, transparency in-place expansion, APNG blend/dispose corner cases, and thread context sync.
- **Study notes:** `populate_avctx_color_fields` prioritizes color metadata roughly as `cICP > iCCP > sRGB > cHRM/gAMA`; also strips conflicting gamma metadata when overridden.

### `sources/multimedia/ffmpeg/libavcodec/pngdsp.c`
- **Purpose:** PNG DSP primitives (C fallback) for row reconstruction filters.
- **Important symbols/config:** `add_bytes_l2_c` (vectorized byte-wise add), `ff_png_add_paeth_prediction`.
- **Dependencies:** CPU-native word read/write macros; arch overrides (`aarch64`, `x86`).
- **Integration role:** Used by `ff_png_filter_row` in decode path for UP/PAETH acceleration.
- **Risks:** Paeth routine accesses `i-bpp` so caller must pre-seed first `bpp` bytes correctly.
- **Study notes:** `add_bytes_l2_c` uses carry-safe packed arithmetic trick with `0x7f/0x80` masks.

### `sources/multimedia/ffmpeg/libavcodec/pngdsp.h`
- **Purpose:** DSP interface for PNG row math.
- **Important symbols/config:** `PNGDSPContext` function pointers `add_bytes_l2`, `add_paeth_prediction`; init prototypes.
- **Dependencies:** attributes visibility macros.
- **Integration role:** Decouples PNG decode logic from CPU-specific implementations.
- **Risks:** Comment notes paeth function may write `dst[w]`; callers must allocate/pad safely.
- **Study notes:** Hidden-visibility declarations indicate internal linkage intent across libavcodec.

### `sources/multimedia/ffmpeg/libavcodec/pngenc.c`
- **Purpose:** PNG and APNG encoder with filtering, zlib compression, chunk writing, metadata/ICC/EXIF emission, and APNG optimization.
- **Important symbols/config:** `PNGEncContext` with filter mode (`pred` option), DPI/DPM, APNG sequence/frame state; chunk writers (`png_write_chunk`, `png_write_image_data`), filter chooser (`mixed` heuristic).
- **Dependencies:** zlib wrapper, CRC, colorspace helpers, EXIF/ICC side-data APIs, lossless video DSP for byte diffs.
- **Integration role:** Produces standards-compliant PNG/APNG packets including optional color/HDR chunks (`cICP`, `cLLI`, `mDCV`, `cHRM`, `gAMA`).
- **Risks:** APNG path is complex (inverse blend/dispose search, frame buffering, extradata side data); packet-size estimation must stay conservative to avoid overflow/underrun.
- **Study notes:** APNG encoder brute-forces dispose/blend combinations and chooses smallest compressed result for each non-initial frame.

### `sources/multimedia/ffmpeg/libavcodec/pnm.c`
- **Purpose:** Shared PNM/PAM/PFM/PHM header parser (`ff_pnm_decode_header`).
- **Important symbols/config:** `pnm_get` token scanner with comment skipping; format dispatch by magic `P1..P7`, `Pf/PF/Ph/PH`; tracks `maxval`, `half`, `scale`, `endian`.
- **Dependencies:** image size checks, pixel format selection.
- **Integration role:** Used by parser and decoder to determine dimensions, pix_fmt, and sample interpretation before payload read.
- **Risks:** ASCII token parsing is permissive in places; invalid `maxval` can be clamped/logged; planar YUV form requires strict geometry rules.
- **Study notes:** PAM (`P7`) path validates required tags (`WIDTH/HEIGHT/DEPTH/MAXVAL/TUPLTYPE/ENDHDR`) explicitly.

### `sources/multimedia/ffmpeg/libavcodec/pnm.h`
- **Purpose:** Context definition for PNM family decode state.
- **Important symbols/config:** `PNMContext` stores byte pointers, header fields, float/half flags, and `Half2FloatTables`.
- **Dependencies:** half-float conversion tables from `libavutil/half2float.h`.
- **Integration role:** Shared state between header parser and frame decoder(s).
- **Risks:** Caller must initialize half-float tables for PHM path (`phm_dec_init`).
- **Study notes:** `scale`/`endian` fields are used specifically for PFM/PHM float formats.

### `sources/multimedia/ffmpeg/libavcodec/pnm_parser.c`
- **Purpose:** Stream parser for multiple PNM family codecs.
- **Important symbols/config:** `PNMParseContext` with `remaining_bytes` and `ascii_scan`; uses `ff_pnm_decode_header` then estimates payload size.
- **Dependencies:** generic parser infra, image buffer size API.
- **Integration role:** Finds frame boundaries for both binary and ASCII PNM variants.
- **Risks:** ASCII scan heuristic looks for next `'P'` marker and can be sensitive to malformed/comment-heavy data.
- **Study notes:** Handles overread/partial frame continuation and large-frame carryover via `remaining_bytes`.

### `sources/multimedia/ffmpeg/libavcodec/pnmdec.c`
- **Purpose:** Decoder for PBM/PGM/PPM/PAM/PFM/PHM/PGMYUV.
- **Important symbols/config:** `pnm_decode_frame` with per-pixfmt branches; `samplecpy` for endian-aware 8/16-bit copy; scaling/upgrade logic when `maxval` < full range.
- **Dependencies:** header parser (`ff_pnm_decode_header`), half2float tables for PHM, bit writer for ASCII packed mono.
- **Integration role:** Converts parsed payload into FFmpeg frame buffers across integer, planar YUV, and float formats.
- **Risks:** Many format branches and in-place pointer rewrites (PFM bottom-up negative linesize) increase maintenance risk; strict buffer-size checks prevent overread but can reject borderline malformed files.
- **Study notes:** Float PFM/PHM decoding respects file endianness sign convention via `scale` sign and flips output vertically by negative stride.

