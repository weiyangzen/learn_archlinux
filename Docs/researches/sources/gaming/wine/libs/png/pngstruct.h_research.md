# Research: sources/gaming/wine/libs/png/pngstruct.h

Source group: `group-020185-d9883dc9d92a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/png/pngrutil.c`

- **Purpose**: Core PNG read-side engine. Parses signature/chunks, validates ordering/length/CRC, decompresses chunk payloads (IDAT/text/ICC), manages row buffers, deinterlacing, and unfiltering.
- **Important symbols/config**:
  - Chunk pipeline: `png_read_chunk_header`, `png_handle_chunk`, `read_chunks[]`, `png_handle_unknown`.
  - Integrity: `check_chunk_name`, `png_crc_read`, `png_crc_finish_critical`, CRC flag logic in `png_crc_error`.
  - Zlib ownership/lifecycle: `png_inflate_claim`, `png_inflate`, `png_decompress_chunk`, `png_read_IDAT_data`, `png_read_finish_IDAT`.
  - Row processing: `png_combine_row`, `png_do_read_interlace`, `png_read_filter_row_*`, `png_init_filter_functions`.
  - Compile-time matrix is extensive (`PNG_READ_*`, `PNG_SEQUENTIAL_READ_SUPPORTED`, `ZLIB_VERNUM`, `PNG_FILTER_OPTIMIZATIONS`).
- **Dependencies**: Heavy use of `png_struct` internals from `pngstruct.h`; calls many `png_set_*` storage APIs (from `pngset.c`); depends on zlib inflate APIs and libpng alloc/error helpers.
- **Integration role**: This is the read-path coordinator that turns raw stream bytes into validated `png_info` metadata plus decoded scanlines, while maintaining parser state (`mode`, `chunks`, `zowner`, pass/row counters).
- **Risks**:
  - Very high complexity + many `#ifdef` paths; behavior can diverge significantly per build.
  - Several TODO-marked areas (chunk precedence, duplicated logic, naming confusion) indicate known technical debt.
  - Security-sensitive surface (chunk lengths, decompression, unknown chunk storage) is guarded by checks, but correctness depends on many interacting limits/flags.
  - Historical compatibility behavior (CRC policy flags, out-of-place chunk handling) is non-intuitive and easy to misuse.
- **Study notes**:
  - Read in order: signature/header -> `png_handle_chunk` table dispatch -> IDAT stream functions -> row filter/interlace functions.
  - Track state transitions in `png_ptr->mode/flags/zowner/chunks` to understand control flow.

---

### FILE: `sources/gaming/wine/libs/png/pngset.c`

- **Purpose**: Central metadata setter layer for `png_info` (and selected `png_struct`) used by both reader chunk handlers and writer-facing APIs.
- **Important symbols/config**:
  - Foundational setters: `png_set_IHDR`, `png_set_PLTE`, `png_set_tRNS`, `png_set_text_2`.
  - Color/HDR metadata: `png_set_cHRM*`, `png_set_gAMA*`, `png_set_sRGB*`, `png_set_cICP`, `png_set_mDCV*`, `png_set_cLLI*`.
  - Ancillary payload storage: `png_set_iCCP`, `png_set_eXIf_1`, `png_set_sPLT`, `png_set_unknown_chunks`.
  - Policy/config APIs: `png_set_keep_unknown_chunks`, `png_set_user_limits`, `png_set_chunk_*_max`, `png_set_benign_errors`.
- **Dependencies**: Consumes validators/converters from private layer (`png_check_IHDR`, `png_fixed*`, `png_realloc_array`, `png_chunk_report`), and updates fields defined in `pngstruct.h`/`pnginfo`.
- **Integration role**: Data contract boundary between parser/transform code and persistent metadata; enforces many value/range checks before marking `info_ptr->valid` bits.
- **Risks**:
  - Mixed error semantics (warning/app_error/chunk_report/png_error) can produce different fail-open/fail-closed behavior by build/runtime flags.
  - Allocation-heavy setters (`text`, `sPLT`, unknown chunks, profiles) are frequent memory-pressure points.
  - Unknown chunk handling logic is nuanced (`keep` + defaults + per-chunk overrides), easy to misconfigure.
- **Study notes**:
  - Focus on memory ownership flags (`free_me`, `valid`) and how setters clone data.
  - Notable hardening: `png_set_PLTE`/`png_set_tRNS` keep independent `png_ptr` copies to avoid lifetime aliasing.

---

### FILE: `sources/gaming/wine/libs/png/pngstruct.h`

- **Purpose**: Internal state model for libpng (`png_struct_def`) and internal enums/macros used across read/write paths.
- **Important symbols/config**:
  - Zlib compatibility and I/O limits: `PNGZ_*_CAST`, `ZLIB_IO_MAX`.
  - Chunk tracking: `png_index` enum via `PNG_KNOWN_CHUNKS`, `png_chunk_flag_from_index`, `png_file_has_chunk`, `png_file_add_chunk`.
  - Major state fields: parser mode/flags, `zowner`/`zstream`, image geometry, row buffers, chunk cache, transformation flags, callback pointers, user limits, unknown chunk workspace.
- **Dependencies**: Includes `zlib.h`; tied to `pngpriv.h` and compile-time feature flags controlling field presence.
- **Integration role**: Shared ABI-like internal contract; all modules (`pngrutil`, `pngset`, `pngtrans`, `pngwio`) read/write this state.
- **Risks**:
  - Conditional compilation changes struct layout and available fields; code must match exact feature set.
  - High coupling: small semantic changes in fields/flags can cascade across parser/transform/write modules.
- **Study notes**:
  - Use this header as the map for understanding side effects in other files.
  - Pay special attention to `mode`, `flags`, `transformations`, `chunks`, and buffer ownership fields.

---

### FILE: `sources/gaming/wine/libs/png/pngtrans.c`

- **Purpose**: Transformation control APIs plus low-level in-place row transform routines used by read and write paths.
- **Important symbols/config**:
  - Public toggles: `png_set_bgr`, `png_set_swap`, `png_set_packing`, `png_set_packswap`, `png_set_shift`, `png_set_filler`, `png_set_add_alpha`, `png_set_interlace_handling`, etc.
  - Core transforms: `png_do_invert`, `png_do_swap`, `png_do_packswap`, `png_do_strip_channel`, `png_do_bgr`, palette-index validation helper.
  - Uses static swap tables for 1/2/4bpp packswap.
- **Dependencies**: Relies on `png_struct` transformation flags and row metadata (`png_row_info`); executed by read/write row pipelines elsewhere.
- **Integration role**: Declarative API (`png_set_*`) -> flag bits -> procedural row mutation (`png_do_*`) during decode/encode.
- **Risks**:
  - In-place byte/pixel manipulation is correctness-sensitive (channel count, bit depth, rowbytes alignment).
  - Some APIs are conditional no-ops or restricted by mode/bit depth; misordered calls can silently miss intended transforms.
- **Study notes**:
  - Track which functions only set flags vs. which actually mutate row data.
  - Verify transform ordering in read/write pipelines when debugging output differences.

---

### FILE: `sources/gaming/wine/libs/png/pngwio.c`

- **Purpose**: Write-side I/O abstraction and default stdio-backed output hooks.
- **Important symbols/config**:
  - Core sink: `png_write_data` (dispatches to callback or errors).
  - Default callbacks: `png_default_write_data`, `png_default_flush` (`PNG_STDIO_SUPPORTED`).
  - Registration API: `png_set_write_fn` (sets I/O pointer + write/flush callbacks, resolves defaults).
- **Dependencies**: Uses callback slots in `png_struct`; optional `FILE*` stdio path.
- **Integration role**: Final egress layer for encoded bytes; lets applications replace transport without modifying encoder logic.
- **Risks**:
  - No internal buffering policy beyond caller callbacks; inefficient callback implementations can hurt performance.
  - Misconfiguration of callbacks leads to fatal write errors.
  - Shared struct cannot safely hold both read and write callbacks; code warns and clears read callback.
- **Study notes**:
  - For custom sinks, `png_set_write_fn` is the only required integration point.
  - Callback contracts are strict: write callback must treat buffer as read-only and report fatal errors through libpng error path.

