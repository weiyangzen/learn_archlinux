# Research: sources/gaming/wine/libs/jpeg/jdpostct.c

Source group: `group-020141-fd76cedf3109`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/jpeg/jdmarker.c`
- **Purpose**: JPEG marker parser for decompression input stream; validates SOI/SOF/SOS/tables/restart markers, handles APPn/COM policies, and supports **suspending input sources**.
- **Key symbols / state**:
  - `JPEG_MARKER` enum: marker byte codes (`M_SOF*`, `M_SOS`, `M_DHT`, `M_DQT`, `M_APP*`, etc.).
  - `my_marker_reader`: extends `jpeg_marker_reader` with overridable APP/COM processors, save limits, and partial-read state (`cur_marker`, `bytes_read`).
  - Input macros: `INPUT_VARS`, `INPUT_BYTE`, `INPUT_2BYTES`, `INPUT_SYNC`, `MAKE_BYTE_AVAIL` implement restart-safe buffered reads.
  - Main dispatch: `read_markers()`, `read_restart_marker()`, `jpeg_resync_to_restart()`.
- **Important behavior/configuration**:
  - Compile gates: `D_ARITH_CODING_SUPPORTED`, `SAVE_MARKERS_SUPPORTED`.
  - APP0/APP14 special parsing (`examine_app0`, `examine_app14`) sets JFIF/Adobe metadata.
  - `jpeg_save_markers()` controls marker retention size and parser routing; `jpeg_set_marker_processor()` installs custom APP/COM handlers.
- **Dependencies**:
  - Uses source manager callbacks: `fill_input_buffer`, `skip_input_data`, `resync_to_restart`.
  - Uses memory manager (`alloc_small`, `alloc_large`) and error/trace macros from `jerror.h`.
  - Feeds fields in `j_decompress_ptr` consumed by input controller, entropy decoders, color pipeline.
- **Integration role**:
  - Front door for stream structure correctness; sets decompressor mode flags (`progressive_mode`, `arith_code`, sampling/component maps, restart interval).
  - Establishes per-scan metadata before entropy decoding starts.
- **Risks / edge cases**:
  - Complex suspension semantics: partial marker reads must preserve exact restart points.
  - APP/COM save path can grow memory usage if limits are high.
  - Nonstandard files handled with warnings/fallbacks (duplicate component IDs, extraneous bytes), but some markers remain hard-fail.
- **Study notes**:
  - Trace flow: `first_marker`/`next_marker` → `read_markers` switch → per-marker parser.
  - Compare restart recovery policy in `jpeg_resync_to_restart()` with source-manager custom resync implementations.

---

### `sources/gaming/wine/libs/jpeg/jdmaster.c`
- **Purpose**: Decompressor master controller; selects modules, computes output geometry/scaling, and orchestrates pass sequencing.
- **Key symbols / state**:
  - `my_decomp_master`: pass counter, merged-upsample flag, saved 1-pass/2-pass quantizer instances.
  - `use_merged_upsample()`: strict capability gate for `jdmerge.c`.
  - `jpeg_calc_output_dimensions()`: computes DCT scaling, downsampled dimensions, output component counts, recommended output buffer height.
  - Pass control: `prepare_for_output_pass()`, `finish_output_pass()`.
- **Important behavior/configuration**:
  - Compile gates: `UPSAMPLE_MERGING_SUPPORTED`, `IDCT_SCALING_SUPPORTED`, `QUANT_1PASS_SUPPORTED`, `QUANT_2PASS_SUPPORTED`, `D_MULTISCAN_FILES_SUPPORTED`.
  - Enforces precision match (`JPEG_DATA_PRECISION`) and width overflow checks.
  - Quantization mode negotiation depends on `quantize_colors`, `buffered_image`, `colormap`, `two_pass_quantize`.
- **Dependencies**:
  - Initializes and wires modules: color deconverter / merged upsampler, upsampler, post controller, inverse DCT, entropy decoder, coef/main controllers.
  - Uses memory manager to realize virtual arrays; starts input controller pass.
- **Integration role**:
  - Central “planner” between header parse and actual decode/output passes.
  - Maintains pass accounting/progress monitor metadata for multiscan and buffered-image workflows.
- **Risks / edge cases**:
  - Capability mismatch risk if `use_merged_upsample()` and `jdmerge.c` assumptions diverge.
  - Runtime mode switches (especially quantization/buffered image) are tightly constrained; invalid transitions hard-fail (`JERR_MODE_CHANGE`).
- **Study notes**:
  - Read alongside `jdmerge.c`, `jdpostct.c`, `jdapistd.c`, and input controller to understand pass lifecycle end-to-end.

---

### `sources/gaming/wine/libs/jpeg/jdmerge.c`
- **Purpose**: Fast-path merged upsampling + YCC→RGB conversion for common sampling ratios (2h1v / 2h2v).
- **Key symbols / state**:
  - `my_upsampler`: upsample method pointer, YCC conversion tables (`Cr_r_tab`, `Cb_b_tab`, `Cr_g_tab`, `Cb_g_tab`), spare-row handling, row counters.
  - Conversion table builders: `build_ycc_rgb_table()`, `build_bg_ycc_rgb_table()`.
  - Row-group processors: `h2v1_merged_upsample()`, `h2v2_merged_upsample()`.
  - Control wrappers: `merged_1v_upsample()`, `merged_2v_upsample()`.
- **Important behavior/configuration**:
  - Enabled only with `UPSAMPLE_MERGING_SUPPORTED`; compile check requires `RANGE_BITS >= 2`.
  - Assumes prevalidated conditions from `jdmaster.c` (no local safety rechecks).
  - Handles odd output widths explicitly; 2v mode uses spare row when caller provides 1-row buffer.
- **Dependencies**:
  - Relies on `sample_range_limit` table from master setup.
  - Uses upsample interface (`jpeg_upsampler`) and memory allocator.
- **Integration role**:
  - Replaces separate `jdsample.c` + color conversion path when eligible for performance.
  - Connected by `jinit_merged_upsampler()` during master selection.
- **Risks / edge cases**:
  - Tight assumptions on colorspace/sampling/scaling; wrong gate conditions can produce incorrect output.
  - Numeric behavior depends on fixed-point table constants and shift macros.
- **Study notes**:
  - Compare output equivalence and performance tradeoff vs non-merged pipeline (`jdsample.c` + `jdcolor.c`).

---

### `sources/gaming/wine/libs/jpeg/jdpostct.c`
- **Purpose**: Postprocessing controller between upsample/color-convert stage and quantizer; manages strip/full-image buffering for 1-pass vs 2-pass quantization.
- **Key symbols / state**:
  - `my_post_controller`: `whole_image` virtual array, strip `buffer`, `strip_height`, `starting_row`, `next_row`.
  - Pass entry: `start_pass_dpost(pass_mode)`.
  - Processing routines: `post_process_1pass`, `post_process_prepass`, `post_process_2pass`.
- **Important behavior/configuration**:
  - Pass modes: `JBUF_PASS_THRU`, `JBUF_SAVE_AND_PASS`, `JBUF_CRANK_DEST`.
  - `QUANT_2PASS_SUPPORTED` guards two-pass paths and full-image virtual storage.
  - In non-quantized mode, bypasses itself by delegating directly to upsampler.
- **Dependencies**:
  - Uses upsampler callbacks and quantizer callbacks.
  - Uses memory manager (`alloc_sarray`, `request_virt_sarray`, `access_virt_sarray`).
- **Integration role**:
  - Buffering “glue” that enables histogram-building prepass and final mapped output pass.
  - Initialized by master controller via `jinit_d_post_controller(cinfo, enable_2pass_quant)`.
- **Risks / edge cases**:
  - Correct row/strip bookkeeping is critical; off-by-one errors would corrupt pass output.
  - Two-pass mode depends on virtual array availability and correct pass sequencing from master.
- **Study notes**:
  - Follow `prepare_for_output_pass()` in `jdmaster.c` to see when each `post_process_*` mode is active.

---

### `sources/gaming/wine/libs/jpeg/jdsample.c`
- **Purpose**: General upsampling module for decompression when merged fast-path is not used.
- **Key symbols / state**:
  - `my_upsampler`: per-component temp buffers, per-component upsample method table, rowgroup heights, expansion factors, output row counters.
  - Controller: `sep_upsample()`.
  - Per-component methods: `fullsize_upsample`, `int_upsample`, `h2v1_upsample`, `h2v2_upsample`.
- **Important behavior/configuration**:
  - Rejects `CCIR601_sampling` (`JERR_CCIR601_NOTIMPL`).
  - Method selection based on component sampling ratios after IDCT scaling.
  - Falls back to generic integral expansion for uncommon integer ratios; fractional ratios hard-fail.
- **Dependencies**:
  - Requires color converter (`cconvert->color_convert`) since upsampling and conversion are separate here.
  - Uses memory allocator for per-component upsample buffers.
- **Integration role**:
  - Default decompression upsample stage in non-merged pipelines.
  - Drives rowgroup consumption semantics used by downstream postprocessor.
- **Risks / edge cases**:
  - Box-filter replication quality is simple and may show artifacts for aggressive subsampling.
  - Correctness depends on rowgroup math incorporating DCT scaling factors.
- **Study notes**:
  - Contrast with `jdmerge.c`: same functional area, different pipeline split and performance profile.

---

### `sources/gaming/wine/libs/jpeg/jerror.c`
- **Purpose**: Default runtime error/trace/warning implementation and message-table definition for IJG JPEG library.
- **Key symbols / state**:
  - `jpeg_std_message_table[]` generated by re-including `jerror.h` with `JMESSAGE`.
  - Core handlers: `error_exit`, `output_message`, `emit_message`, `format_message`, `reset_error_mgr`.
  - Initializer: `jpeg_std_error()`.
- **Important behavior/configuration**:
  - `error_exit` is non-returning: prints message, destroys JPEG object, calls `exit(EXIT_FAILURE)`.
  - Optional Windows behavior via `USE_WINDOWS_MESSAGEBOX`.
  - Warning policy: only first warning shown unless `trace_level >= 3`.
- **Dependencies**:
  - Depends on `jerror.h` message codes/macros and `jversion.h` strings.
  - Used by both compression and decompression paths.
- **Integration role**:
  - Global diagnostics contract for all `ERREXIT/WARNMS/TRACEMS` macro calls throughout library.
  - Applications commonly override function pointers in returned `jpeg_error_mgr`.
- **Risks / edge cases**:
  - Default hard-exit behavior unsuitable for embedded/library-hosted apps unless overridden.
  - `format_message` uses `sprintf`; assumes `JMSG_LENGTH_MAX` buffer is sufficient per message templates.
- **Study notes**:
  - For host integration, first customization point is replacing `error_exit` with `longjmp` strategy.

---

### `sources/gaming/wine/libs/jpeg/jerror.h`
- **Purpose**: Defines JPEG message/error enum codes, message strings, and helper macros for fatal/nonfatal/trace reporting.
- **Key symbols / configuration**:
  - `J_MESSAGE_CODE` enum generated through `JMESSAGE(...)` macro expansion.
  - Message catalog includes `JERR_*`, `JWRN_*`, `JTRC_*`, plus version/copyright entries.
  - Reporting macros: `ERREXIT*`, `WARNMS*`, `TRACEMS*`, `ERREXITS`, `TRACEMSS`, `MAKESTMT`.
- **Dependencies**:
  - Consumed by `jerror.c` for table generation and by all modules for diagnostics.
  - Relies on fields in `jpeg_error_mgr` (`msg_code`, `msg_parm`, handler function pointers).
- **Integration role**:
  - Shared ABI-like contract for error signaling across JPEG subsystems.
  - Supports addon message ranges via `first_addon_message` / `last_addon_message`.
- **Risks / edge cases**:
  - Changing enum order/strings affects diagnostics compatibility.
  - String-parameter macros use `strncpy` with fixed limit; callers must respect expected usage.
- **Study notes**:
  - The dual-include `JMESSAGE` pattern is central: one header defines both enum and message text table source.

---

### `sources/gaming/wine/libs/jpeg/jfdctflt.c`
- **Purpose**: Floating-point forward DCT (8x8) for JPEG compression path, based on AA&N scaled algorithm.
- **Key symbols / configuration**:
  - Compile gate: `DCT_FLOAT_SUPPORTED`; compile-time constraint `DCTSIZE == 8`.
  - Entry point: `jpeg_fdct_float(FAST_FLOAT *data, JSAMPARRAY sample_data, JDIMENSION start_col)`.
  - Uses two-pass 1D-on-rows then 1D-on-columns transform with AA&N constants.
- **Dependencies**:
  - Uses `jdct.h` internals, `GETJSAMPLE`, `CENTERJSAMPLE`.
  - Called by forward-DCT selection logic in compressor modules.
- **Integration role**:
  - High-accuracy DCT option feeding quantization stage in compression.
- **Risks / edge cases**:
  - Floating-point roundoff can vary across architectures/compilers; bit-exact output not guaranteed.
- **Study notes**:
  - Compare with integer variants (`jfdctfst.c`, `jfdctint.c`) for speed/accuracy tradeoffs.

---

### `sources/gaming/wine/libs/jpeg/jfdctfst.c`
- **Purpose**: Fast integer forward DCT (8x8) for compression; optimized AA&N variant with reduced precision.
- **Key symbols / configuration**:
  - Compile gate: `DCT_IFAST_SUPPORTED`; `DCTSIZE == 8` requirement.
  - Entry point: `jpeg_fdct_ifast(DCTELEM *data, JSAMPARRAY sample_data, JDIMENSION start_col)`.
  - Constants/macros: `CONST_BITS=8`, `FIX_*`, `MULTIPLY`, optional `USE_ACCURATE_ROUNDING` affecting `DESCALE`.
- **Dependencies**:
  - Uses `jdct.h` types/macros and sample access helpers.
  - Integrated into compressor’s DCT method selection.
- **Integration role**:
  - Performance-oriented DCT path, especially relevant on integer/older hardware.
- **Risks / edge cases**:
  - Deliberate precision compromises; quality loss is more visible at high-quality (small quant table values).
  - Rounding-mode compile option changes output characteristics.
- **Study notes**:
  - Useful to map where compressor chooses `ifast` vs `float`/`islow` and how quantization scaling compensates.

