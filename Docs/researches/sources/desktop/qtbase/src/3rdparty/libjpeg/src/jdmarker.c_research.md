# Research: sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmarker.c

Source group: `group-013999-62cf40be8e6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdcoefct.h`
- **Purpose:** Defines private coefficient-buffer controller state for lossy decompression and helper `start_iMCU_row()` input-side row reset logic.
- **Key symbols/config:** `my_coef_controller`, `MCU_ctr`, `MCU_vert_offset`, `MCU_rows_per_iMCU_row`, `MCU_buffer`, optional `whole_image` (`D_MULTISCAN_FILES_SUPPORTED`), optional smoothing latch (`BLOCK_SMOOTHING_SUPPORTED`).
- **Dependencies:** `jpeglib.h` internals and `j_decompress_ptr` scan/component geometry (`comps_in_scan`, `cur_comp_info`, `total_iMCU_rows`).
- **Integration role:** Shared control-state definition used by coefficient controller implementation (`jdcoefct.c`) to coordinate entropy input progression over MCU/iMCU boundaries.
- **Risks / study notes:** Compile-time feature gates materially change struct layout/behavior; bottom-row handling relies on `last_row_height`, so edge-image geometry paths are important when debugging truncated/odd-height images.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdcol565.c`
- **Purpose:** Inline conversion kernels for RGB565 output (YCbCr/RGB/Gray to packed 16-bit pixels), with and without ordered dithering.
- **Key symbols/config:** `ycc_rgb565*_convert_internal`, `rgb_rgb565*_convert_internal`, `gray_rgb565*_convert_internal`; uses macros `PACK_SHORT_565`, `PACK_TWO_PIXELS`, `WRITE_TWO_ALIGNED_PIXELS`, `DITHER_*`.
- **Dependencies:** Included by `jdcolor.c`; depends on tables in `my_cconvert_ptr` (`Cr_r_tab`, etc.), `sample_range_limit`, and packing/dither macros injected by includer.
- **Integration role:** Hot-path pixel packing stage between color conversion math and final output buffer format.
- **Risks / study notes:** Alignment fast paths and packed two-pixel writes are performance-critical and architecture-sensitive. `num_cols` is initialized once per call and decremented on alignment path; verify caller assumptions about `num_rows` and row alignment when auditing correctness.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdcolext.c`
- **Purpose:** Generic inline color converters for extended RGB layouts (channel order + optional alpha byte fill).
- **Key symbols/config:** `ycc_rgb_convert_internal`, `gray_rgb_convert_internal`, `rgb_rgb_convert_internal`; output channel indices controlled by `RGB_RED/GREEN/BLUE/ALPHA` macros.
- **Dependencies:** Included multiple times by `jdcolor.c` with different macro mappings; uses YCbCr tables and `sample_range_limit`.
- **Integration role:** Template source for generating many `JCS_EXT_*` conversion variants without code duplication.
- **Risks / study notes:** Behavior is macro-driven; debugging requires checking the active macro set in each inclusion site, not this file alone.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdcolor.c`
- **Purpose:** Central decompressor color-deconverter module: selects conversion strategy, builds conversion tables, and dispatches per-row conversion.
- **Key symbols/config:** `my_color_deconverter`; table builders `build_ycc_rgb_table()`, `build_rgb_y_table()`; converters `ycc_rgb_convert`, `rgb_gray_convert`, `null_convert`, `gray_rgb_convert`, `rgb_rgb_convert`, `ycck_cmyk_convert`; RGB565 packing/dither/endian dispatch; `_jinit_color_deconverter()`.
- **Dependencies:** `jsimd.h` SIMD capability checks, `jsamplecomp.h` color layout metadata (`rgb_pixelsize`, `rgb_red/...`), includes `jdcolext.c` and `jdcol565.c` as macro templates.
- **Integration role:** Connects decoded sample planes to requested output color space and output component count; also prunes unused components for upstream efficiency.
- **Risks / study notes:** Large compile-time/runtime matrix (`BITS_IN_JSAMPLE`, lossless mode, SIMD, dither mode, endian). Fail-fast paths (`JERR_CONVERSION_NOTIMPL`) are expected for unsupported combinations.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdct.h`
- **Purpose:** Private common declarations/macros for forward/inverse DCT managers and implementations.
- **Key symbols/config:** `DCTELEM/UDCTELEM*`, multiplier types (`ISLOW_MULT_TYPE`, `IFAST_MULT_TYPE`, `FLOAT_MULT_TYPE`), `IDCT_range_limit`, arithmetic macros (`FIX`, `DESCALE`, `MULTIPLY16*`), IDCT/FDCT extern prototypes.
- **Dependencies:** `jsamplecomp.h`, compile-time knobs (`BITS_IN_JSAMPLE`, `WITH_SIMD`, `SHORTxSHORT_32`).
- **Integration role:** Type/ABI contract between DCT manager (`jddctmgr.c`, `jcdctmgr.c`) and concrete DCT kernels.
- **Risks / study notes:** Numeric type choices differ by sample precision/SIMD mode; overflow/rounding behavior depends on these typedefs and macro variants.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jddctmgr.c`
- **Purpose:** Inverse-DCT manager: selects per-component IDCT routine and builds matching dequant multiplier tables.
- **Key symbols/config:** `my_idct_controller`, `cur_method[]`, `multiplier_table` union; `start_pass()` method selection by `_DCT_scaled_size` + `dct_method`; `_jinit_inverse_dct()`.
- **Dependencies:** `jdct.h`, `jsimddct.h`, per-component `quant_table`, compile flags for `DCT_ISLOW/IFAST/FLOAT` and `IDCT_SCALING_SUPPORTED`.
- **Integration role:** One-time/per-pass setup step feeding function pointers + tables consumed by MCU decode/output stages.
- **Risks / study notes:** Multi-method/scaled-IDCT permutations are a common regression area; if `quant_table` not latched yet, table remains zeroed (intentional gray output fallback in buffered workflows).

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jddiffct.c`
- **Purpose:** Lossless decompression difference/undifference buffer controller; bridges entropy decoding and prediction/scaling.
- **Key symbols/config:** `my_diff_controller`, `diff_buf[]`, `undiff_buf[]`, restart tracking, `decompress_data()`, optional multipass `consume_data()/output_data()`.
- **Dependencies:** `jlossls.h`, entropy decoder `decode_mcus`, lossless decompressor callbacks in `cinfo->idct` (`predict_undifference`, `scaler_scale`), optional virtual arrays for multi-scan.
- **Integration role:** Top-level data mover for lossless path, handling MCU-row progression, restarts, suspension, and component-row reconstruction.
- **Risks / study notes:** Restart interval must be MCU-row aligned; lockstep input/output assumptions in single-pass mode are strict; multi-scan path relies on virtual buffer synchronization.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdhuff.c`
- **Purpose:** Sequential (lossy) Huffman entropy decoder with suspension-safe MCU state handling and fast/slow decode paths.
- **Key symbols/config:** `huff_entropy_decoder`, `savable_state.last_dc_val[]`, `jpeg_make_d_derived_tbl()`, `jpeg_fill_bit_buffer()`, `jpeg_huff_decode()`, `decode_mcu_fast/slow`, restart handling.
- **Dependencies:** `jdhuff.h` bit/Huffman macros, `jstdhuff.c` default tables, source manager callbacks, marker restart reader.
- **Integration role:** Produces de-zigzagged coefficient blocks for coefficient controller/IDCT; also provides shared table derivation helpers for other decoders.
- **Risks / study notes:** Marker/byte-stuffing and suspension correctness are central. Code explicitly tolerates integer overflow patterns in malformed streams (UBSan suppressions) for robustness/perf tradeoff.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdhuff.h`
- **Purpose:** Shared Huffman decode internals for sequential/progressive/lossless decoders.
- **Key symbols/config:** `d_derived_tbl`, `HUFF_LOOKAHEAD`, bit-buffer types (`bit_buf_type`, `BIT_BUF_SIZE`), state structs, macros `CHECK_BIT_BUFFER`, `HUFF_DECODE`, `HUFF_DECODE_FAST`.
- **Dependencies:** `jconfigint.h`, platform word-size macros (`SIZEOF_SIZE_T`, `_WIN64`, `__x86_64__` ILP32 case).
- **Integration role:** Performance-critical decode abstraction layer used by `jdhuff.c`, `jdphuff.c`, `jdlhuff.c`.
- **Risks / study notes:** Highly macroized and architecture-conditional; minor macro changes can affect both correctness and throughput across all Huffman decode modes.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdicc.c`
- **Purpose:** Extracts and reassembles ICC profile payload from APP2 markers in JPEG streams.
- **Key symbols/config:** `marker_is_icc()`, `jpeg_read_icc_profile()`, `ICC_OVERHEAD_LEN`, sequence checks (`num_markers`, `seq_no`).
- **Dependencies:** Saved-marker list from marker reader (`cinfo->marker_list`); `WARNMS`/`ERREXIT` error paths.
- **Integration role:** Optional metadata utility API outside core pixel decode path.
- **Risks / study notes:** Uses `malloc()`/`free()` contract (not JPEG memory pools); rejects inconsistent/missing/duplicate ICC chunks and warns via `JWRN_BOGUS_ICC`.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdinput.c`
- **Purpose:** Decompressor input controller for marker consumption, scan setup, quant-table latching, and pass transitions.
- **Key symbols/config:** `initial_setup()`, `per_scan_setup()`, `latch_quant_tables()`, `start_input_pass()`, `consume_markers()`, `reset_input_controller()`.
- **Dependencies:** Marker reader, entropy module, coef/diff controllers, master mode (`lossless`) and JPEG geometry/sampling metadata.
- **Integration role:** Orchestrates header-to-scan lifecycle and wires `consume_input` between marker parsing and scan data consumption.
- **Risks / study notes:** A lot of invariant checks live here (precision, sampling, MCU sizing, component IDs). Mis-set `consume_input` sequencing can stall or misdrive the pipeline.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdlhuff.c`
- **Purpose:** Lossless JPEG Huffman entropy decoder producing per-sample differences directly into difference buffers.
- **Key symbols/config:** `lhuff_entropy_decoder`, `start_pass_lhuff_decoder()`, `decode_mcus()`, `process_restart()`, per-sample `output_ptr`/index mapping.
- **Dependencies:** Shared Huffman internals (`jdhuff.h`), lossless structures (`jlossls.h`), derived DC tables only.
- **Integration role:** Feeds `jddiffct.c` with decoded difference samples for subsequent undifferencing/scaling.
- **Risks / study notes:** Output-pointer precomputation is subtle with interleaved sampling factors; special code `s==16 -> 32768` is a lossless-specific path worth remembering in edge-case debugging.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdlossls.c`
- **Purpose:** Lossless post-entropy core: predictor-based undifferencing and point-transform scaling.
- **Key symbols/config:** `jpeg_undifference_first_row`, `jpeg_undifference1..7`, predictor macros (`PREDICTOR*`, `INITIAL_PREDICTORx`), scalers `simple_upscale`/`noscale`, `start_pass_lossless()`, `_jinit_lossless_decompressor()`.
- **Dependencies:** `jlossls.h` predictor macros/types; invoked by diff controller via function pointers stored in `cinfo->idct` (reused struct slot).
- **Integration role:** Reconstructs actual sample values from decoded differences and emits scaled output samples.
- **Risks / study notes:** First-row behavior mutates function pointers for later rows; modulo-`0xFFFF` arithmetic and Pt constraints are correctness-critical.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmainct.c`
- **Purpose:** Main decompression buffer controller between coef/diff stage and postprocessor, including optional context-row management.
- **Key symbols/config:** `process_data_simple_main`, `process_data_context_main`, context state machine (`CTX_*`), “funny pointer” construction (`alloc_funny_pointers`, `make_funny_pointers`, `set_bottom_pointers`), `_jinit_d_main_controller()`.
- **Dependencies:** `jdmainct.h`, coef controller `_decompress_data`, postprocessor `_post_process_data`, sampling/DCT scaling geometry.
- **Integration role:** Supplies row groups (with or without synthetic context rows) to upsampling/rescaling/postprocessing.
- **Risks / study notes:** Context mode is intricate pointer aliasing logic; unsupported when `_min_DCT_scaled_size < 2`. Bottom/top edge duplication is pointer-based, not data-copy based.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmainct.h`
- **Purpose:** Private declarations for main buffer controller and wraparound pointer helper.
- **Key symbols/config:** `my_main_controller`, fields for `buffer`, `xbuffer`, state counters, `set_wraparound_pointers()`, `CTX_PREPARE_FOR_IMCU/CTX_PROCESS_IMCU/CTX_POSTPONED_ROW`.
- **Dependencies:** `jpeglib.h`, `jpegapicomp.h`, `jsamplecomp.h`; used by `jdmainct.c`.
- **Integration role:** Defines persistent state backing main-controller runtime state machine.
- **Risks / study notes:** `set_wraparound_pointers()` rewires negative/overflow pointer slots for context emulation; wrong `M`/`rgroup` arithmetic would cause hard-to-diagnose memory misuse.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdmarker.c`
- **Purpose:** JPEG marker parser and marker-dispatch engine with robust suspension handling.
- **Key symbols/config:** marker enum (`M_SOF*`, `M_SOS`, `M_DQT`, etc.), parser methods `get_sof/get_sos/get_dht/get_dqt/get_dri`, APP/COM handlers, `read_markers()`, restart logic `read_restart_marker()`, recovery `jpeg_resync_to_restart()`, marker saving controls.
- **Dependencies:** Source manager callbacks (`fill_input_buffer`, `skip_input_data`, `resync_to_restart`), memory manager for table/component allocations, warning/error infrastructure.
- **Integration role:** Entry point for header/scan metadata population; drives transitions into entropy decoding and provides saved marker infrastructure (used by ICC extraction etc.).
- **Risks / study notes:** Suspension boundaries are carefully managed via local input-pointer macros; APP/COM save-vs-skip behavior changes memory and parse side effects; restart resync policy intentionally heuristic.

