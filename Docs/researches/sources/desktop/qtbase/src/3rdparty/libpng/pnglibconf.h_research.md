# Research: sources/desktop/qtbase/src/3rdparty/libpng/pnglibconf.h

Source group: `group-014006-a8d76acbd75e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/libpng/png.h`
- **Purpose:** Primary public libpng API header (v1.6.58): versioning, public types, constants, feature-gated APIs, transform flags, chunk get/set interfaces, progressive I/O, simplified read/write API, and runtime option hooks.
- **Important symbols/config:** `PNG_LIBPNG_VER_*`, `PNG_INFO_*` validity flags, chunk enums (`PNG_COLOR_TYPE_*`, `PNG_INTERLACE_*`, `PNG_sRGB_INTENT_*`), transform masks (`PNG_TRANSFORM_*`), error APIs (`png_error`, `png_warning`, `png_set_longjmp_fn`), simplified API (`png_image`, `PNG_FORMAT_*`, `png_image_*`), and runtime options (`png_set_option`, `PNG_OPTION_*`).
- **Dependencies:** Pulls `pnglibconf.h` (build-time feature matrix) and `pngconf.h` (ABI/compiler/type definitions). Most function declarations are conditional on `PNG_*_SUPPORTED` macros.
- **Integration role:** Defines the stable contract consumed by Qt’s bundled libpng callers and by internal libpng C units; export macros and ordinals align with symbol tables/ABI.
- **Risks:** Heavy compile-time feature gating can silently remove APIs; misuse of `setjmp/longjmp` path can crash; unknown-chunk policy changes noted for future libpng 1.7; some deprecated APIs remain and may disappear.
- **Study notes:** Read as “API map + compatibility ledger.” Track three layers: build-time options (`pnglibconf.h`), ABI/calling convention (`pngconf.h`), runtime behavior (setters/flags in this file).

## `sources/desktop/qtbase/src/3rdparty/libpng/pngconf.h`
- **Purpose:** Machine/compiler configuration and foundational typedef/macro layer for libpng’s public headers.
- **Important symbols/config:** Calling convention/export macros (`PNGAPI`, `PNGCBAPI`, `PNGCAPI`, `PNG_IMPEXP`, `PNG_EXPORT*`), compiler attributes (`PNG_NORETURN`, `PNG_ALLOCATED`, `PNG_RESTRICT`), integer and pointer typedefs (`png_uint_32`, `png_fixed_point`, etc.), and read-macro selection (`PNG_USE_READ_MACROS`).
- **Dependencies:** Standard C headers (`limits.h`, `stddef.h`, optional `stdio.h`, `setjmp.h`, `time.h`) plus `pnglibconf.h` feature flags.
- **Integration role:** Central ABI bridge between compiler/platform and the public API in `png.h`; ensures consistent linkage, attributes, and type widths.
- **Risks:** ABI mismatch if app/library use different calling conventions or inconsistent `pnglibconf.h`; platform-specific export/import toggles can break linkage; hard compile-time assumptions on integer widths.
- **Study notes:** Treat as “portability/ABI control plane,” not image logic. Validate this first when diagnosing build/link/runtime ABI issues.

## `sources/desktop/qtbase/src/3rdparty/libpng/pngdebug.h`
- **Purpose:** Internal debug macro layer for libpng (`png_debug`, `png_debug1`, `png_debug2`) with compile-time enablement via `PNG_DEBUG`.
- **Important symbols/config:** `PNG_DEBUG` levels, `PNG_DEBUG_FILE`, MSVC `_RPT*` path vs stdio `fprintf` path, formatting literals (`PNG_STRING_NEWLINE`, bracket constants).
- **Dependencies:** Requires internal context (`PNGPRIV_H` guard). Uses `<crtdbg.h>` on MSVC debug path or `<stdio.h>` otherwise.
- **Integration role:** Lightweight instrumentation used across internal C files (for example `pngget.c`) without impacting release behavior when disabled.
- **Risks:** Debug output behavior differs by compiler path; formatting macros can hide issues if assumptions about stdio/debug runtime differ.
- **Study notes:** Useful for tracing chunk/metadata flow during read/write; no API surface for applications.

## `sources/desktop/qtbase/src/3rdparty/libpng/pngerror.c`
- **Purpose:** Central error/warning handling implementation, message formatting utilities, and longjmp control for both classic and simplified APIs.
- **Important symbols/config:** `png_error`, `png_warning`, `png_chunk_error`, `png_chunk_warning`, `png_benign_error`, `png_set_error_fn`, `png_get_error_ptr`, `png_set_longjmp_fn`, `png_longjmp`, safe simplified-API helpers (`png_safe_error`, `png_safe_warning`, `png_safe_execute`), text utilities (`png_safecat`, `png_format_number`).
- **Dependencies:** Internal state via `pngpriv.h`/`png_struct`; optional behavior gated by `PNG_WARNINGS_SUPPORTED`, `PNG_SETJMP_SUPPORTED`, `PNG_SIMPLIFIED_*`, etc.
- **Integration role:** Enforces non-returning fatal path and routes all warnings/errors through user callbacks or defaults; binds parse/write-time failures to application control flow.
- **Risks:** Custom error callbacks that return are unsafe; jmp buffer size mismatch returns `NULL` and can lead to caller crashes; simplified API depends on proper opaque/error buffer setup; truncation limits in formatted warnings/errors.
- **Study notes:** Key file for reliability behavior. Understand callback + longjmp contract before changing read/write call patterns.

## `sources/desktop/qtbase/src/3rdparty/libpng/pngget.c`
- **Purpose:** Implements public metadata/accessor APIs (`png_get_*`) over `png_info`/`png_struct`.
- **Important symbols/config:** Core getters (`png_get_IHDR`, `png_get_PLTE`, `png_get_tRNS`, `png_get_gAMA`, `png_get_cHRM*`, `png_get_sRGB`, `png_get_iCCP`, `png_get_unknown_chunks`), geometry/resolution helpers, inch/micron conversions, I/O-state/user-limit getters, and EXIF split (`png_get_eXIf` warning + `png_get_eXIf_1` real path).
- **Dependencies:** `pngpriv.h`, `png_info` fields, feature macros (`PNG_*_SUPPORTED`), internal numeric helpers (`png_muldiv`, `png_float`, `png_fixed`, `png_check_IHDR`).
- **Integration role:** Read-facing metadata retrieval layer used by applications and higher-level wrappers after decode/setup.
- **Risks:** Return semantics vary (0/flag/count), so callers must check carefully; some getters require non-NULL output pointers to report success; conversion paths can overflow/round; deprecated/broken legacy entrypoint (`png_get_eXIf`) intentionally nonfunctional.
- **Study notes:** For each getter, verify required valid flag and pointer contract; don’t assume uniform success criteria across APIs.

## `sources/desktop/qtbase/src/3rdparty/libpng/pnginfo.h`
- **Purpose:** Internal definition of `struct png_info_def` (publicly opaque in `png.h`) containing decoded/encoded chunk state and image metadata.
- **Important symbols/config:** Mandatory IHDR-derived fields (`width`, `height`, `bit_depth`, `color_type`, `rowbytes`, etc.), `valid` bitmask, optional chunk payload storage (`iCCP`, `cICP`, `cLLI`, `mDCV`, text, tRNS, bKGD, oFFs, pHYs, eXIf, sPLT, sCAL, unknown chunks), memory-ownership flag `free_me`.
- **Dependencies:** Only for internal builds (`PNGPRIV_H` guard). Layout is feature-conditional via `PNG_*_SUPPORTED`.
- **Integration role:** Canonical in-memory metadata carrier shared by parser, transformers, setters/getters, and writer.
- **Risks:** Direct field access outside sanctioned get/set APIs can desync caches and break invariants; struct layout changes with build flags, so ABI expectations must remain opaque to applications.
- **Study notes:** Read this with `png_get_*`/`png_set_*` to map each API to storage and ownership semantics.

## `sources/desktop/qtbase/src/3rdparty/libpng/pnglibconf.h`
- **Purpose:** Generated build configuration header defining enabled/disabled libpng features and default tunables for this specific build.
- **Important symbols/config:** Broadly enables both read and write stacks, simplified APIs, many ancillary chunks (`cICP`, `cLLI`, `mDCV`, `eXIf`, etc.), user limits, unknown chunk handling, setjmp, floating/fixed-point APIs. Tunables include `PNG_USER_WIDTH_MAX/HEIGHT_MAX` (1,000,000), `PNG_USER_CHUNK_CACHE_MAX` (1000), `PNG_USER_CHUNK_MALLOC_MAX` (8,000,000), `PNG_ZBUF_SIZE` (8192), `PNG_API_RULE` (0), `PNG_DEFAULT_READ_MACROS` (1).
- **Dependencies:** Included by `png.h`/`pngconf.h`; generated from `scripts/pnglibconf.dfa`.
- **Integration role:** Feature matrix that controls which declarations compile in and which code paths exist at runtime.
- **Risks:** Regeneration drift vs checked-in sources can cause missing symbols or behavior mismatch; changing limits/buffer sizes affects security/perf/memory tradeoffs.
- **Study notes:** Treat as authoritative capabilities snapshot for this Qt-bundled libpng instance; confirm these macros before reasoning about API availability.

