# Research: sources/desktop/qtbase/src/3rdparty/libpng/pngpread.c

Source group: `group-014007-3fc598bf84bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/libpng/pngmem.c`

- **Purpose:** Centralizes libpng memory lifecycle: allocation (`png_malloc*`, `png_calloc`), deallocation (`png_free*`), struct teardown (`png_destroy_png_struct`), and optional app-provided allocators.
- **Important symbols/configuration:**
  - `png_malloc_base`: low-level allocator with hard size guards (`PNG_MAX_MALLOC_64K`, `PNG_SIZE_MAX`), optional user allocator dispatch under `PNG_USER_MEM_SUPPORTED`.
  - `png_malloc` vs `png_malloc_warn`: hard-fail (`png_error`) vs warning-and-NULL (`png_warning`) behavior.
  - `png_malloc_array` / `png_realloc_array`: checked array sizing and overflow-safe growth helpers for text/sPLT/unknown chunk storage.
  - `png_set_mem_fn`, `png_get_mem_ptr`: installs/retrieves custom memory context.
  - `png_destroy_png_struct`: uses a stack copy (`dummy_struct`) before zeroing/freeing to keep callbacks/error paths valid during teardown.
- **Dependencies:**
  - Internal API and types from `pngpriv.h` / `pngstruct`.
  - Error/warning flow (`png_error`, `png_warning`), longjmp cleanup (`png_free_jmpbuf`), C runtime `malloc/free/memset/memcpy`.
- **Integration role:**
  - Foundational service used across read/write paths, including progressive read buffering (`pngpread.c` uses `png_malloc_warn`/`png_free` in save-buffer growth).
  - Enforces allocation policy consistency for both built-in and application-provided allocators.
- **Risks:**
  - Custom allocator callbacks may violate libpng expectations (e.g., throwing errors from allocator/free hooks).
  - Mixed allocation domains (system `malloc` vs custom) can corrupt ownership if callers bypass APIs.
  - Size limit macros can cause unexpected allocation failures on legacy-constrained builds.
- **Study notes:**
  - Track callsites choosing `png_malloc` vs `png_malloc_warn` to understand fatal vs recoverable OOM semantics.
  - Review `png_realloc_array` pattern for safe grow-copy-zero behavior reused in metadata-heavy chunks.

## `sources/desktop/qtbase/src/3rdparty/libpng/pngpread.c`

- **Purpose:** Implements progressive (“push mode”) PNG decode: incremental input buffering, chunk state machine, IDAT inflate pipeline, row callbacks, and interlace pass handling.
- **Important symbols/configuration:**
  - Process modes: `PNG_READ_SIG_MODE`, `PNG_READ_CHUNK_MODE`, `PNG_READ_IDAT_MODE`, `PNG_READ_DONE_MODE`, `PNG_ERROR_MODE`.
  - Buffer macros: `PNG_PUSH_SAVE_BUFFER_IF_FULL`, `PNG_PUSH_SAVE_BUFFER_IF_LT(N)` guard incomplete input.
  - Entry points: `png_process_data`, `png_process_data_pause`, `png_set_progressive_read_fn`, `png_get_progressive_ptr`.
  - Core internals: `png_push_read_sig`, `png_push_read_chunk`, `png_push_read_IDAT`, `png_process_IDAT_data`, `png_push_process_row`, `png_read_push_finish_row`.
  - Interlace tables (`png_pass_*`) under `PNG_READ_INTERLACING_SUPPORTED`; transforms via `png_do_read_transformations`.
- **Dependencies:**
  - Chunk/CRC/read helpers (`png_read_chunk_header`, `png_crc_*`, `png_handle_chunk`, `png_handle_unknown`).
  - zlib stream through `PNG_INFLATE`, `zstream` fields, and IDAT ownership flags (`zowner`, `PNG_FLAG_ZSTREAM_ENDED`).
  - Memory helpers from `pngmem.c` for saved-buffer growth.
- **Integration role:**
  - Bridges application-fed byte streams to the standard libpng decode core via callbacks (`info_fn`, `row_fn`, `end_fn`).
  - Shares chunk parsing and transformation machinery with sequential read path; differs mainly in incremental buffering and control flow.
- **Risks:**
  - Complex mode/flag transitions (`PNG_HAVE_CHUNK_HEADER`, `PNG_AFTER_IDAT`, `PNG_HAVE_CHUNK_AFTER_IDAT`) are regression-prone.
  - Explicit cast to `uInt` for `zstream.avail_in/avail_out` is noted in comments as truncation-sensitive on large sizes.
  - Save-buffer growth and partial-chunk handling must remain overflow-safe (`PNG_SIZE_MAX` checks present but fragile to future edits).
  - Interlace row/pass bookkeeping is dense and easy to break with subtle off-by-one changes.
- **Study notes:**
  - Build a state diagram for `process_mode` + `mode` flags before modifying.
  - Focus tests on fragmented input boundaries (signature split, chunk header split, IDAT split, CRC split) and interlaced images.
  - Validate behavior for benign corruption paths (`png_benign_error`, warnings on truncated/extra compressed data).

## `sources/desktop/qtbase/src/3rdparty/libpng/pngpriv.h`

- **Purpose:** Private internal umbrella header for libpng build units: compile-time feature plumbing, internal constants/macros, architecture optimization selection, and private function declarations.
- **Important symbols/configuration:**
  - Inclusion/build guards enforce internal-only usage (`PNGPRIV_H`, errors if `png.h/pngconf.h` already included externally).
  - Feature-test and build config loading: `_POSIX_SOURCE`, `config.h` (`HAVE_CONFIG_H`), `pnglibconf.h`, optional `pngprefix.h`, `pngusr.h`.
  - Platform optimization switches: `PNG_ARM_NEON_OPT`, `PNG_INTEL_SSE_OPT`, `PNG_MIPS_*`, `PNG_POWERPC_VSX_OPT`, `PNG_LOONGARCH_LSX_OPT`, `PNG_RISCV_RVV_OPT`, and `PNG_FILTER_OPTIMIZATIONS`.
  - Internal linkage macros: `PNG_INTERNAL_FUNCTION`, `PNG_INTERNAL_CALLBACK`, `PNG_INTERNAL_DATA`.
  - Core internal constants/macros: mode/flag bitmasks, chunk constants (`png_IHDR`, `png_IDAT`, etc.), row math (`PNG_ROWBYTES`), alignment helpers, gamma helpers.
  - Declares cross-module internals for memory, I/O, chunk handling, transforms, progressive read, error/warning formatting, simplified API internals.
- **Dependencies:**
  - Pulls in standard C headers, platform headers (`windows.h` conditionally), zlib version coupling (`PNG_ZLIB_VERNUM` vs `ZLIB_VERNUM` check), then `png.h`, `pngstruct.h`, `pnginfo.h`.
- **Integration role:**
  - Defines the contract between libpng `.c` files; effectively the internal ABI surface.
  - Central point where compile flags decide code paths and which optimized filter implementations are visible.
- **Risks:**
  - Macro-heavy conditional compilation can produce architecture/build-specific divergence and hard-to-debug behavior.
  - Misconfigured include paths or mismatched zlib headers intentionally hard-fail; build-system hygiene is critical.
  - Internal symbol declarations must remain consistent with implementation/signature changes across modules.
- **Study notes:**
  - Treat this as a map: when tracing behavior in `.c` files, first locate corresponding `PNG_INTERNAL_FUNCTION` declaration and feature guard here.
  - For portability issues, inspect optimization-selection branches first, then confirm resulting `PNG_FILTER_OPTIMIZATIONS` target.
  - When auditing security/robustness, prioritize limit macros (`png_chunk_max`, `PNG_SIZE_MAX`, `PNG_MAX_MALLOC_64K`) and overflow-aware helpers (`PNG_ROWBYTES`, chunk-name utilities).

