# Research: sources/desktop/qtbase/src/3rdparty/libjpeg/src/jsamplecomp.h

Source group: `group-014002-ed02cd129cd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jpeglib.h`
- **Purpose:** Primary public API/ABI contract for libjpeg/libjpeg-turbo (compress + decompress objects, tables, enums, function entry points, module interfaces).
- **Important symbols/config:** `jpeg_compress_struct`, `jpeg_decompress_struct`, `jpeg_component_info`, `J_COLOR_SPACE`, `J_DCT_METHOD`, `J_DITHER_MODE`, `jpeg_create_*` macros, marker/table constants, 8/12/16-bit scanline APIs, version-gated fields via `JPEG_LIB_VERSION`.
- **Dependencies:** Requires caller to include headers that define `FILE` and `size_t` first; includes `jconfig.h` + `jmorecfg.h`; pulls `jpegint.h`/`jerror.h` only with `JPEG_INTERNALS`.
- **Integration role:** Every codec module and external consumer anchors on these structs/function pointers; shared “object model” is built around manager subobjects (`mem`, `src/dest`, `entropy`, `idct/fdct`, etc.).
- **Risks:** ABI-sensitive layout (especially common leading fields), version-conditional struct members, precision-dependent pointer casts (`colormap`, `sample_range_limit`), and temptation to mutate “private” fields from applications.
- **Study notes:** Keep call-sequence discipline (`jpeg_read_header`/`jpeg_start_*`/`jpeg_finish_*`), and track which fields are input vs computed vs internal-only.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jquant1.c`
- **Purpose:** 1-pass quantizer for fast fixed-grid colormapped output, with optional ordered or Floyd-Steinberg dithering.
- **Important symbols/config:** `my_cquantizer`, `select_ncolors()`, `create_colormap()`, `create_colorindex()`, `quantize_*` variants, `_jinit_1pass_quantizer`; build-guarded by `QUANT_1PASS_SUPPORTED` and `BITS_IN_JSAMPLE != 16`.
- **Dependencies:** `jpeglib` internals (`cinfo->mem`, `cinfo->master`, error macros), `jsamplecomp.h` precision indirection, RGB component-order helpers (`rgb_red/green/blue`).
- **Integration role:** Installs function pointers in `jpeg_color_quantizer` (`start_pass`, `_color_quantize`, etc.) and serves decompressor quantized-color mode.
- **Risks:** Hard cap `MAX_Q_COMPS=4`; lossless mode rejected; ordered dither assumes equal spacing and relies on padded lookup indexing; changing dither mode later can trigger extra allocations beyond earlier memory planning.
- **Study notes:** Fast-paths for 3 components are important; FS implementation uses serpentine scan and per-component propagated error arrays.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jquant2.c`
- **Purpose:** 2-pass quantizer: pass 1 builds histogram and selects adaptive palette (median-cut style), pass 2 maps pixels (optional FS dithering).
- **Important symbols/config:** histogram precision macros (`HIST_C*_*`), `box` struct, `update_box()`, `median_cut()`, `compute_color()`, inverse-cmap cache (`fill_inverse_cmap()`, `find_nearby_colors()`, `find_best_colors()`), `_jinit_2pass_quantizer`.
- **Dependencies:** `jpeglib` memory/error framework, `jsamplecomp.h`, RGB order tables and sample-range tables.
- **Integration role:** Alternative quantizer backend for decompression when better palette quality is needed; also supports external colormap remapping in pass 2.
- **Risks:** Restricted to 3-component non-`RGB565`, non-lossless path; histogram cell overflow is clamped (approximation); ordered dithering unsupported (silently coerced to FS); stack/work-array sizing tied to compile-time constants.
- **Study notes:** Performance comes from subbox-local inverse-map filling and candidate pruning, not full brute-force nearest-color for every pixel.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jsamplecomp.h`
- **Purpose:** Precision-compatibility macro layer mapping `_`-prefixed tokens to 8/12/16-bit types, functions, methods, and field names.
- **Important symbols/config:** `_JSAMPLE`, `_JSAMPROW`, `_jpeg_read_scanlines`, `_color_quantize`, `_jinit_*` aliases, DCT/IDCT symbol remaps; switched by `BITS_IN_JSAMPLE` plus lossless feature macros.
- **Dependencies:** `jmorecfg.h`, `jpeglib.h`, `jpegint.h` symbol universe.
- **Integration role:** Lets single source files compile into multiple precision variants without duplicating logic.
- **Risks:** Macro indirection can obscure call graphs and debug traces; wrong compile-time precision/feature flags can bind to missing or unintended symbols.
- **Study notes:** When reading `_`-prefixed code, resolve through this header first to know real function/type targets.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jsimd.h`
- **Purpose:** Public internal declarations for SIMD-accelerated color conversion, sampling, up/downsampling, and Huffman prep/encode helpers.
- **Important symbols/config:** `jsimd_can_*` capability probes and corresponding `jsimd_*` implementations; enabled under `WITH_SIMD`.
- **Dependencies:** `jchuff.h` for entropy-table shared types, plus core `jpeglib` structs/types.
- **Integration role:** Runtime dispatch layer: codec modules query `jsimd_can_*()` then call accelerated routines when supported.
- **Risks:** Capability checks must stay paired with calls; platform/ISA-specific objects must match these signatures.
- **Study notes:** Function groups follow pipeline stages (color convert, sample rate conversion, entropy helpers), useful for tracing acceleration coverage.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jsimddct.h`
- **Purpose:** SIMD DCT/IDCT/quantization/conversion function declarations.
- **Important symbols/config:** `jsimd_can_fdct_*`, `jsimd_can_idct_*`, `jsimd_convsamp*`, `jsimd_quantize*`, scaled-IDCT entry points (`2x2`, `4x4`, `6x6`, `12x12`).
- **Dependencies:** DCT data types (`DCTELEM`, `FAST_FLOAT`, `JCOEFPTR`) and JPEG core structs.
- **Integration role:** Backend acceleration interface for forward DCT, inverse DCT, and quantization modules.
- **Risks:** Must respect per-method availability probes; mixing float/int paths incorrectly can break precision/behavior.
- **Study notes:** Separation between capability predicates and concrete kernels mirrors dispatch logic in DCT modules.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jstdhuff.c`
- **Purpose:** Installs baseline default Huffman tables when absent.
- **Important symbols/config:** `add_huff_table()`, `std_huff_tables()`, static luminance/chrominance DC/AC `bits[]` + `val[]` tables.
- **Dependencies:** `jpeg_alloc_huff_table`, `ERREXIT`, common struct polymorphism via `cinfo->is_decompressor`.
- **Integration role:** Used by setup/default paths so compressor/decompressor have standard tables without app-supplied ones.
- **Risks:** Commented constraint: these defaults are for **8-bit precision**; validation here checks symbol count bounds only (full checks occur later).
- **Study notes:** On decompressor side, existing tables are preserved (no overwrite if table pointer already set).

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jutils.c`
- **Purpose:** Shared utility data/functions (ordering table, rounding helpers, row/block copy, zeroing).
- **Important symbols/config:** `jpeg_natural_order[DCTSIZE2+16]` safety-padded table, `jdiv_round_up()`, `jround_up()`, `_jcopy_sample_rows()`, `jcopy_block_row()`, `jzero_far()`.
- **Dependencies:** precision guards via `BITS_IN_JSAMPLE` and lossless feature macros; uses standard `memcpy/memset`.
- **Integration role:** Low-level helpers consumed by multiple codec stages; natural-order table is critical in entropy decode indexing.
- **Risks:** Extra `63` entries intentionally mask out-of-range AC runs into last coefficient (prevents wild write but can hide corruption symptoms); function availability varies by precision build.
- **Study notes:** `_jcopy_sample_rows` is the precision-agnostic sample copy primitive mediated through `jsamplecomp.h`.

### `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jversion.h`
- **Purpose:** Compile-time version/copyright identity strings.
- **Important symbols/config:** `JVERSION` selected by `JPEG_LIB_VERSION` (6b/7/8d compatibility labels), `JCOPYRIGHT1`, `JCOPYRIGHT2`, `JCOPYRIGHT_SHORT`.
- **Dependencies:** `JPEG_LIB_VERSION` configuration from build headers.
- **Integration role:** Exposed by tools/banners/APIs that report library identity and legal attribution.
- **Risks:** `JVERSION` reflects IJG API compatibility line, not necessarily the full libjpeg-turbo release semantics by itself.
- **Study notes:** Copyright text is split across macros likely for readability/compiler string handling; both parts form full attribution.

