# Research: sources/gaming/wine/libs/png/pngread.c

Source group: `group-020183-7e4ae1bb4693`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/png/pngmem.c`
- **Purpose**: Centralizes libpng memory lifecycle for read/write builds: allocation variants (`png_malloc`, `png_malloc_warn`, `png_calloc`), array helpers, user allocator hooks, and final struct teardown (`png_destroy_png_struct`).
- **Important symbols/configuration**:
  - `png_malloc_base`: low-level allocator with size guards (`PNG_MAX_MALLOC_64K`, `PNG_SIZE_MAX`) and optional user allocator dispatch (`PNG_USER_MEM_SUPPORTED`).
  - `png_malloc` vs `png_malloc_warn`: hard-fail (`png_error`) vs soft-fail (`png_warning` + `NULL`).
  - `png_malloc_array` / `png_realloc_array`: overflow-aware element-count allocation paths for text/sPLT/unknown chunk features.
  - `png_set_mem_fn`, `png_get_mem_ptr`: app-supplied allocator plumbing.
  - `png_destroy_png_struct`: zeroes struct then frees via dummy copy so callbacks still have context.
- **Dependencies**: `pngpriv.h` types/macros, `png_error`/`png_warning`, `png_free_jmpbuf`, C runtime `malloc/free/memset/memcpy`.
- **Integration role**: Foundation service used across decoder/encoder and simplified APIs; all higher-level cleanup/allocation safety depends on these semantics.
- **Risks**:
  - Custom allocators can violate libpng error-handling expectations (callbacks calling `png_error` at unsafe points).
  - Build-flag-dependent behavior can diverge (`PNG_USER_MEM_SUPPORTED`, legacy 64K limits).
  - Integer/size boundary handling is careful but critical; regressions here become memory corruption/OOM faults.
- **Study notes**:
  - Track call graph from `png_create_*_struct` and `png_destroy_*_struct`.
  - Compare `png_malloc_base` limits with `png_chunk_max` policy in `pngpriv.h`.

## `sources/gaming/wine/libs/png/pngpriv.h`
- **Purpose**: Private internal contract header for libpng build units: compile-time feature gating, platform/compiler adaptation, internal macros/constants, and internal function declarations.
- **Important symbols/configuration**:
  - Inclusion/build guards (`PNGPRIV_H`, `PNGLIB_BUILD`, app-inclusion errors).
  - Platform optimization switches (`PNG_ARM_NEON_OPT`, `PNG_INTEL_SSE_OPT`, `PNG_RISCV_RVV_OPT`, etc.) and `PNG_FILTER_OPTIMIZATIONS` selection.
  - DLL/export control (`PNG_BUILD_DLL`, `PNG_IMPEXP`), release path (`PNG_RELEASE_BUILD`).
  - Memory/security-related macros (`PNG_MAX_MALLOC_64K`, `png_chunk_max`, `PNG_ROWBYTES`, alignment helpers).
  - Chunk constants/validation (`png_IHDR`...`png_zTXt`, `PNG_CHUNK_*`), mode/transform/flag bitmasks.
  - Massive internal API surface via `PNG_INTERNAL_FUNCTION` declarations (I/O, chunk handling, transforms, gamma/colorspace, simplified API helpers).
- **Dependencies**: `pnglibconf.h`, optional `config.h`/`pngusr.h`, public `png.h`, zlib headers/version macros, system headers (`stdlib.h`, `string.h`, optionally `windows.h`, math/float).
- **Integration role**: Core “wiring harness” for all `.c` files; determines what code exists, which optimized paths are compiled, and how internal symbols are linked.
- **Risks**:
  - Misconfigured CPPFLAGS/include paths can silently alter ABI/behavior (explicit zlib version guard helps catch one class).
  - High macro complexity increases risk of architecture-specific dead paths or mismatched declarations.
  - Symbol-prefixing/build-system interactions are explicitly fragile and easy to break.
- **Study notes**:
  - Read alongside generated `pnglibconf.h` to understand active feature set.
  - Map active `PNG_*_SUPPORTED` and optimization flags before debugging behavior differences.

## `sources/gaming/wine/libs/png/pngread.c`
- **Purpose**: Main PNG read pipeline: struct creation, chunk/header processing, row/image/end reading, read-side destruction, plus full simplified API implementation (`png_image_*`).
- **Important symbols/configuration**:
  - Classic API flow: `png_create_read_struct(_2)`, `png_read_info`, `png_read_update_info`/`png_start_read_image`, `png_read_row(s)/image`, `png_read_end`, `png_destroy_read_struct`.
  - Row path handles IDAT fetch, unfilter, optional MNG intrapixel, transforms, interlace expansion/combination, callbacks.
  - Simplified API: `png_image_begin_read_from_*`, `png_image_finish_read`, with safe execution wrappers and memory/file backends.
  - Local workaround/defense paths:
    - `do_local_background` to avoid double gamma-correction interaction (RGB→gray + compose + gamma).
    - `do_local_scale` for interlaced 16→8 conversion to avoid combine-row overflow.
    - Alpha composition clamping for CVE-2025-66293 mitigation in local compose path.
- **Dependencies**: Heavy use of `pngpriv.h` internals (`png_handle_chunk`, `png_read_IDAT_data`, transform APIs, gamma/colorspace helpers), zlib inflate state, stdio/errno for file entrypoints.
- **Integration role**: Central read orchestrator used by both low-level streaming and high-level simplified API; bridges chunk parser, transform engine, and app-facing buffers.
- **Risks**:
  - Extremely stateful logic (`mode`, `flags`, interlace pass/row counters) is regression-prone.
  - Compile-time feature permutations can alter runtime transform validity and trigger `png_app_error` paths.
  - Simplified API has multiple special-case pipelines (colormap/direct/local compose/background/scale), increasing edge-case surface.
- **Study notes**:
  - Trace one representative path per mode: non-interlaced RGBA direct, interlaced 16→8, colormapped output.
  - Focus on invariants checked after `png_read_update_info` (`info_format == format`) and row buffer sizing.

## `sources/gaming/wine/libs/png/pngrio.c`
- **Purpose**: Read I/O abstraction layer: generic dispatch (`png_read_data`), stdio backend (`png_default_read_data`), and runtime reader installation (`png_set_read_fn`).
- **Important symbols/configuration**:
  - `png_read_data`: hard error if no callback set.
  - `png_default_read_data`: `fread`-based callback, strict length check.
  - `png_set_read_fn`: installs custom/default reader, stores `io_ptr`, clears write callbacks if present (read/write mutual exclusivity warning).
- **Dependencies**: `pngpriv.h`, stdio when `PNG_STDIO_SUPPORTED`, error/warning machinery.
- **Integration role**: Thin but critical ingress point for all input bytes; used by classic and simplified read flows.
- **Risks**:
  - Custom `read_data_fn` correctness is external; short reads or callback misuse surface as parse failures or fatal errors.
  - Shared `png_struct` misuse (setting both read/write fns) is guarded but only with warning/nulling behavior.
- **Study notes**:
  - Verify caller sets `io_ptr` lifetime correctly for custom readers.
  - Pair review with `png_set_write_fn` behavior for symmetry and shared-struct constraints.

