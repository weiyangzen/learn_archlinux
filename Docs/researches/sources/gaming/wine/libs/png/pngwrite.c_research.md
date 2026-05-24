# Research: sources/gaming/wine/libs/png/pngwrite.c

Source group: `group-020186-b5d4577ea6e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/png/pngwrite.c`

**Purpose**
- Top-level PNG write pipeline for libpng: metadata/header emission, row/image writing, finalization, writer object lifecycle, and simplified write APIs (memory/stdio/file).
- Orchestrates chunk ordering around `IHDR/PLTE/IDAT/IEND` and bridges user-facing APIs to lower-level utilities.

**Important symbols / configuration**
- Core entry points: `png_write_info_before_PLTE`, `png_write_info`, `png_write_row`, `png_write_image`, `png_write_end`, `png_write_png`.
- Lifecycle: `png_create_write_struct(_2)`, `png_destroy_write_struct`, internal `png_write_destroy`.
- Simplified API path: `png_image_write_*` (`_to_memory`, `_to_stdio`, `_to_file`) plus `png_image_write_main`.
- State bits in `png_ptr->mode`: e.g. `PNG_WROTE_INFO_BEFORE_PLTE`, `PNG_HAVE_IDAT`, `PNG_AFTER_IDAT`, `PNG_WROTE_tIME`, `PNG_WROTE_eXIf`.
- Feature gates via compile-time macros: unknown chunks, text variants (`tEXt/zTXt/iTXt`), HDR/color chunks (`cICP/mDCV/cLLI/iCCP/sRGB/gAMA/cHRM`), interlace, MNG intrapixel, flush, compression customization, simplified write.

**Dependencies**
- Heavy reliance on internals from `pngwutil.c` (`png_write_IHDR`, `png_write_PLTE`, `png_write_find_filter`, `png_compress_IDAT`, chunk writers).
- Uses transform engine in `pngwtran.c` through `png_do_write_transformations`.
- zlib state/params via `png_struct`; `gmtime`/`time_t` conversion helpers; stdio/errno in simplified stdio/file code paths.

**Integration role**
- Central coordinator between app-provided `png_info` metadata and per-row compression path.
- Enforces ordering/validity expectations before writing rows (must have written info; palette required for indexed color).
- Simplified API adds format conversion (linear/sRGB, unpremultiply, colormap packing, endian/alpha order fixes) before feeding normal row writer.

**Risks / edge cases**
- In-place mutation of caller-owned metadata in some paths (e.g., `trans_alpha` inversion, text compression-status flag updates).
- Unknown-chunk handling comments explicitly flag potentially questionable behavior (safe-to-copy precedence/default policy).
- Row pointer/stride correctness is critical; negative stride path is supported but easy to misuse.
- Several API behaviors vary by compile-time flags; transforms may silently downgrade to warnings when unsupported.
- `png_convert_from_time_t` zeroes output on `gmtime` failure instead of hard error.

**Study notes**
- Read in order: `png_write_info_before_PLTE` → `png_write_info` → `png_write_row` → `png_write_end`.
- Track `png_ptr->mode` transitions to understand allowed call sequences and duplicate-chunk suppression.
- For simplified APIs, focus on `png_image_write_main` decision tree (colormap vs direct, 16-bit write vs 8-bit conversion, fast mode).

---

## `sources/gaming/wine/libs/png/pngwtran.c`

**Purpose**
- Write-side pixel transformation stage applied to row buffer before filtering/compression.

**Important symbols / configuration**
- Dispatcher: `png_do_write_transformations`.
- Transform primitives: `png_do_pack`, `png_do_shift`, `png_do_write_swap_alpha`, `png_do_write_invert_alpha`.
- Applies transforms in a fixed order, controlled by `png_ptr->transformations` bits.
- Optional user hook: `PNG_USER_TRANSFORM` via `write_user_transform_fn`.

**Dependencies**
- Operates on `png_row_info` + `png_ptr->row_buf+1` (filter byte excluded).
- Calls shared helpers from libpng internals (`png_do_strip_channel`, `png_do_packswap`, `png_do_swap`, `png_do_bgr`, `png_do_invert`).
- Entire module compiled only with `PNG_WRITE_TRANSFORMS_SUPPORTED`, with additional per-transform feature guards.

**Integration role**
- Sits between row copy/interlace compaction and filter selection in `png_write_row`.
- Must preserve consistent `row_info` fields so post-transform depth matches `png_ptr->pixel_depth/transformed_pixel_depth` checks in caller.

**Risks / edge cases**
- Correctness depends on transform ordering; changing order can alter output semantics.
- Some routines assume specific color/bit-depth combinations and no-op otherwise.
- In-place byte shuffles for alpha swap/invert are sensitive to channel layout assumptions.

**Study notes**
- Verify transform order against `png_write_row` expectations when debugging output mismatches.
- For palette/low-bit-depth issues, inspect `png_do_pack` and `png_do_shift` first.

---

## `sources/gaming/wine/libs/png/pngwutil.c`

**Purpose**
- Internal write utilities: chunk framing/CRC, compression ownership/lifecycle, row filtering/interlace handling, and concrete ancillary/critical chunk writers.

**Important symbols / configuration**
- Chunk I/O core: `png_write_chunk_header/data/end`, `png_write_complete_chunk`, `png_write_chunk`, `png_write_sig`.
- Compression core: `png_deflate_claim`, `png_compress_IDAT`, `png_free_buffer_list`, optional `optimize_cmf`.
- Row pipeline internals: `png_write_start_row`, `png_write_finish_row`, `png_write_find_filter`, `png_write_filtered_row`, `png_do_write_interlace`.
- Chunk emitters for many metadata types: `IHDR`, `PLTE`, `IEND`, color/ICC/text/time/phys/etc.
- Uses many compile-time feature flags to include/exclude chunk writers and filter logic.

**Dependencies**
- zlib (`deflateInit2`, `deflate`, `deflateReset`, `deflateEnd`) with per-owner stream arbitration (`png_ptr->zowner`).
- CRC/update helpers and shared constants/macros from `pngpriv.h`.
- Called primarily from `pngwrite.c`; filter/row state tied to `png_struct` buffers (`row_buf`, `prev_row`, `try_row`, `tst_row`, `zbuffer_list`).

**Integration role**
- Implements low-level mechanics that make top-level API calls actually emit compliant PNG byte streams.
- Owns IDAT streaming behavior across rows and pass transitions, including final `Z_FINISH` handling and mode-bit updates.
- Encodes chunk-specific validation rules (bit-depth constraints, palette bounds, text length checks, keyword validation).

**Risks / edge cases**
- zstream ownership conflicts are treated differently in release vs non-release builds (warning+recovery vs hard error paths).
- Filter heuristic is performance-sensitive and includes overflow guards; behavior changes with selected filter masks.
- Interlace pass width/row computations are easy sources of off-by-one mistakes if modified.
- Some chunk writers warn-and-return on invalid inputs, so callers may think metadata was emitted when it was dropped.

**Study notes**
- For write corruption, inspect sequence: `png_write_filtered_row` → `png_compress_IDAT` → chunk framing/CRC.
- For size/compression behavior, trace `png_image_size`, `png_deflate_claim`, and `optimize_cmf`.
- For metadata issues, map each `PNG_INFO_*` flag in caller to the corresponding chunk writer here.

