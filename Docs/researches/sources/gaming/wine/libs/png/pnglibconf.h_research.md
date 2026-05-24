# Research: sources/gaming/wine/libs/png/pnglibconf.h

Source group: `group-020182-d52ac2dcb459`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/png/png.h`
- **Purpose**: Main public libpng API header (v1.6.56): versioning, types, constants, feature-gated function prototypes, transforms, chunk accessors, simplified read/write API, and runtime options.
- **Important symbols/config**:
  - Version macros: `PNG_LIBPNG_VER_STRING`, `PNG_LIBPNG_VER`, shared lib sonum macros.
  - Core opaque types: `png_struct`, `png_info`; user-visible data structs (`png_color`, `png_text`, `png_time`, `png_unknown_chunk`, etc.).
  - Chunk validity flags: `PNG_INFO_*` (includes newer `cICP`, `cLLI`, `mDCV`, `eXIf`).
  - Transform flags: `PNG_TRANSFORM_*`.
  - Error/jump APIs: `png_set_longjmp_fn`, `png_longjmp`, `png_error`, `png_warning`.
  - Simplified API: `png_image` + `png_image_begin_read_*`, `png_image_finish_read`, `png_image_write_*`.
- **Dependencies**: Includes generated `pnglibconf.h` and machine/compiler config `pngconf.h`; relies on feature defines to expose/omit APIs.
- **Integration role**: Contract between applications and libpng internals; other C files implement functions declared here; compile-time feature matrix shapes ABI/API surface.
- **Risks**:
  - Heavy feature gating can cause compile/runtime mismatch across builds.
  - `setjmp/longjmp` usage is strict; wrong buffer size or handler behavior can crash.
  - Read macros can evaluate arguments multiple times (`PNG_USE_READ_MACROS` caveat).
  - Many deprecated/legacy paths remain; mixed old/new usage can cause portability issues.
- **Study notes**: Start from lifecycle APIs (`create_*`, `read_info`/`write_info`, row/image IO, destroy), then chunk get/set families, then simplified API constraints.

### `sources/gaming/wine/libs/png/pngconf.h`
- **Purpose**: Compiler/ABI portability layer and foundational typedefs for libpng.
- **Important symbols/config**:
  - Calling convention/export macros: `PNGAPI`, `PNGCBAPI`, `PNGCAPI`, `PNG_IMPEXP`, `PNG_EXPORT*`, `PNG_FUNCTION`.
  - Attribute macros: `PNG_NORETURN`, `PNG_ALLOCATED`, `PNG_DEPRECATED`, `PNG_RESTRICT`, etc., compiler-detected.
  - Integer/pointer typedefs: `png_byte`, `png_uint_32`, `png_fixed_point`, pointer aliases.
  - Size policy: `png_alloc_size_t` (switches via `PNG_SMALL_SIZE_T`).
- **Dependencies**: Standard headers (`limits.h`, `stddef.h`, optional `stdio.h`, `setjmp.h`, `time.h`) and `pnglibconf.h` feature knobs.
- **Integration role**: Ensures consistent ABI between library and consumers across compilers/platforms; defines all base C types used by `png.h`.
- **Risks**:
  - ABI break risk if app/library disagree on calling conventions or `PNG_API_RULE`.
  - DLL import/export misconfiguration on Windows can break linking/calls.
  - Type-size assumptions are enforced; non-conforming toolchains fail at compile time.
- **Study notes**: For platform/debug issues, inspect this file first (calling convention + attribute + type decisions).

### `sources/gaming/wine/libs/png/pngdebug.h`
- **Purpose**: Internal debug macro layer (`png_debug`, `png_debug1`, `png_debug2`) gated by `PNG_DEBUG`.
- **Important symbols/config**:
  - Requires internal include context (`PNGPRIV_H`), not for applications.
  - Supports MSVC CRT debug output (`_RPT*`) or stdio `fprintf` fallback.
  - Formatting constants: `PNG_STRING_NEWLINE`, bracket literals.
- **Dependencies**: `pngpriv.h`; optionally `<crtdbg.h>` or `<stdio.h>`.
- **Integration role**: Compile-time instrumentation used by internal source files (e.g., `pngget.c` debug trace points).
- **Risks**:
  - Debug builds may change output side effects/perf.
  - Conditional paths for non-`__STDC__` formatting use bounded buffers but still legacy-style formatting logic.
- **Study notes**: Understand that when `PNG_DEBUG` is off, debug macros compile to no-ops; useful when reading seemingly “unused” debug calls.

### `sources/gaming/wine/libs/png/pngerror.c`
- **Purpose**: Central error/warning handling, formatted warning utilities, chunk-context reporting, and `setjmp/longjmp` control helpers.
- **Important symbols/config**:
  - Public entry points: `png_error`, `png_warning`, `png_chunk_error`, `png_chunk_warning`, `png_set_error_fn`, `png_get_error_ptr`, `png_longjmp`.
  - Utilities: `png_safecat`, `png_format_number`, `png_formatted_warning`, `png_chunk_report`.
  - `setjmp` plumbing: `png_set_longjmp_fn`, `png_free_jmpbuf`.
  - Simplified API-safe wrappers: `png_safe_error`, `png_safe_warning`, `png_safe_execute`.
- **Dependencies**: Internal state from `pngpriv.h` (`png_struct` flags/mode/chunk name/jmp buffer fields), optional console IO, warnings, and setjmp feature macros.
- **Integration role**: Shared failure path for read/write/simplified APIs; enforces non-returning fatal semantics.
- **Risks**:
  - Custom `error_fn` must not return; returning falls into default fatal path.
  - `jmp_buf` size mismatch returns `NULL` and can leave callers in bad state if ignored.
  - Warning/error behavior depends on flags (`BENIGN_ERRORS`, app warning/error flags), so behavior varies by build/runtime mode.
- **Study notes**: Trace error flow as: API -> custom callback (if set) -> default handler -> `png_longjmp`/`PNG_ABORT`.

### `sources/gaming/wine/libs/png/pngget.c`
- **Purpose**: Implements `png_get_*` retrieval APIs for metadata and runtime state from `png_info`/`png_struct`.
- **Important symbols/config**:
  - Core getters: `png_get_valid`, `png_get_rowbytes`, `png_get_IHDR`, palette/text/time/transparency/unknown chunk getters.
  - Physical unit conversions: ppm↔ppi, micron↔inch (fixed/float variants).
  - Color metadata getters: `cHRM`, `gAMA`, `sRGB`, `iCCP`, plus PNGv3-era `cICP`, `cLLI`, `mDCV`, `eXIf_1`.
  - Runtime state getters: compression buffer size, user limits, IO state/chunk type.
- **Dependencies**: `pngpriv.h`; many compile-time feature guards; relies on `png_info_def` layout (`pnginfo.h`) and internal helpers like `png_muldiv`, `png_float`, `png_check_IHDR`.
- **Integration role**: Read-side/public introspection layer; also used by write/config flows to query state.
- **Risks**:
  - Many getters silently return `0`/`NULL` on absent data or disabled features; caller must check return flags.
  - Deprecated/broken path explicitly warned (`png_get_eXIf` says to use `png_get_eXIf_1`).
  - Fixed-point conversions can overflow; some paths warn and clamp to 0.
- **Study notes**: Treat each getter’s return value/flag as authoritative validity signal, not just out-parameter contents.

### `sources/gaming/wine/libs/png/pnginfo.h`
- **Purpose**: Internal definition of `struct png_info_def` (metadata container backing public `png_info`).
- **Important symbols/config**:
  - Required image core: `width/height`, `valid` bitmask, `rowbytes`, `bit_depth`, `color_type`, interlace/filter/compression, palette/transparency counts.
  - Optional chunk-backed fields (feature-gated): `cICP`, `iCCP`, `cLLI`, `mDCV`, text, time, sBIT, tRNS, bKGD, oFFs, pHYs, eXIf, hIST, pCAL, sCAL, sPLT, unknown chunks, row pointers, cHRM, gamma, sRGB intent.
  - Memory ownership flags: `free_me`.
- **Dependencies**: Must be included only via `pngpriv.h`; shape is conditioned by `pnglibconf.h` feature macros.
- **Integration role**: Internal storage read/written by `png_set_*`/`png_get_*`; central bridge between chunk parsing/writing and public APIs.
- **Risks**:
  - Struct layout changes with feature flags; direct external access would be ABI-fragile (hence discouraged).
  - Ownership flags + optional pointers require strict lifecycle management to avoid leaks/double frees.
- **Study notes**: Map `PNG_INFO_*` flags to corresponding struct fields to understand getter/setter behavior.

### `sources/gaming/wine/libs/png/pnglibconf.h`
- **Purpose**: Generated build-time feature/config manifest for this libpng build.
- **Important symbols/config**:
  - Broadly enabled read/write stacks, ancillary chunks, transforms, simplified APIs, unknown chunk handling, user limits/memory hooks, setjmp, warnings/errors.
  - Enabled modern chunk support: `PNG_cICP_SUPPORTED`, `PNG_cLLI_SUPPORTED`, `PNG_mDCV_SUPPORTED`, `PNG_eXIf_SUPPORTED`.
  - Key settings: `PNG_API_RULE 0`, `PNG_DEFAULT_READ_MACROS 1`, `PNG_USER_WIDTH_MAX/HEIGHT_MAX 1000000`, `PNG_ZBUF_SIZE 8192`, chunk cache/malloc limits.
  - Some hardware SIMD APIs are disabled in this config (e.g., ARM NEON, MIPS MSA/MMI, POWERPC VSX macros undefined).
- **Dependencies**: Included by `png.h`/`pngconf.h`; generated from `scripts/pnglibconf.dfa`.
- **Integration role**: Governs compile-time API surface and internal code paths for all libpng translation units.
- **Risks**:
  - Rebuilding with different generated config changes behavior and possibly ABI/API exposure.
  - Limits (`PNG_USER_*`, chunk malloc/cache max) can reject large/complex inputs if caller assumptions differ.
- **Study notes**: Use this file as the authoritative “what is compiled in” checklist before diagnosing missing symbols or behavior differences.

