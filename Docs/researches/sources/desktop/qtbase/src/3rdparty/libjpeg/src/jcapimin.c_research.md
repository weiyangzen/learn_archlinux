# Research: sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcapimin.c

Source group: `group-013997-67239af3411f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/change.log`
- **Purpose:** Historical change log (IJG-focused subset) kept for reference in libjpeg-turbo vendored source.
- **Important symbols/config:** Versioned entries (v5→v9d), feature flags implied by notes (`C_ARITH_CODING_SUPPORTED`, progressive/lossless/transforms), API additions like `jpeg_mem_src()`, `jpeg_mem_dest()`, `jpeg_default_qtables()`.
- **Dependencies:** Documentation-level dependency; points readers to `ChangeLog.md` for libjpeg-turbo-specific history.
- **Integration role:** Provides rationale/background for behavior seen in current source (crop/wipe/drop, arithmetic coding, restart handling, table behavior, ABI checks).
- **Risks & study notes:** Not authoritative for full project history; stale/missing turbo-specific details. Use alongside current code and `ChangeLog.md`, not as implementation truth.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jaricom.c`
- **Purpose:** Defines arithmetic coding probability state table used by encoder/decoder.
- **Important symbols/config:** `jpeg_aritab[114]`, packing macro `V(i,a,b,c,d)`, special fixed-probability entry index `113` (0.5 model).
- **Dependencies:** Included by arithmetic entropy modules (`jcarith.c`/decoder counterpart); relies on `JLONG` packing contract matching codec logic.
- **Integration role:** Core shared constant table implementing ITU-T T.81/T.82 state machine transitions.
- **Risks & study notes:** Any change to bit packing/table semantics breaks wire compatibility. Treat as spec data, not tunable heuristics.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcapimin.c`
- **Purpose:** “Minimum” compression API entry points and lifecycle control.
- **Important symbols/config:** `jpeg_CreateCompress()`, `jpeg_finish_compress()`, `jpeg_write_tables()`, `jpeg_suppress_tables()`, state checks via `CSTATE_*`.
- **Dependencies:** Memory manager (`jinit_memory_mgr`), marker writer, destination manager, master/coef modules, precision-specific function pointers.
- **Integration role:** Owns compressor object initialization/destruction, marker writing APIs, pass completion, table-only stream output.
- **Risks & study notes:** Strict global-state sequencing; `jpeg_write_tables()` intentionally avoids `jpeg_abort()` (possible repeated-call leak pattern). Precision-path dispatch (8/12/16) is a key review area.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcapistd.c`
- **Purpose:** Standard full-compression API path (scanline/raw-data write entry points).
- **Important symbols/config:** `jpeg_start_compress()`, `_jpeg_write_scanlines()`, `_jpeg_write_raw_data()`, `write_all_tables`, `raw_data_in`, precision checks.
- **Dependencies:** Uses master controller startup, destination init, coef/main modules, progress monitor callbacks.
- **Integration role:** Bridge from application-provided image rows to internal compressor pipeline.
- **Risks & study notes:** Suspension behavior and “too much data” handling are subtle; header emission is intentionally deferred until first write to allow APP/COM insertion.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcarith.c`
- **Purpose:** Arithmetic entropy encoder implementation for sequential and progressive JPEG.
- **Important symbols/config:** `arith_entropy_encoder`, `arith_encode()`, `finish_pass()`, restart logic, `DC_STAT_BINS`/`AC_STAT_BINS`, `fixed_bin`.
- **Dependencies:** Uses `jpeg_aritab` table, restart markers, scan parameters (`Ss/Se/Ah/Al`), memory manager for per-image stats bins.
- **Integration role:** Selected when `arith_code` is enabled; provides MCU encoders for DC/AC first/refine and baseline mode.
- **Risks & study notes:** Module explicitly does not support suspension; output-byte carry/zero-stuffing (“Pacman” termination) is correctness-critical and high-risk for regressions.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jccoefct.c`
- **Purpose:** Lossy coefficient buffer controller between FDCT and entropy coding.
- **Important symbols/config:** `my_coef_controller`, pass modes (`JBUF_PASS_THRU`, `JBUF_SAVE_AND_PASS`, `JBUF_CRANK_DEST`), `MCU_buffer`, `whole_image`.
- **Dependencies:** FDCT module, entropy encoder, virtual block array memory APIs, scan/component sampling factors.
- **Integration role:** Orchestrates per-iMCU DCT/quantization output, dummy block padding, and multi-pass buffered re-emission.
- **Risks & study notes:** Suspension can trigger MCU re-DCT work; edge padding (right/bottom dummy blocks with DC carry) affects compressed size and must remain deterministic.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jccolext.c`
- **Purpose:** Inline color conversion kernels shared through macro-based inclusion.
- **Important symbols/config:** `rgb_ycc_convert_internal`, `rgb_gray_convert_internal`, `rgb_rgb_convert_internal`, macro-driven `RGB_*` layout.
- **Dependencies:** Included from `jccolor.c`; uses precomputed `rgb_ycc_tab` and colorspace mapping macros.
- **Integration role:** Supplies fast per-row converters for many extended RGB pixel layouts.
- **Risks & study notes:** Compile-time macro correctness is essential; wrong `RGB_*` mapping silently corrupts channel order.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jccolor.c`
- **Purpose:** Input colorspace conversion module selection and implementations.
- **Important symbols/config:** `my_color_converter`, `rgb_ycc_start()`, `rgb_ycc_tab`, `RANGE_LIMIT`, dispatch by `in_color_space`/`jpeg_color_space`, SIMD gates (`jsimd_can_*`).
- **Dependencies:** `jsimd.h`, extended RGB lookup arrays/macros, precision/lossless constraints.
- **Integration role:** Chooses conversion/no-conversion path before downsampling and main compression.
- **Risks & study notes:** Lossless mode forbids lossy color transforms; table-driven math avoids range-limit in hot loops, so coefficient/table constants are sensitive.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcdctmgr.c`
- **Purpose:** Forward DCT manager: DCT selection, sample conversion, quantization setup.
- **Important symbols/config:** `my_fdct_controller`, `compute_reciprocal()`, `quantize()`, `forward_DCT()`, `JDCT_ISLOW/IFAST/FLOAT`, SIMD feature checks.
- **Dependencies:** Quant tables, DCT backends (`_jpeg_fdct_*`/SIMD), precision-specific build flags.
- **Integration role:** Central lossy transform+quantization stage feeding coefficient controller.
- **Risks & study notes:** Reciprocal quantization math is performance-critical and numerically delicate; fallback from SIMD quantize based on reciprocal constraints is easy to overlook.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcdiffct.c`
- **Purpose:** Lossless difference buffer controller between prediction/differencing and entropy coding.
- **Important symbols/config:** `my_diff_controller`, `diff_buf`, `cur_row`/`prev_row`, pass modes mirroring lossy path, `encode_mcus` flow.
- **Dependencies:** `jlossls.h` lossless compressor object (`scaler_scale`, `predict_difference`), virtual sample arrays.
- **Integration role:** Handles per-iMCU scaling/prediction/differencing and optional full-image buffering for multi-pass/optimization.
- **Risks & study notes:** Restart/suspension interactions are subtle; dummy bottom/right difference rows are zero-filled for compression efficiency and must remain consistent.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jchuff.c`
- **Purpose:** Lossy Huffman entropy encoder, including optional table optimization pass.
- **Important symbols/config:** `huff_entropy_encoder`, `savable_state`, bit-buffer macros (`PUT_BITS`, `FLUSH`), `encode_mcu_huff()`, `jpeg_make_c_derived_tbl()`, `jpeg_gen_optimal_table()`.
- **Dependencies:** Huffman tables, destination manager for suspension-aware output, SIMD encoder hooks, `jpeg_nbits.h`.
- **Integration role:** Default entropy backend for sequential/progressive Huffman-compressed scans.
- **Risks & study notes:** Suspension rollback correctness depends on local `working_state`; bit-stuffing and restart emission are high-risk bug zones. Optimization path mutates frequency tables in-place.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jchuff.h`
- **Purpose:** Shared Huffman encoder declarations/types for sequential and progressive encoders.
- **Important symbols/config:** `UJCOEF`, `c_derived_tbl`, declarations for `jpeg_make_c_derived_tbl()` and `jpeg_gen_optimal_table()`.
- **Dependencies:** Consumed by `jchuff.c`, `jcphuff.c`, `jclhuff.c`.
- **Integration role:** Common contract for derived Huffman coding tables and optimizer helpers.
- **Risks & study notes:** `UJCOEF` choice guards overflow edge case on malformed 12-bit data; downstream code assumes this exact width/semantics.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcicc.c`
- **Purpose:** Writes ICC profile data into APP2 marker sequence.
- **Important symbols/config:** `jpeg_write_icc_profile()`, `ICC_MARKER`, `ICC_OVERHEAD_LEN`, `MAX_DATA_BYTES_IN_MARKER`, sequence numbering.
- **Dependencies:** Marker byte APIs (`jpeg_write_m_header`, `jpeg_write_m_byte`), compressor state machine.
- **Integration role:** Metadata writer used between `jpeg_start_compress()` and first scanline write.
- **Risks & study notes:** Must obey call timing/state; profile split/reassembly relies on correct count/order bytes per ICC spec.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcinit.c`
- **Purpose:** Master compressor module wiring/initialization.
- **Important symbols/config:** `jinit_compress_master()`, precision-branch dispatch (`8/12/16`), lossless vs lossy paths, `arith_code`, `progressive_mode`.
- **Dependencies:** Nearly all compressor modules: color conversion, prep/downsample, DCT/lossless core, entropy, coef/diff/main controllers, marker writer.
- **Integration role:** Top-level composition root that selects pipeline and realizes virtual arrays before writing SOI.
- **Risks & study notes:** Configuration matrix is large; compile-time feature guards can error at runtime (`JERR_NOT_COMPILED`, `JERR_ARITH_NOTIMPL`) depending on options.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jclhuff.c`
- **Purpose:** Lossless Huffman entropy encoder (`encode_mcus`) and optional optimization pass.
- **Important symbols/config:** `lhuff_entropy_encoder`, `start_pass_lhuff()`, `encode_mcus_huff()`, per-sample input pointer precomputation, `MAX_DIFF_BITS`.
- **Dependencies:** Lossless differencing buffers (`JDIFFIMAGE`), shared Huffman helpers in `jchuff.h`, destination manager for suspension.
- **Integration role:** Entropy stage for lossless compression path when arithmetic is unavailable/disabled.
- **Risks & study notes:** 16-bit magnitude edge case (`32768`) handled specially; restart-state and suspension bookkeeping must stay consistent with MCU progress.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jclossls.c`
- **Purpose:** Lossless prediction, differencing, and point-transform scaling.
- **Important symbols/config:** Predictor macros (`PREDICTOR1..7`), `jpeg_difference_*`, `jpeg_difference_first_row`, `reset_predictor()`, `simple_downscale`/`noscale`.
- **Dependencies:** Uses lossless compressor subobject via `cinfo->fdct` (`jpeg_lossless_compressor`), restart interval semantics.
- **Integration role:** Produces residuals consumed by `jcdiffct`/`jclhuff` in lossless mode.
- **Risks & study notes:** Predictor switching at first row/restarts is delicate; restart interval must be multiple of `MCUs_per_row` or hard error.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcmainct.c`
- **Purpose:** Main compression buffer controller between preprocessing and coef/diff controllers.
- **Important symbols/config:** `my_main_controller`, `process_data_simple_main()`, strip-buffer allocation, `suspended` hack around input row counters.
- **Dependencies:** Preprocessor (`prep->_pre_process_data`), coefficient/difference controller (`coef->_compress_data`), lossless-vs-lossy data unit sizing.
- **Integration role:** Feeds complete iMCU-row rowgroups to downstream compressor stages.
- **Risks & study notes:** Suspension row-counter adjustment is easy to regress; full-buffer mode intentionally unsupported here.

### FILE: `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jcmarker.c`
- **Purpose:** Emits JPEG markers (SOI/SOF/SOS/DQT/DHT/DAC/DRI/EOI, APP0/APP14, COM/APPn writing helpers).
- **Important symbols/config:** `JPEG_MARKER` enum, `emit_*` helpers, `write_file_header/frame_header/scan_header/file_trailer/tables_only`, `last_restart_interval`.
- **Dependencies:** Quant/Huffman/arithmetic table state, component scan config, destination manager, compressor flags (`arith_code`, `progressive_mode`, `lossless`).
- **Integration role:** Serializes stream structure and metadata around compressed entropy-coded data.
- **Risks & study notes:** Marker emission assumes no suspension during marker writes; baseline/non-baseline SOF selection and table emission conditions are compatibility-critical.

