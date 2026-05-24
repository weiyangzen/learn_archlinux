# Research: sources/gaming/wine/libs/jpeg/jdapimin.c

Source group: `group-020140-4fd80dc3f4eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/jpeg/jcsample.c`
- **Purpose:** Compression-side downsampling of component planes by row groups, including horizontal edge expansion and optional input smoothing.
- **Important symbols/config:** `my_downsampler`, per-component `methods[]`, `rowgroup_height[]`, `h_expand/v_expand`; key routines `sep_downsample`, `int_downsample`, `fullsize_downsample`, `h2v1_downsample`, `h2v2_downsample`; smoothing paths under `INPUT_SMOOTHING_SUPPORTED`.
- **Dependencies:** Uses `j_compress_ptr` fields (`comp_info`, sampling factors, DCT scaled sizes, `smoothing_factor`), memory manager via `jinit_downsampler`, and utility `jcopy_sample_rows`.
- **Integration role:** Selected by `jinit_downsampler`; called by prep controller once per row group; prepares data width for DCT block alignment.
- **Risks:** Non-box-filter ratios rely on generic integer averaging quality; smoothing only implemented for specific ratios; `CCIR601_sampling` hard-fails; edge padding mutates source rows.
- **Study notes:** Trace how `need_context_rows` couples with prep controller; compare smoothing math with spec intent for 2h2v.

## `sources/gaming/wine/libs/jpeg/jdapimin.c`
- **Purpose:** Minimal decompressor API lifecycle/state handling shared by full decode and transcoding.
- **Important symbols/config:** `jpeg_CreateDecompress`, `jpeg_read_header`, `jpeg_consume_input`, `jpeg_finish_decompress`, `default_decompress_parms`; state constants (`DSTATE_*`).
- **Dependencies:** Input controller (`inputctl`), marker reader, source manager (`src`), common memory/error APIs, and later `jdapistd` flow.
- **Integration role:** Entry point from application into decompressor state machine; initializes modules and transitions START → INHEADER → READY.
- **Risks:** Color-space guessing is heuristic when markers/IDs are ambiguous; strict state checks can hard-error on misuse; suspension behavior must be honored by caller loops.
- **Study notes:** Read with `jdinput.c` for marker/scan transitions and with `jpeglib.h` for public API contract.

## `sources/gaming/wine/libs/jpeg/jdapistd.c`
- **Purpose:** Standard full-decompression API (non-transcoding path): start decode, output pass setup, scanline/raw reads, buffered-image pass control.
- **Important symbols/config:** `jpeg_start_decompress`, `output_pass_setup`, `jpeg_read_scanlines`, `jpeg_read_raw_data`; buffered mode under `D_MULTISCAN_FILES_SUPPORTED`.
- **Dependencies:** Master controller (`prepare_for_output_pass`, `finish_output_pass`), main/coef/inputctl modules, progress monitor hooks.
- **Integration role:** Bridges header-ready state to active output consumption; drives dummy passes for quantization and multi-scan preload.
- **Risks:** Caller must obey state model (`DSTATE_*`); raw mode requires buffer sized to one iMCU row; suspension can return partial progress.
- **Study notes:** Follow interaction with `jdcoefct.c` and `jdmainct.c` to understand row production mechanics.

## `sources/gaming/wine/libs/jpeg/jdarith.c`
- **Purpose:** Arithmetic entropy decoder for sequential/progressive JPEG scans.
- **Important symbols/config:** `arith_entropy_decoder`; core `arith_decode`; scan decoders (`decode_mcu_*`); `start_pass`; stat-bin sizes `DC_STAT_BINS/AC_STAT_BINS`.
- **Dependencies:** Arithmetic table `jpeg_aritab`, marker restart reader, component scan params (`Ss/Se/Ah/Al`), memory manager allocations.
- **Integration role:** Plugged into entropy interface (`cinfo->entropy`) when arithmetic coding is used; decodes MCU coefficients into block buffers.
- **Risks:** Explicitly no suspension support (`JERR_CANT_SUSPEND` path); malformed data can trigger overflow warnings then error state (`ct=-1`); restart correctness is critical.
- **Study notes:** Compare progression validation and decode paths against `jdhuff.c` for equivalent scan semantics.

## `sources/gaming/wine/libs/jpeg/jdcoefct.c`
- **Purpose:** Coefficient buffer controller between entropy decode and IDCT; supports one-pass, full-buffer multipass, and progressive block smoothing.
- **Important symbols/config:** `my_coef_controller`; `decompress_onepass`, `consume_data`, `decompress_data`, `decompress_smooth_data`; `BLOCK_SMOOTHING_SUPPORTED`.
- **Dependencies:** Entropy decoder (`decode_mcu`), virtual block arrays via memory manager, IDCT function table (`cinfo->idct->inverse_DCT`), input controller pass boundaries.
- **Integration role:** Top of decompressor core data path: ingests MCU coefficients, stores/streams blocks, invokes IDCT into sample planes.
- **Risks:** Multiple mode/state counters (`input_iMCU_row`, offsets) are easy to desynchronize; smoothing depends on quant tables and progressive `coef_bits`; suspension handling must preserve counters.
- **Study notes:** Inspect `smoothing_ok` conditions and K.8 estimation math alongside progressive scan updates in entropy modules.

## `sources/gaming/wine/libs/jpeg/jdcolor.c`
- **Purpose:** Output colorspace conversion from JPEG internal planes to requested output format.
- **Important symbols/config:** `my_color_deconverter`; table builders (`build_ycc_rgb_table`, `build_bg_ycc_rgb_table`, `build_rgb_y_table`); converters (`ycc_rgb_convert`, `rgb_gray_convert`, `null_convert`, `ycck_cmyk_convert`, etc.).
- **Dependencies:** `cinfo` color-space markers/flags (`jpeg_color_space`, `out_color_space`, `color_transform`, `quantize_colors`), range-limit table, component-needed flags.
- **Integration role:** Post-IDCT stage before quantization/output packing; also prunes upstream work by marking unused components.
- **Risks:** Many conversions intentionally unsupported (`JERR_CONVERSION_NOTIMPL`); modulo assumptions for RGB1 paths depend on `MAXJSAMPLE+1` power-of-two; table memory scales with sample precision.
- **Study notes:** Map conversion choices to `default_decompress_parms` guesses and application overrides.

## `sources/gaming/wine/libs/jpeg/jdct.h`
- **Purpose:** Private DCT/IDCT shared declarations, typedefs, arithmetic macros, and routine externs.
- **Important symbols/config:** `DCTELEM` conditional typedef, `ISLOW/IFAST/FLOAT_MULT_TYPE`, `IDCT_range_limit`, `MULTIPLY16*`, `IRIGHT_SHIFT`, exhaustive FDCT/IDCT function declarations for scaled block sizes.
- **Dependencies:** Compile-time knobs (`BITS_IN_JSAMPLE`, `JPEG_DATA_PRECISION`, `RANGE_BITS`, feature macros), `jpegint.h` conventions.
- **Integration role:** Contract layer used by DCT managers (`jcdctmgr.c`, `jddctmgr.c`) and concrete DCT kernels.
- **Risks:** Build-time macro mismatches can silently alter numeric range/precision behavior; linker-name shortening path (`NEED_SHORT_EXTERNAL_NAMES`) adds portability complexity.
- **Study notes:** Keep this header in sync mentally with enabled `*_SUPPORTED` macros in build config.

## `sources/gaming/wine/libs/jpeg/jddctmgr.c`
- **Purpose:** Inverse DCT manager selecting per-component IDCT routine and constructing method-specific dequant multiplier tables.
- **Important symbols/config:** `my_idct_controller`, `start_pass`, `cur_method[]`, `multiplier_table` union; method selection by `(DCT_h_scaled_size, DCT_v_scaled_size)` and `cinfo->dct_method`.
- **Dependencies:** Quant tables latched in `compptr->quant_table`, IDCT routines declared in `jdct.h`, memory manager for per-component `dct_table`.
- **Integration role:** Output-pass setup stage; prepares IDCT function pointers and fast lookup tables consumed during coefficient expansion.
- **Risks:** Unsupported compile combinations throw `JERR_NOT_COMPILED`; missing quant table leaves zero multipliers (intentional gray output until available); precision/scaling branch complexity can hide numeric drift.
- **Study notes:** Correlate with `jdinput.c` quant-table latching and `jdcoefct.c` inverse_DCT invocation paths.

## `sources/gaming/wine/libs/jpeg/jdhuff.c`
- **Purpose:** Huffman entropy decoder for sequential and progressive JPEG, with robust suspension/restart handling.
- **Important symbols/config:** `d_derived_tbl`, `huff_entropy_decoder`, bit-buffer macros (`CHECK_BIT_BUFFER`, `HUFF_DECODE`), `jpeg_make_d_derived_tbl`, `decode_mcu*`, progression tracking via `coef_bits`.
- **Dependencies:** Source manager refill callbacks, marker restart reader, Huffman tables from markers or defaults, scan params (`Ss/Se/Ah/Al`), natural order tables.
- **Integration role:** Core compressed-bitstream to coefficient-block stage for Huffman-coded scans; heavily used in runtime hot path.
- **Risks:** Macro-heavy control flow is fragile to modification; corruption handling degrades gracefully but may mask upstream issues; progressive AC refine requires careful rollback on suspension.
- **Study notes:** Follow `start_pass_huff_decoder` precomputation (`coef_limit`, table pointers) for performance rationale.

## `sources/gaming/wine/libs/jpeg/jdinput.c`
- **Purpose:** Decompressor input control: marker consumption, initial/per-scan setup, quant-table latching, and scan transition logic.
- **Important symbols/config:** `my_input_controller`, `initial_setup`, `per_scan_setup`, `latch_quant_tables`, `consume_markers`, `start_input_pass`, `finish_input_pass`.
- **Dependencies:** Marker reader (`read_markers`), entropy/coefficient controllers, global structs (`comp_info`, sampling factors, progression fields).
- **Integration role:** Orchestrates header-to-scan evolution; computes core geometry (`MCUs_per_row`, block sizes, `natural_order`, `lim_Se`) used across decoder modules.
- **Risks:** Many hard validity checks (precision, sampling, MCU size); pseudo-SOS handling is subtle; quant-table copy semantics mean later slot changes are intentionally ignored per component.
- **Study notes:** Essential companion to `jdapimin.c` state machine and to entropy modules for scan parameter legality.

## `sources/gaming/wine/libs/jpeg/jdmainct.c`
- **Purpose:** Main sample buffer controller between coefficient/IDCT output and postprocessor; manages row-group flow and optional context rows.
- **Important symbols/config:** `my_main_controller`, `process_data_simple_main`, `process_data_context_main`, context states (`CTX_*`), “funny pointer” machinery (`alloc_funny_pointers`, `make_funny_pointers`, wrap/bottom pointer setters).
- **Dependencies:** Coefficient controller `decompress_data`, postprocessor `post_process_data`, upsampler flag `need_context_rows`, per-component sampling geometry.
- **Integration role:** Feeds postprocessing in row groups, handling buffering and edge-context duplication without data copies.
- **Risks:** Context-mode pointer choreography is intricate and easy to break; unsupported case when context needed with `min_DCT_v_scaled_size < 2`; bottom padding relies on precise row math.
- **Study notes:** Draw the pointer-map transitions while stepping `whichptr/context_state` to internalize suspend/resume behavior.

