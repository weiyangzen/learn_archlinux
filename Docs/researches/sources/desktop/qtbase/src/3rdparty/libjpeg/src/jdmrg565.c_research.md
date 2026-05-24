# Research: sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmrg565.c

Source group: `group-014000-a0bff31ceeaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmaster.c`
- **Purpose:** Master decompressor orchestration: computes output dimensions, selects decode/IDCT/upsample/quantization modules, prepares range-limit tables, and manages per-pass state.
- **Important symbols/config:** `use_merged_upsample()`, `jpeg_core_output_dimensions()`, `jpeg_calc_output_dimensions()`, `prepare_range_limit_table()`, `master_selection()`, `prepare_for_output_pass()`, `finish_output_pass()`, `jinit_master_decompress()`. Compile-time gates: `UPSAMPLE_MERGING_SUPPORTED`, `IDCT_SCALING_SUPPORTED`, `D_LOSSLESS_SUPPORTED`, `QUANT_*`, `D_PROGRESSIVE_SUPPORTED`.
- **Dependencies:** `jpeglib` state (`j_decompress_ptr`), memory manager allocators, module init entry points (`jinit_*`/`j12init_*`/`j16init_*`), error macros (`ERREXIT*`).
- **Integration role:** Central “wiring” layer between header parsing and actual decode pipeline execution; determines which modules run and in what pass order.
- **Risks/study notes:** Capability checks in `use_merged_upsample()` must stay in lockstep with `jdmerge.c`; precision-specific paths are easy to break; scaling and output dimension logic is critical for buffer sizing and overflow checks (`JERR_WIDTH_OVERFLOW`).

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmaster.h`
- **Purpose:** Private master-controller struct definition for decompression.
- **Important symbols/config:** `my_decomp_master`, `pass_number`, `using_merged_upsample`, cached quantizer pointers (`quantizer_1pass`, `quantizer_2pass`).
- **Dependencies:** Extends `struct jpeg_decomp_master` from public API.
- **Integration role:** Private state backing methods set in `jinit_master_decompress()`.
- **Risks/study notes:** Small but high-coupling header; field semantics must match `jdmaster.c` pass/mode-switch logic.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmerge.c`
- **Purpose:** Merged upsampling + YCbCr→RGB/RGB565 conversion fast path for common 4:2:x subsampling.
- **Important symbols/config:** `_jinit_merged_upsampler()`, `merged_1v_upsample()`, `merged_2v_upsample()`, `build_ycc_rgb_table()`, RGB565 pack/dither macros, endianness dispatch, SIMD hooks (`jsimd_can_*`).
- **Dependencies:** `jdmerge.h` private state, generated inline kernels from `jdmrgext.c`/`jdmrg565.c`, `jsimd.h`, range-limit table from master init.
- **Integration role:** Chosen by `jdmaster.c` when capability constraints are met; replaces separate `jdcolor` + `jdsample` stages.
- **Risks/study notes:** Macro-generated variants are easy to desync; output format assumptions (channel order/pixelsize) and sampling constraints must match selection logic exactly.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmerge.h`
- **Purpose:** Private merged-upsampler state/type definitions.
- **Important symbols/config:** `my_merged_upsampler`, `upmethod` callback, YCC→RGB tables (`Cr_r_tab`, etc.), `spare_row` handling for 2v mode.
- **Dependencies:** `jpeglib.h`, `jsamplecomp.h`, gated by `UPSAMPLE_MERGING_SUPPORTED`.
- **Integration role:** Shared struct contract between `jdmerge.c` init/control code and its generated inner loops.
- **Risks/study notes:** `out_row_width` and spare-row semantics are central to odd-height/short-output-buffer correctness.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmrg565.c`
- **Purpose:** Inline inner loops for merged upsample + RGB565 emit (with/without ordered dithering).
- **Important symbols/config:** `h2v1_*565_internal`, `h2v2_*565_internal`, dither usage via `dither_matrix` and `DITHER_*` macros, packing/writing macros injected by includer.
- **Dependencies:** Included by `jdmerge.c` with macro specializations for little/big endian.
- **Integration role:** Performance-critical pixel kernels selected by `_jinit_merged_upsampler()` for RGB565 output.
- **Risks/study notes:** Heavy reliance on macro contracts (`PACK_*`, `WRITE_*`); pointer aliasing/alignment and odd-width tail handling are subtle.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmrgext.c`
- **Purpose:** Inline merged upsample+convert kernels for extended RGB/BGR/XRGB/XBGR layouts.
- **Important symbols/config:** `h2v1_merged_upsample_internal`, `h2v2_merged_upsample_internal`; compile-time `RGB_*`/`RGB_ALPHA`/`RGB_PIXELSIZE` macros define output layout.
- **Dependencies:** Included multiple times by `jdmerge.c` with different macro bindings.
- **Integration role:** Produces many concrete color-layout variants without code duplication in source.
- **Risks/study notes:** Include-time metaprogramming can hide bugs; ensure channel-index macros and alpha-fill expectations match public colorspace enums.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdphuff.c`
- **Purpose:** Progressive Huffman entropy decoding (DC/AC first scans + refinement scans), with suspension/restart support.
- **Important symbols/config:** `phuff_entropy_decoder`, `start_pass_phuff_decoder()`, `decode_mcu_DC_first/AC_first/DC_refine/AC_refine`, `process_restart()`, `EOBRUN`, `coef_bits` progression tracking.
- **Dependencies:** `jdhuff.h` bitreader/Huffman helpers, marker subsystem restart handling, error/warn macros.
- **Integration role:** Selected for progressive scans in master/transcode setup; feeds coefficient controller blocks.
- **Risks/study notes:** Suspension-safe state rollback is critical (especially AC refine `undoit` path); progression validation warns rather than always hard-fails, so malformed files may decode “best effort.”

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdpostct.c`
- **Purpose:** Postprocessing controller between upsample/color-convert and optional quantization (1-pass or 2-pass).
- **Important symbols/config:** `my_post_controller`, `start_pass_dpost()`, `post_process_1pass/prepass/2pass`, `_jinit_d_post_controller()`, buffer mode `JBUF_*`.
- **Dependencies:** Upsampler and quantizer module callbacks, virtual array manager (`request_virt_sarray`/`access_virt_sarray`), precision/lossless guards.
- **Integration role:** Glue layer for output pipeline buffering policy.
- **Risks/study notes:** Buffer-mode mismatch triggers hard errors; 2-pass quantization depends on full-image virtual storage and strip bookkeeping correctness.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdsample.c`
- **Purpose:** General upsampling framework and per-component upsample algorithms (box and fancy interpolation).
- **Important symbols/config:** `_jinit_upsampler()`, `sep_upsample()`, `fullsize_upsample`, `noop_upsample`, `int_upsample`, `h2v1/h2v2`, fancy variants (`h2v1_fancy`, `h1v2_fancy`, `h2v2_fancy`), SIMD dispatch.
- **Dependencies:** `jdsample.h` private struct, color converter callback (`cconvert->_color_convert`), sampling/IDCT scaling fields in component metadata.
- **Integration role:** Default non-merged upsampling stage used by decompression post pipeline.
- **Risks/study notes:** Context-row requirements for fancy filters must match main buffer controller capabilities; component scaling math (`h_in_group/v_in_group`) is foundational.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdsample.h`
- **Purpose:** Private upsampler struct and per-component method signature.
- **Important symbols/config:** `upsample1_ptr`, `my_upsampler` fields (`color_buf`, `methods`, `rowgroup_height`, expansion factors).
- **Dependencies:** `jpeglib.h`, `jsamplecomp.h`.
- **Integration role:** Internal state contract for `jdsample.c`.
- **Risks/study notes:** Buffer ownership conventions (`fullsize_upsample` aliasing input rows) are performance-sensitive and correctness-sensitive.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdtrans.c`
- **Purpose:** Transcoding decompression path that reads raw DCT coefficient arrays instead of pixel output.
- **Important symbols/config:** `jpeg_read_coefficients()`, `transdecode_master_selection()`, uses `DSTATE_RDCOEFS`/`DSTATE_STOPPING` transitions.
- **Dependencies:** Entropy decoders, coefficient controller, memory virtual arrays, progress monitor callbacks.
- **Integration role:** Enables lossless JPEG transforms or re-encode workflows via coefficient-domain access.
- **Risks/study notes:** Explicitly rejects lossless mode (`JERR_NOTIMPL`); state-machine correctness is crucial when mixing buffered-image use with coefficient access.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jerror.c`
- **Purpose:** Default error/warning/trace implementation and standard error manager initialization.
- **Important symbols/config:** `error_exit`, `output_message`, `emit_message`, `format_message`, `reset_error_mgr`, `jpeg_std_error`, `jpeg_std_message_table`.
- **Dependencies:** Message codes/text in `jerror.h`, stdio/stdlib (and optional Windows `MessageBox` path).
- **Integration role:** Shared by compressor/decompressor; provides default behavior apps may override.
- **Risks/study notes:** Default `error_exit` calls `exit()`, so embedding apps generally replace it with `longjmp`-style recovery.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jerror.h`
- **Purpose:** Central registry of JPEG error/trace/warning codes and helper macros (`ERREXIT`, `WARNMS`, `TRACEMS`, etc.).
- **Important symbols/config:** `J_MESSAGE_CODE` enum generation via `JMESSAGE`, code-text list, macro APIs that write params then call handler hooks.
- **Dependencies:** `jpeg_error_mgr` layout from `jpeglib`.
- **Integration role:** Cross-cutting diagnostics contract across entire library.
- **Risks/study notes:** Adding/removing codes affects enum ordering and message-table alignment; macro side effects make argument evaluation discipline important.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jfdctflt.c`
- **Purpose:** Floating-point forward DCT (AA&N-style), 8x8 only.
- **Important symbols/config:** `jpeg_fdct_float()`, compile gate `DCT_FLOAT_SUPPORTED`, hard `DCTSIZE == 8` assumption.
- **Dependencies:** DCT subsystem declarations (`jdct.h`), caller-side quantization handles final scaling.
- **Integration role:** One selectable FDCT backend in compression path (higher accuracy, platform-dependent reproducibility/perf).
- **Risks/study notes:** Float roundoff differences across architectures/toolchains can change exact coefficients.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jfdctfst.c`
- **Purpose:** Fast integer forward DCT (AA&N), reduced precision for speed.
- **Important symbols/config:** `_jpeg_fdct_ifast()`, `CONST_BITS=8`, optional `USE_ACCURATE_ROUNDING`, precomputed `FIX_*` constants.
- **Dependencies:** `jdct.h` macros (`DESCALE`, shifts, multiply helpers).
- **Integration role:** Throughput-oriented FDCT backend for compression.
- **Risks/study notes:** Quantization-quality-dependent error (worse at high quality/small quant entries); rounding mode macro materially affects output.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jfdctint.c`
- **Purpose:** Slower, more accurate integer forward DCT (Loeffler/LLM-derived fixed-point path).
- **Important symbols/config:** `_jpeg_fdct_islow()`, `CONST_BITS=13`, `PASS1_BITS` precision tradeoff by sample depth, many `FIX_*` constants.
- **Dependencies:** `jdct.h` multiply/descale infrastructure.
- **Integration role:** Accuracy-oriented FDCT backend in compressor.
- **Risks/study notes:** Overflow constraints documented in comments are important when changing bit-depth/scaling constants.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jidctflt.c`
- **Purpose:** Floating-point inverse DCT + dequantization, 8x8 only.
- **Important symbols/config:** `_jpeg_idct_float()`, `DEQUANTIZE`, workspace pass structure, zero-AC column fast path.
- **Dependencies:** Component `dct_table`, `sample_range_limit` table, `RANGE_MASK`.
- **Integration role:** One IDCT backend for decompression path.
- **Risks/study notes:** Float non-determinism across platforms; relies on range-limit masking for safety on out-of-range intermediate values.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jidctfst.c`
- **Purpose:** Fast integer inverse DCT + dequantization with aggressive scaling compromises.
- **Important symbols/config:** `_jpeg_idct_ifast()`, `CONST_BITS=8`, `PASS1_BITS`, `DEQUANTIZE`, optional `NO_ZERO_ROW_TEST`, `IDESCALE`.
- **Dependencies:** `IDCT_range_limit(cinfo)`, quant tables (`IFAST_MULT_TYPE`), shift macros and right-shift signedness helpers.
- **Integration role:** High-speed IDCT backend chosen by decompressor DCT manager.
- **Risks/study notes:** Accuracy tradeoffs are explicit; scaling/rounding macros strongly influence artifacts and bit-exactness.

