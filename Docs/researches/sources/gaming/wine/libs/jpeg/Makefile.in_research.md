# Research: sources/gaming/wine/libs/jpeg/Makefile.in

Source group: `group-020139-ad53dc795cc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/jpeg/LICENSE`
- **Purpose:** IJG license and warranty terms for the bundled JPEG code.
- **Important terms:** “AS IS” no warranty/liability; broad use/copy/modify/distribute rights; attribution/documentation obligations for source and binary redistribution.
- **Integration role:** Governs legal use of this `libs/jpeg` subtree inside Wine.
- **Risks:** Packaging/compliance risk if README/copyright notice or required binary attribution text is omitted.
- **Study notes:** Compare project distribution docs/installers against clauses (1) and (2), especially binary attribution wording.

## FILE: `sources/gaming/wine/libs/jpeg/Makefile.in`
- **Purpose:** Declares `libjpeg.a` static library target and source compilation unit list.
- **Important symbols/config:** `STATICLIB = libjpeg.a`; `SOURCES = ...` includes compressor/decompressor/core support C files.
- **Dependencies:** Build system consuming `Makefile.in`; each listed module depends on IJG headers/macros.
- **Integration role:** Defines compilation boundary for Wine’s in-tree JPEG implementation.
- **Risks:** Missing/extra source entries can silently desync feature set or break link-time symbols.

## FILE: `sources/gaming/wine/libs/jpeg/jaricom.c`
- **Purpose:** Defines arithmetic coding probability state table (`jpeg_aritab`) used by arithmetic encoder/decoder.
- **Important symbols/config:** `V(...)` packing macro; `const INT32 jpeg_aritab[114]`; special fixed-probability entry index 113.
- **Dependencies:** `jinclude.h`, `jpeglib.h`; consumers in arithmetic coder modules must match bit packing format.
- **Integration role:** Central shared static data for JPEG/JBIG-style arithmetic state transitions.
- **Risks:** Any packing/layout change without synchronized encoder/decoder changes will corrupt streams.

## FILE: `sources/gaming/wine/libs/jpeg/jcapimin.c`
- **Purpose:** Minimal compressor API lifecycle and utility entry points.
- **Important symbols/config:** `jpeg_CreateCompress`, `jpeg_destroy_compress`, `jpeg_abort_compress`, `jpeg_suppress_tables`, `jpeg_finish_compress`, marker writing APIs, `jpeg_write_tables`.
- **Dependencies:** Common memory/error/destination/marker modules; global state machine constants (`CSTATE_*`).
- **Integration role:** Public-facing control layer that initializes object state, validates ABI version/struct size, and drives finalization.
- **Risks:** `jpeg_write_tables` intentionally may leak working memory if called repeatedly without full reset; strict state checks trigger hard errors on misuse.

## FILE: `sources/gaming/wine/libs/jpeg/jcapistd.c`
- **Purpose:** Standard full-compression APIs for starting compression and feeding scanlines/raw data.
- **Important symbols/config:** `jpeg_start_compress`, `jpeg_write_scanlines`, `jpeg_write_raw_data`; `write_all_tables` safety behavior.
- **Dependencies:** Master controller, destination manager, entropy/coef/main pipeline.
- **Integration role:** Main app entry path for streaming image data into compressor core.
- **Risks:** Wrong `global_state` usage or undersized raw iMCU input causes hard errors; extra scanlines are warned/ignored.

## FILE: `sources/gaming/wine/libs/jpeg/jcarith.c`
- **Purpose:** Arithmetic entropy encoder implementation for sequential and progressive JPEG scans.
- **Important symbols/config:** `arith_entropy_encoder` state, `arith_encode`, scan-specific `encode_mcu_*`, restart handling, `DC_STAT_BINS=64`, `AC_STAT_BINS=256`, optional `CALCULATE_SPECTRAL_CONDITIONING`.
- **Dependencies:** `jpeg_aritab`, marker/destination managers, scan parameters (`Ss/Se/Ah/Al`), memory manager.
- **Integration role:** Entropy backend selected when `cinfo->arith_code` is enabled.
- **Risks:** Module explicitly does not support suspension; output buffer exhaustion maps to fatal `JERR_CANT_SUSPEND`.

## FILE: `sources/gaming/wine/libs/jpeg/jccoefct.c`
- **Purpose:** Coefficient buffer controller between FDCT output and entropy coding.
- **Important symbols/config:** `my_coef_controller`, pass modes (`JBUF_PASS_THRU`, `JBUF_SAVE_AND_PASS`, `JBUF_CRANK_DEST`), single-MCU vs full-image virtual buffers.
- **Dependencies:** FDCT module, entropy encoder, virtual array memory APIs.
- **Integration role:** Top-level compressor data staging for single-pass and multipass/optimized scans.
- **Risks:** Suspension in single-pass redoes DCT work for the current MCU (performance cost); buffer-mode mismatches are fatal.

## FILE: `sources/gaming/wine/libs/jpeg/jccolor.c`
- **Purpose:** Input colorspace conversion into JPEG internal component planes.
- **Important symbols/config:** RGB→YCbCr lookup tables (`rgb_ycc_tab`), conversion methods (`rgb_ycc_convert`, `rgb_gray_convert`, `cmyk_ycck_convert`, `rgb_rgb1_convert`, `null_convert`), transform checks (`color_transform`).
- **Dependencies:** `cinfo` color space enums, component metadata, memory allocation for lookup tables.
- **Integration role:** First preprocessing stage before downsampling/DCT.
- **Risks:** Unsupported in/out colorspace combinations fail hard; assumptions like modulo behavior and component counts must hold.

## FILE: `sources/gaming/wine/libs/jpeg/jcdctmgr.c`
- **Purpose:** Forward DCT manager: selects DCT kernel variant and builds per-component quantization divisor tables.
- **Important symbols/config:** `my_fdct_controller`, `forward_DCT`/`forward_DCT_float`, method selection (`JDCT_ISLOW/IFAST/FLOAT`), extensive scaled-DCT size dispatch.
- **Dependencies:** `jdct.h` DCT implementations, quant tables, compile-time feature macros (`DCT_*_SUPPORTED`).
- **Integration role:** Bridges sampled image blocks to quantized coefficient blocks used by entropy coding.
- **Risks:** Unsupported DCT size/method triggers runtime errors; divisor scaling is precision-sensitive and compile-config dependent.

## FILE: `sources/gaming/wine/libs/jpeg/jchuff.c`
- **Purpose:** Huffman entropy encoder for sequential and progressive JPEG, including optional table optimization.
- **Important symbols/config:** `huff_entropy_encoder`, `savable_state`, derived tables (`c_derived_tbl`), bit emit/flush paths, `encode_mcu_*`, `jpeg_gen_optimal_table`, `MAX_CORR_BITS`.
- **Dependencies:** Destination manager, restart logic, scan params, Huffman table definitions/allocators.
- **Integration role:** Primary entropy backend when arithmetic coding is off; handles both output and stats-gather passes.
- **Risks:** Progressive mode does not support suspension; correction-bit buffer overflow is guarded but bounded by `MAX_CORR_BITS`; malformed tables/error paths are fatal.

## FILE: `sources/gaming/wine/libs/jpeg/jcinit.c`
- **Purpose:** Compressor module wiring and image-dimension/scaling initialization.
- **Important symbols/config:** `jpeg_calc_jpeg_dimensions`, `jinit_compress_master`, module init order, DCT scaling calculations, `realize_virt_arrays`.
- **Dependencies:** All compressor submodules (color/downsample/prep/fdct/entropy/coef/main/marker), memory manager.
- **Integration role:** Central bootstrap that validates basic inputs and constructs full compression pipeline.
- **Risks:** Dimension overflow and precision mismatches abort early; module order is critical for valid startup state.

## FILE: `sources/gaming/wine/libs/jpeg/jcmainct.c`
- **Purpose:** Main compression buffer controller between preprocessor and coefficient controller.
- **Important symbols/config:** `my_main_controller`, `process_data_simple_main`; `FULL_MAIN_BUFFER_SUPPORTED` is disabled in this build path.
- **Dependencies:** Preprocessor (`prep`) and coefficient controller (`coef`) callbacks.
- **Integration role:** Consumes row groups and forwards full iMCU rows downstream; coordinates suspension bookkeeping.
- **Risks:** Suspension handling adjusts `in_row_ctr` with a deliberate “undo” hack; incorrect caller expectations could mis-handle end-of-image flow.

## FILE: `sources/gaming/wine/libs/jpeg/jcmarker.c`
- **Purpose:** JPEG marker writer for headers, tables, scans, trailers, and user markers.
- **Important symbols/config:** Marker enum (`M_SOF*`, `M_DQT`, `M_DHT`, `M_DAC`, `M_SOS`, etc.), `write_file_header/frame_header/scan_header/file_trailer`, APP0/APP14 emitters, DRI tracking.
- **Dependencies:** Quant/Huffman/arithmetic table state, compression scan/frame metadata, destination manager.
- **Integration role:** Serializes JPEG syntax around entropy-coded data and controls standards/profile signaling.
- **Risks:** Marker writing path does not support suspension; profile/baseline decisions depend on table precision and coding mode.

## FILE: `sources/gaming/wine/libs/jpeg/jcmaster.c`
- **Purpose:** Master compression control: validation, scan script handling, pass scheduling.
- **Important symbols/config:** `my_comp_master`, pass types (`main_pass`, `huff_opt_pass`, `output_pass`), `initial_setup`, `validate_script`, `per_scan_setup`, `prepare_for_pass`.
- **Dependencies:** Component metadata, scan scripts, entropy optimizer settings, marker writer, all pipeline modules.
- **Integration role:** Governs inter-pass finite-state machine and per-scan MCU geometry.
- **Risks:** Invalid progressive/sequential scripts hard-fail; auto-forcing `optimize_coding` in some non-default modes changes performance/behavior.

## FILE: `sources/gaming/wine/libs/jpeg/jcomapi.c`
- **Purpose:** Shared compressor/decompressor public helpers for abort/destroy and table allocation/default Huffman tables.
- **Important symbols/config:** `jpeg_abort`, `jpeg_destroy`, `jpeg_alloc_quant_table`, `jpeg_alloc_huff_table`, `jpeg_std_huff_table`.
- **Dependencies:** Memory manager pool APIs; compressor/decompressor structs.
- **Integration role:** Common lifecycle cleanup and canonical default table provisioning.
- **Risks:** `jpeg_abort` does not close external data sources/destinations (application responsibility).

## FILE: `sources/gaming/wine/libs/jpeg/jconfig.h`
- **Purpose:** Configure-generated compile-time feature/config header.
- **Important symbols/config:** Type/platform flags (`HAVE_*`), Windows `boolean` override, `INLINE`, internal options under `JPEG_INTERNALS`, optional cjpeg/djpeg format support macros.
- **Dependencies:** Included by IJG sources to control conditional compilation.
- **Integration role:** Defines portability and feature surface for this build of libjpeg in Wine.
- **Risks:** Mismatched generated config vs target compiler/platform can cause ABI or behavior differences.

## FILE: `sources/gaming/wine/libs/jpeg/jcparam.c`
- **Purpose:** Default parameter and quality/colorspace setup helpers for compression API consumers.
- **Important symbols/config:** Quant table APIs (`jpeg_add_quant_table`, `jpeg_set_quality`, scaling curve), defaults (`jpeg_set_defaults`), colorspace setup (`jpeg_set_colorspace`, `jpeg_default_colorspace`), progressive script generator (`jpeg_simple_progression`).
- **Dependencies:** Memory manager, component arrays, Huffman defaults, scan script support.
- **Integration role:** High-level configuration layer that hides low-level compressor internals for typical callers.
- **Risks:** Some defaults are precision/mode dependent (e.g., arithmetic coding enabled for >8-bit); unsupported colorspace transforms error out.

## FILE: `sources/gaming/wine/libs/jpeg/jcprepct.c`
- **Purpose:** Preprocessing controller handling color conversion buffering, downsampling orchestration, and edge padding.
- **Important symbols/config:** `my_prep_controller`, `pre_process_data` (simple path), optional context-row path (`pre_process_context`) gated by `CONTEXT_ROWS_SUPPORTED`.
- **Dependencies:** Color converter, downsampler, sample-array allocation and copy utilities.
- **Integration role:** Feeds downsampled, padded row groups to main controller/coef pipeline.
- **Risks:** Context-row logic depends on compile-time smoothing support and careful ring/wrap pointer handling; bottom padding assumptions affect boundary correctness.



