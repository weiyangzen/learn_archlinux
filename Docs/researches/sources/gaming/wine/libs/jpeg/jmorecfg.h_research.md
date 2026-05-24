# Research: sources/gaming/wine/libs/jpeg/jmorecfg.h

Source group: `group-020144-c461c1e99f05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/jpeg/jmorecfg.h`
- **Purpose**: Low-level compile-time configuration and platform abstraction layer for libjpeg types, precision, feature toggles, linkage macros, and internal capability switches.
- **Important symbols/config**:
  - Precision/type core: `JPEG_DATA_PRECISION`, `BITS_IN_JSAMPLE`, `JSAMPLE`, `MAXJSAMPLE`, `CENTERJSAMPLE`, `JCOEF`, `JOCTET`, `JDIMENSION`.
  - ABI/helper macros: `METHODDEF`, `LOCAL`, `GLOBAL`, `EXTERN`, `JMETHOD`, `FAR`, `INLINE`, `MULTIPLIER`, `FAST_FLOAT`.
  - Limits/features: `MAX_COMPONENTS`, `JPEG_MAX_DIMENSION`.
  - Internal feature flags under `JPEG_INTERNAL_OPTIONS`: DCT variants, arithmetic/Huffman/progressive support, quantization/upsampling options.
  - RGB layout knobs: `RGB_RED/GREEN/BLUE`, `RGB_PIXELSIZE`, optional custom order.
- **Dependencies**: Relies on `jconfig.h` macros (`HAVE_UNSIGNED_CHAR`, `HAVE_PROTOTYPES`, `NEED_FAR_POINTERS`, etc.) and is included by `jpeglib.h` for all users.
- **Integration role**: Central contract that many modules compile against; directly shapes numeric ranges, memory footprint, and algorithm availability.
- **Risks**:
  - Changing `BITS_IN_JSAMPLE` or component/layout macros can silently break assumptions across quantizers, tables, and external callers.
  - Disabling entropy optimization with >8-bit precision is explicitly warned as dangerous.
  - Custom RGB pixel size/order can break sample apps and quantizers.
- **Study notes**: Treat as ABI/config boundary; audit any downstream module that assumes 8-bit samples or 3-channel RGB before changing knobs.

### `sources/gaming/wine/libs/jpeg/jpegint.h`
- **Purpose**: Internal-only interface between libjpeg modules (compress/decompress pipeline objects, state machine constants, utility macros, init entry points).
- **Important symbols/config**:
  - Global states: `CSTATE_*`, `DSTATE_*` lifecycle constants.
  - Buffer mode enum: `J_BUF_MODE`.
  - Internal module vtables/structs: `jpeg_comp_master`, `jpeg_c_main_controller`, `jpeg_d_coef_controller`, `jpeg_marker_reader`, `jpeg_inverse_dct`, etc.
  - Arithmetic helpers: `RIGHT_SHIFT`, `DESCALE`, `RANGE_BITS`.
  - Memory helpers: `FMEMZERO` and `jzero_far` fallback.
  - Init API: `jinit_*` declarations for all stages.
- **Dependencies**: Builds on public types/macros from `jpeglib.h`/`jmorecfg.h`; linked with module implementations (`jd*`, `jc*`, `jutils.c`, `jaricom.c`).
- **Integration role**: Defines the plugin-like architecture for pipeline stages and the call-order state model used by API-level code (`jdapi.c` note).
- **Risks**:
  - State constant ordering is dependency-sensitive.
  - Right-shift behavior depends on compiler semantics; wrong `RIGHT_SHIFT_IS_UNSIGNED` setting can cause math errors.
  - `MAX_COMPONENTS`-sized function tables can overflow if config and usage diverge.
- **Study notes**: Good map of module boundaries and where dispatch happens via function pointers.

### `sources/gaming/wine/libs/jpeg/jpeglib.h`
- **Purpose**: Public API and core data model for libjpeg 10.0; defines user-visible structs, enums, constants, and function declarations.
- **Important symbols/config**:
  - Versioning: `JPEG_LIB_VERSION` = 100, major/minor 10.0.
  - Core structs: `jpeg_compress_struct`, `jpeg_decompress_struct`, `jpeg_error_mgr`, `jpeg_memory_mgr`, source/destination managers.
  - Data tables/types: `JQUANT_TBL`, `JHUFF_TBL`, `jpeg_component_info`, `jpeg_scan_info`, marker list type.
  - API entrypoints: create/destroy, start/read/write/finish paths, marker hooks, coefficient transcoding, abort/reset helpers.
  - Modes/options: colorspace enums, dithering enums, DCT method enums, buffered-image flow.
- **Dependencies**: Includes `jconfig.h` and `jmorecfg.h`; optionally includes `jpegint.h`/`jerror.h` when `JPEG_INTERNALS` is set.
- **Integration role**: Single authoritative boundary between applications and internal codec pipeline.
- **Risks**:
  - Struct layout/version mismatch is guarded via `jpeg_create_*` macros; direct misuse is high-risk ABI breakage.
  - Many fields are mutable only at specific lifecycle stages; wrong call sequencing triggers errors.
  - Compile-time macros (`D_MAX_BLOCKS_IN_MCU`, `INCOMPLETE_TYPES_BROKEN`) can alter compatibility.
- **Study notes**: Read with `jpegint.h` to understand which fields are app-owned vs internal-only.

### `sources/gaming/wine/libs/jpeg/jquant1.c`
- **Purpose**: 1-pass quantizer: fast fixed-grid palette generation + mapping, with optional ordered or Floyd–Steinberg dithering.
- **Important symbols/config**:
  - Private state: `my_cquantizer` (`sv_colormap`, `colorindex`, `Ncolors`, `odither`, `fserrors`).
  - Palette policy: `select_ncolors`, `output_value`, `largest_input_value`, `create_colormap`.
  - Fast mapping paths: `color_quantize3` and `quantize3_ord_dither`.
  - Dither support: `base_dither_matrix`, `make_odither_array`, `quantize_fs_dither`.
  - Entry point: `jinit_1pass_quantizer`.
- **Dependencies**: Requires `QUANT_1PASS_SUPPORTED`; uses memory manager callbacks and macros from `jpeglib.h`/`jpegint.h` (`FMEMZERO`, `RIGHT_SHIFT`, `GETJSAMPLE`).
- **Integration role**: Implements `jpeg_color_quantizer` vtable for decompression output stage when 1-pass quantization is selected.
- **Risks**:
  - Hard cap `MAX_Q_COMPS` = 4.
  - Colormap index must fit `JSAMPLE`; constrained by `MAXJSAMPLE+1`.
  - Ordered-dither path requires padded `colorindex`; mode switches recreate tables and can increase memory.
- **Study notes**: The orthogonal palette + pre-multiplied `colorindex` design is the key speed trick.

### `sources/gaming/wine/libs/jpeg/jquant2.c`
- **Purpose**: 2-pass quantizer using histogram + median-cut palette selection, then cached nearest-color mapping with optional F-S dithering.
- **Important symbols/config**:
  - Histogram precision and scaling: `HIST_C*_BITS`, `C*_SHIFT`, `R/G/B_SCALE`, `MAXNUMCOLORS`.
  - Core algorithms: `prescan_quantize`, `update_box`, `median_cut`, `compute_color`, `select_colors`.
  - Inverse colormap acceleration: `fill_inverse_cmap`, `find_nearby_colors`, `find_best_colors`.
  - Dither/error control: `pass2_fs_dither`, `init_error_limit`.
  - Entry point: `jinit_2pass_quantizer`.
- **Dependencies**: Requires `QUANT_2PASS_SUPPORTED`; assumes 3 output components (`JERR_NOTIMPL` otherwise); uses libjpeg memory/error APIs.
- **Integration role**: Higher-quality quantization path in decompression, supports internal palette generation and external colormap remap flow.
- **Risks**:
  - Strong RGB-centric assumptions (component scales/tie-break logic tied to RGB/BGR layouts).
  - Histogram cells use `UINT16`; overflow is intentionally clamped (quality tradeoff).
  - Ordered dithering unsupported; request is coerced to F-S.
- **Study notes**: Good reference implementation of constrained-memory nearest-color caching with locality pruning.

### `sources/gaming/wine/libs/jpeg/jutils.c`
- **Purpose**: Shared utility module with DCT order tables and basic arithmetic/memory-copy helpers for compress/decompress paths.
- **Important symbols/config**:
  - Natural-order tables: `jpeg_natural_order`, `jpeg_natural_order7..2` with +16 safety tail entries.
  - Math helpers: `jdiv_round_up`, `jround_up`.
  - Memory helpers: `jzero_far` (conditional), `jcopy_sample_rows`, `jcopy_block_row`.
- **Dependencies**: Uses config macros (`NEED_FAR_POINTERS`, `USE_FMEM`, `FMEMCOPY`) and exported via `jpegint.h`.
- **Integration role**: Utility backbone used by entropy/IDCT and buffer movement code; safety-tail tables protect decoder from corrupt run-length overrun writes.
- **Risks**:
  - Table correctness is critical; wrong mapping corrupts coefficient placement.
  - Legacy far-pointer branches are platform-specific and easy to neglect in testing.
- **Study notes**: The extra `63` entries are a defensive decoding design worth remembering.

### `sources/gaming/wine/libs/jpeg/jversion.h`
- **Purpose**: Build-time/version identity constants.
- **Important symbols/config**:
  - `JVERSION`: `"10  25-Jan-2026"`.
  - `JCOPYRIGHT`: 2026 copyright line.
- **Dependencies**: Consumed by version-reporting paths/documentation build surfaces.
- **Integration role**: Metadata only, but should align with `JPEG_LIB_VERSION` in `jpeglib.h`.
- **Risks**: Divergence between textual version and numeric API version can confuse diagnostics/package validation.
- **Study notes**: For release audits, verify this header and `jpeglib.h` version macros move together.

