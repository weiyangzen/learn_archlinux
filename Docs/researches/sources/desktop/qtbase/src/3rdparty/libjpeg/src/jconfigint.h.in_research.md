# Research: sources/desktop/qtbase/src/3rdparty/libjpeg/src/jconfigint.h.in

Source group: `group-013998-8b70c0f21518`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcmaster.c`
- **Purpose:** Master compressor orchestration: validates parameters, computes derived geometry, validates scan scripts, and drives pass/scan state transitions.
- **Important symbols/config:** `initial_setup()`, `validate_script()`, `select_scan_parameters()`, `per_scan_setup()`, `prepare_for_pass()`, `finish_pass_master()`, `jinit_c_master_control()`, `using_std_huff_tables()`. Heavily gated by `C_PROGRESSIVE_SUPPORTED`, `C_LOSSLESS_SUPPORTED`, `ENTROPY_OPT_SUPPORTED`, `JPEG_LIB_VERSION`.
- **Dependencies:** Uses compressor submodules via function pointers (`cconvert`, `downsample`, `prep`, `fdct`, `entropy`, `coef`, `main`, `marker`), plus common error macros and geometry helpers (`jdiv_round_up`).
- **Integration role:** Central state machine between API setup (`jpeg_set_defaults` etc.) and actual encode pipeline; decides pass count/type (`main_pass`, `huff_opt_pass`, `output_pass`) and header emission timing.
- **Risks:** Complex conditional behavior across progressive/lossless/arithmetic/transcode paths; strict scan-script validation can reject borderline inputs; `optimize_coding` auto-forcing (12-bit/progressive/lossless) changes performance/output determinism.
- **Study notes:** Trace call order: `jinit_c_master_control()` → `prepare_for_pass()` per pass → entropy finish → `finish_pass_master()` progression. Pay attention to restart interval conversion and scan-number transitions.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcmaster.h`
- **Purpose:** Private compressor-master type definitions.
- **Important symbols/config:** `c_pass_type` enum and `my_comp_master` with counters (`pass_number`, `total_passes`, `scan_number`) and `jpeg_version`.
- **Dependencies:** Extends public `jpeg_comp_master` ABI-facing struct.
- **Integration role:** Backing storage for logic in `jcmaster.c`.
- **Risks:** Any layout change affects internal casting (`my_master_ptr`) across compressor code.
- **Study notes:** Small but critical for pass-state consistency and embedded version string linkage.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcomapi.c`
- **Purpose:** Shared compress/decompress lifecycle and table-allocation API.
- **Important symbols/config:** `jpeg_abort()`, `jpeg_destroy()`, `jpeg_alloc_quant_table()`, `jpeg_alloc_huff_table()`.
- **Dependencies:** Memory manager vtable (`free_pool`, `self_destruct`, `alloc_small`), global state enums, decompressor marker-list fields.
- **Integration role:** Safety reset/cleanup backbone reused by both halves of library.
- **Risks:** Incorrect state assumptions after abort can cause UAF in callers that keep stale pointers; destination/source termination is explicitly caller responsibility.
- **Study notes:** `jpeg_abort()` frees non-permanent pools only, enabling object reuse.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jconfig.h`
- **Purpose:** Qt-generated concrete build config for public/lib behavior macros.
- **Important symbols/config:** `JPEG_LIB_VERSION 80`, `LIBJPEG_TURBO_VERSION 3.1.4`, arithmetic coding support enabled, `MEM_SRCDST_SUPPORTED`, `BITS_IN_JSAMPLE 8`.
- **Dependencies:** Consumed by most compilation units to gate features.
- **Integration role:** Frozen build-time feature contract for this Qt vendored copy.
- **Risks:** Divergence from upstream defaults (e.g., SIMD macros not here) can change capability/perf expectations.
- **Study notes:** This is generated output; compare with `.in` template to understand toggles.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jconfig.h.in`
- **Purpose:** CMake template for public config header generation.
- **Important symbols/config:** Placeholders for version, arithmetic flags, SIMD, platform typedef overrides (Windows `boolean`, `INT32`), `RIGHT_SHIFT_IS_UNSIGNED`.
- **Dependencies:** CMake configure step.
- **Integration role:** Source of truth for portable public macro surface.
- **Risks:** Platform-conditional typedefs can conflict with external headers if include order is unusual.
- **Study notes:** Comment block explains modern `BITS_IN_JSAMPLE` compatibility rationale despite runtime precision selection.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jconfigint.h`
- **Purpose:** Qt-generated internal config header for private compile-time knobs.
- **Important symbols/config:** `BUILD`, `INLINE`, `PACKAGE_NAME`, `VERSION`, computed `SIZEOF_SIZE_T`, fallback `FALLTHROUGH`, arithmetic coding toggles redefined for `BITS_IN_JSAMPLE == 8`.
- **Dependencies:** Internal source files requiring hidden/internal macros.
- **Integration role:** Supplies non-public portability/perf constants (intrinsic availability, fallthrough behavior).
- **Risks:** Hardcoded/stripped values (e.g., empty `BUILD`, `FALLTHROUGH`) may lose diagnostics/attributes compared to richer template detection.
- **Study notes:** Undef/redef pattern means this header can override earlier macro decisions.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jconfigint.h.in`
- **Purpose:** Template for internal configuration header.
- **Important symbols/config:** placeholders for symbol visibility, TLS, inline keyword, builtin/intrin detection, fallthrough attribute probing, `WITH_SIMD` toggle.
- **Dependencies:** CMake-generated feature detection.
- **Integration role:** Canonical internal portability logic before Qt materializes it.
- **Risks:** Misdetected compiler features here can silently disable fast paths or introduce UB-workarounds mismatch.
- **Study notes:** Compare rendered `jconfigint.h` to see what Qt intentionally simplified.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcparam.c`
- **Purpose:** Compressor default-parameter and colorspace/quality setup API.
- **Important symbols/config:** `jpeg_set_defaults()`, `jpeg_set_quality()`, `jpeg_quality_scaling()`, `jpeg_set_colorspace()`, `jpeg_default_colorspace()`, progressive script builders (`jpeg_simple_progression()`), lossless enable (`jpeg_enable_lossless()`).
- **Dependencies:** Uses default Huffman table loader (`jstdhuff.c` include), quant/huff allocators, compressor state checks.
- **Integration role:** Main high-level tuning surface before compression starts.
- **Risks:** Implicit defaults (subsampling, markers, optimize_coding for 12-bit) affect output compatibility/size; color-space inference for unknown formats can mislabel content if caller is sloppy.
- **Study notes:** `jpeg_simple_progression()` allocates/reuses script space and rewrites scan plan; inspect for multi-component scan behavior.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcphuff.c`
- **Purpose:** Progressive Huffman entropy encoder implementation (initial/refinement scans).
- **Important symbols/config:** `phuff_entropy_encoder`, `start_pass_phuff()`, `encode_mcu_DC_first/AC_first/DC_refine/AC_refine`, `emit_eobrun()`, `finish_pass_phuff()`, gather-statistics path for optimal tables.
- **Dependencies:** Huffman derived-table generation (`jpeg_make_c_derived_tbl`, `jpeg_gen_optimal_table`), restart handling, optional SIMD prep helpers, bit output manager.
- **Integration role:** Active entropy backend when compressing progressive Huffman JPEG.
- **Risks:** Highly stateful bit/EOBRUN/correction-bit handling; restart and refinement logic is correctness-critical. No output suspension support in this module.
- **Study notes:** Separate “prepare” helpers precompute bitmasks/abs values; helpful focal point for SIMD/non-SIMD parity review.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcprepct.c`
- **Purpose:** Compression preprocessor controller (color conversion buffering + downsampling feed + vertical padding).
- **Important symbols/config:** `my_prep_controller`, `pre_process_data()`, `pre_process_context()`, `create_context_buffer()`, `_jinit_c_prep_controller()`.
- **Dependencies:** `cconvert`, `downsample`, sampling factors, context-row support via `INPUT_SMOOTHING_SUPPORTED`.
- **Integration role:** Bridges scanline input and downsampler row-group API.
- **Risks:** Edge padding and wraparound-pointer logic are easy bug sites (top/bottom replication, context stop indices).
- **Study notes:** Understand two modes clearly: simple one-group buffering vs. 3-group context buffering with 5-group pointer wrap.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcsample.c`
- **Purpose:** Downsampling algorithms per component.
- **Important symbols/config:** method table in `my_downsampler`; kernels `fullsize`, `h2v1`, `h2v2`, `int_downsample`, smoothing variants; `_jinit_downsampler()`.
- **Dependencies:** Sampling factors from `comp_info`, optional SIMD dispatch (`jsimd_*`), smoothing/context-row cooperation with prep controller.
- **Integration role:** Produces component planes sized for DCT/MCU pipeline.
- **Risks:** Nonstandard sampling ratios rely on generic integer path (quality/perf tradeoff); smoothing only valid for certain factors and can silently downgrade with trace.
- **Study notes:** `expand_right_edge()` is fundamental for horizontal padding assumptions across all kernels.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jctrans.c`
- **Purpose:** Transcoding-side compressor path for writing preexisting DCT coefficients.
- **Important symbols/config:** `jpeg_write_coefficients()`, `jpeg_copy_critical_parameters()`, `transencode_master_selection()`, custom coef controller (`compress_output()`).
- **Dependencies:** Master control init with `transcode_only`, entropy backends, marker writer, virtual block arrays.
- **Integration role:** Enables lossless transcoding workflows (decode coeffs → re-encode).
- **Risks:** Strict quant-table consistency checks can fail for unusual source files (reused slots mismatch); dummy block synthesis must preserve DC continuity.
- **Study notes:** Input sample pipeline is bypassed; coef controller directly feeds entropy coder from virtual arrays.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdapimin.c`
- **Purpose:** Core decompressor API lifecycle and header/input state machine.
- **Important symbols/config:** `jpeg_CreateDecompress()`, `jpeg_read_header()`, `jpeg_consume_input()`, `jpeg_finish_decompress()`, `default_decompress_parms()`.
- **Dependencies:** Marker reader, input controller, shared abort/destroy APIs, master extension storage (`my_decomp_master` allocation).
- **Integration role:** Entry layer between application and decompression engine.
- **Risks:** Color-space guessing heuristics may misinterpret marker-poor files; state transitions are strict and easy to misuse from caller side.
- **Study notes:** `jpeg_read_header()` is mostly wrapper over `jpeg_consume_input()` plus EOI/tables-only handling.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdapistd.c`
- **Purpose:** Standard full decompression operations (start/output/scanline/raw/skip/crop, buffered-image mode).
- **Important symbols/config:** `jpeg_start_decompress()`, `output_pass_setup()`, `_jpeg_read_scanlines()`, `_jpeg_skip_scanlines()`, `_jpeg_crop_scanline()`, `_jpeg_read_raw_data()`, buffered mode APIs.
- **Dependencies:** Master/main/coef/upsample/cquant modules, multiscAN support, precision-specific process entry points.
- **Integration role:** Primary runtime driving functions after headers are parsed.
- **Risks:** Skip/crop logic is intricate with context rows and merged upsampling; alignment constraints in crop are strict and can surprise callers.
- **Study notes:** `_jpeg_skip_scanlines()` has multiple fast/slow paths depending on scan mode and upsampler state; worth tracing for performance-sensitive partial decode use.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdarith.c`
- **Purpose:** Arithmetic entropy **decoder** for sequential and progressive JPEG.
- **Important symbols/config:** `arith_entropy_decoder`, core `arith_decode()`, restart `process_restart()`, mode-specific MCU decoders, `start_pass()`, `jinit_arith_decoder()`.
- **Dependencies:** Arithmetic probability table `jpeg_aritab`, marker/source managers, scan progression metadata (`coef_bits`).
- **Integration role:** Selected when arithmetic coding is present in input.
- **Risks:** Tight bit-interval state machine (`c/a/ct`) is fragile; malformed streams can trigger warning/error states and “insufficient” behavior nuances.
- **Study notes:** Header comment says “encoding routines” but implementation is decoding; treat as documentation inconsistency, not functional behavior.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdatadst.c`
- **Purpose:** Destination managers for compression output to `FILE*` and memory buffer.
- **Important symbols/config:** `jpeg_stdio_dest()`, `jpeg_mem_dest()`, `init/empty/term_*_destination`, fixed `OUTPUT_BUF_SIZE` growth-by-doubling for memory mode.
- **Dependencies:** stdio and malloc/free; error manager for write/OOM failures.
- **Integration role:** Pluggable sink layer under compressor’s marker/entropy output.
- **Risks:** Memory destination reallocation strategy can cause large copies; caller owns final buffer lifetime in mem mode.
- **Study notes:** Reuse checks prevent attaching incompatible existing destination manager structs.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdatasrc.c`
- **Purpose:** Source managers for decompression input from `FILE*` and memory buffer.
- **Important symbols/config:** `jpeg_stdio_src()`, `jpeg_mem_src()`, `fill_input_buffer()`, `skip_input_data()`, fake EOI insertion on EOF.
- **Dependencies:** stdio reads, marker resync default function, error/warn macros.
- **Integration role:** Pluggable byte-source layer beneath marker/input controller.
- **Risks:** EOF recovery via fake EOI may hide truncation severity; skip logic is deliberately simple and may be inefficient for huge skips.
- **Study notes:** `jpeg_mem_src()` treats empty input as fatal and uses non-suspending semantics.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jdcoefct.c`
- **Purpose:** Decompression coefficient controller between entropy decode and IDCT/output.
- **Important symbols/config:** single-pass `decompress_onepass()`, multipass `consume_data()/decompress_data()`, optional smoothing path `decompress_smooth_data()`, `_jinit_d_coef_controller()`.
- **Dependencies:** Entropy decoder, IDCT dispatch table, virtual block arrays, cropping bounds from master, optional block smoothing and progression metadata.
- **Integration role:** Top-level lossy decode core; also input-side storage for transcoding.
- **Risks:** High complexity around MCU/iMCU counters, suspension resume points, and progressive smoothing math; cropping windowing intersects IDCT loop indexing.
- **Study notes:** Distinguish clearly: no-full-buffer mode (lockstep decode/output) vs full-buffer mode (input/output decoupled, required for multiscAN and advanced features).

