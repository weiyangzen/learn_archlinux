# Research: sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/config/public-macros.h

Source group: `group-013908-2f92907fde4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/config/ftconfig.h`
- **Purpose:** Top-level ANSI config aggregator for FreeType; central include point for config/options/std-lib/type/public macro support.
- **Important symbols/config:** Include guard `FTCONFIG_H_`; includes `FT_CONFIG_OPTIONS_H` and `FT_CONFIG_STANDARD_LIBRARY_H` via indirection macros.
- **Dependencies:** `ft2build.h`, `ftoption.h`, `ftstdlib.h`, `integer-types.h`, `public-macros.h`, `mac-support.h`.
- **Integration role:** Normalizes compile-time environment before public/internal headers consume types/macros.
- **Risks:** Overriding `FT_CONFIG_*` include macros incorrectly can silently swap configuration basis and produce ABI/behavior mismatches.
- **Study notes:** This file is intentionally small; real behavior is in included config headers and build-system overrides.

### `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/config/ftheader.h`
- **Purpose:** Defines include-path macros for nearly all public FreeType headers and core config headers.
- **Important symbols/config:** `FT_BEGIN_HEADER`/`FT_END_HEADER` (`extern "C"` handling), `FT_CONFIG_*` macros, large alias set like `FT_FREETYPE_H`, `FT_GLYPH_H`, etc., plus deprecated aliases (`FT_AUTOHINTER_H`, `FT_XFREE86_H`, cache-internal aliases).
- **Dependencies:** None mandatory beyond preprocessor; references many FreeType header paths as macro values.
- **Integration role:** Canonical include indirection layer used by client code and FreeType sources for portability and naming stability.
- **Risks:** Macro override collisions in consumer builds can redirect includes unexpectedly; deprecated aliases may hide migration debt.
- **Study notes:** Also contains MSVC warning suppression (`#pragma warning(disable:4127)`) gated by `FT2_BUILD_LIBRARY`.

### `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/config/ftmodule.h`
- **Purpose:** Module registration list used to statically bind FreeType modules.
- **Important symbols/config:** Repeated `FT_USE_MODULE(type, class_symbol)` entries for drivers/renderers/modules (autofit, tt, cff, sfnt, smooth/raster/sdf/svg renderers, etc.).
- **Dependencies:** Requires `FT_USE_MODULE` macro and referenced class symbols to be defined elsewhere in build.
- **Integration role:** Declares the set/order of built-in modules for `FT_Init_FreeType` initialization path.
- **Risks:** Build-system note says GNU make usually generates an alternate `ftmodule.h`; editing this file may have no effect in that flow.
- **Study notes:** Divergence between generated and checked-in module lists can create hard-to-debug feature differences.

### `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/config/ftoption.h`
- **Purpose:** Main user-selectable feature/config policy header for FreeType build behavior.
- **Important symbols/config:** Enables/disables compression backends (`FT_CONFIG_OPTION_USE_ZLIB`, optional BZIP2/PNG/Brotli/HarfBuzz), interpreter/hinting (`TT_CONFIG_OPTION_BYTECODE_INTERPRETER`, `TT_CONFIG_OPTION_SUBPIXEL_HINTING`), module capabilities (`TT_CONFIG_OPTION_*`, `AF_CONFIG_OPTION_*`, `FT_CONFIG_OPTION_SVG`), limits (`FT_MAX_MODULES`, `TT_CONFIG_OPTION_MAX_RUNNABLE_OPCODES`), and derived flags (`TT_USE_BYTECODE_INTERPRETER`, `TT_SUPPORT_COLRV1`).
- **Dependencies:** `ft2build.h`, `FT_BEGIN_HEADER`/`FT_END_HEADER`; many options are build-system-overridable (`configure`/CMake/Make).
- **Integration role:** Central compile-time contract controlling code inclusion, optional library link expectations, and runtime property surface.
- **Risks:** Misconfigured external deps (zlib/png/harfbuzz/brotli) cause link/runtime issues; changing defaults can alter rendering output/compatibility; module error option can break source expectations; CFF darkening params are validated with `#error`.
- **Study notes:** Comments explicitly prefer override via custom `FT_CONFIG_OPTIONS_H` instead of patching vendor file directly.

### `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/config/ftstdlib.h`
- **Purpose:** Abstracts C standard library usage behind `ft_*` macros and exposes platform limits/types.
- **Important symbols/config:** Type/limit wrappers (`ft_ptrdiff_t`, `FT_*_MAX`), string/memory/file/process macros (`ft_memcpy`, `ft_fopen`, `ft_getenv`, `ft_setjmp`), allocation wrappers (`ft_smalloc`, etc.).
- **Dependencies:** Standard headers: `stddef.h`, `limits.h`, `string.h`, `stdio.h`, `stdlib.h`, `setjmp.h`, `stdarg.h`.
- **Integration role:** Gives FreeType a consistent portability shim and override point (`FTSTDLIB_H_` predefinition pattern).
- **Risks:** Macro remapping can mask platform-specific behavior differences (e.g., `snprintf`, `setjmp` semantics); disabling stream support elsewhere must stay consistent with these mappings.
- **Study notes:** This layer is foundational for embedders that replace libc-facing calls.

### `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/config/integer-types.h`
- **Purpose:** Determines integer widths and defines FreeType fixed-size and fast integer typedefs.
- **Important symbols/config:** `FT_SIZEOF_INT/LONG/LONG_LONG`, typedefs `FT_Int16/32/64`, `FT_UInt16/32/64`, `FT_Fast`, `FT_UFast`, fallback emulated 64-bit structs when native 64-bit unavailable.
- **Dependencies:** Relies on macros from `ftstdlib.h` (`FT_UINT_MAX`, `FT_ULONG_MAX`, `FT_CHAR_BIT`, optional `FT_ULLONG_MAX`) and option `FT_CONFIG_OPTION_FORCE_INT64`.
- **Integration role:** Core ABI/type base for all glyph/math/loader code; compile-time guards prevent unsupported data model usage.
- **Risks:** Nonstandard architectures can trip `#error`; forcing int64 in strict ANSI environments may cause warnings or toolchain-specific issues.
- **Study notes:** Contains explicit handling for uncommon architectures (e.g., non-8-bit `char`, 5-byte `long`).

### `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/config/mac-support.h`
- **Purpose:** Platform-specific adjustment of `FT_MACINTOSH` for Apple/classic Mac compiler environments.
- **Important symbols/config:** Conditional undefinition of `FT_MACINTOSH` for problematic 64-bit/10.4 Carbon case; classic Mac detection via `ConditionalMacros.h`.
- **Dependencies:** `errno.h`, optionally `AvailabilityMacros.h`, and predefines like `__APPLE__`, `__LP64__`, `MAC_OS_X_VERSION_MIN_REQUIRED`.
- **Integration role:** Prevents enabling unsupported Mac resource-fork pathways on incompatible targets.
- **Risks:** Version-macro and platform-define drift can mis-detect capability, affecting Mac font resource handling paths.
- **Study notes:** Small but high-impact guardrail for legacy Mac compatibility edges.

### `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/config/public-macros.h`
- **Purpose:** Public compiler-facing macro layer used by FreeType headers (export attributes, casts, C/C++ compatibility).
- **Important symbols/config:** `FT_BEGIN_HEADER`/`FT_END_HEADER`, `FT_PUBLIC_FUNCTION_ATTRIBUTE`, `FT_EXPORT(x)`, `FT_UNUSED(arg)`, `FT_STATIC_CAST`, `FT_REINTERPRET_CAST`, `FT_STATIC_BYTE_CAST`.
- **Dependencies:** Compiler/platform defines (`_WIN32`, `__CYGWIN__`, `__GNUC__`, `__clang__`, `__SUNPRO_C`, `FT2_BUILD_LIBRARY`, `DLL_EXPORT`, `DLL_IMPORT`).
- **Integration role:** Controls symbol visibility/import-export ABI and keeps headers usable from both C and C++.
- **Risks:** Wrong DLL import/export macro combinations can break linking or produce duplicate symbol/export issues.
- **Study notes:** Explicitly treated as public API surface (unlike internal compiler macro header), so compatibility impact is broader.

