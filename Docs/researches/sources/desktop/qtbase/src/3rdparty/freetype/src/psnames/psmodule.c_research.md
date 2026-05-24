# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/psnames/psmodule.c

Source group: `group-013939-ffedd435029e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psnames/module.mk`
- **Purpose**: Registers the `psnames` module in FreeType’s module-generation pipeline (`FTMODULE_H_COMMANDS += PSNAMES_MODULE`).
- **Important symbols/config**:
  - `PSNAMES_MODULE` macro emits module-class declaration line for `psnames_module_class`.
  - Driver metadata string: `"Postscript & Unicode Glyph name handling"`.
- **Dependencies**: Uses build-system macros like `OPEN_DRIVER`, `CLOSE_DRIVER`, `ECHO_DRIVER*`; depends on `psnames_module_class` being defined in C code.
- **Integration role**: Feeds generated module list so FreeType can discover/load PS names services.
- **Risks**: Build integration breakage if macro names or module class symbol diverge from C implementation.
- **Study notes**: Pair with `rules.mk` and `FT_DEFINE_MODULE` in `psmodule.c` to trace registration end-to-end.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psnames/psmodule.c`
- **Purpose**: Core implementation of FreeType’s PostScript names module: glyph-name to Unicode mapping, PS cmap services, and module/service export.
- **Important symbols/config**:
  - Feature gates:
    - `FT_CONFIG_OPTION_POSTSCRIPT_NAMES` wraps most module service logic.
    - `FT_CONFIG_OPTION_ADOBE_GLYPH_LIST` gates Unicode mapping helpers.
  - Unicode parsing/mapping:
    - `VARIANT_BIT`, `BASE_GLYPH(code)` encode variant glyphs (e.g., `A.swash`).
    - `ps_unicode_value()` handles `uniXXXX`, `uXXXX..uXXXXXX`, AGL lookup (`ft_get_adobe_glyph_index`).
    - `ps_unicodes_init()`, `ps_unicodes_char_index()`, `ps_unicodes_char_next()` build/query sorted Unicode→glyph map.
    - `compare_uni_maps()` sort callback preserving base-before-variant ordering.
  - Extra compatibility mappings:
    - `ft_extra_glyph_unicodes`, `ft_extra_glyph_names`, helper checks for AGL gaps.
  - Service/module export:
    - `FT_DEFINE_SERVICE_PSCMAPSREC(pscmaps_interface, ...)`
    - `FT_DEFINE_SERVICEDESCREC1(pscmaps_services, ...)`
    - `psnames_get_service()`
    - `FT_DEFINE_MODULE(psnames_module_class, ...)`
- **Dependencies**:
  - Internal FreeType headers: `ftdebug.h`, `ftobjs.h`, `svpscmap.h`.
  - Generated/companion tables: `pstables.h` (included twice with `DEFINE_PS_TABLES*` control macros).
  - Error namespace setup from `psnamerr.h`.
  - Memory/util macros: `FT_QNEW_ARRAY`, `FT_MEM_QRENEW_ARRAY`, `FT_FREE`, `ft_qsort`, `FT_THROW`.
- **Integration role**: Supplies `FT_SERVICE_ID_POSTSCRIPT_CMAPS` service used by Type1/CFF/PostScript-related font flows for name/cmap handling.
- **Risks**:
  - Unicode parser accepts only uppercase hex for prefixed forms; lowercase names may miss mapping.
  - `uniXXXXYYYY...` ligature-style parsing explicitly not implemented (noted `XXX`).
  - Variant-bit encoding is internal convention; misuse by callers can cause incorrect comparisons.
  - Extra glyph fallback list is fixed and small; may not cover newer naming variants.
- **Study notes**:
  - Read with `pstables.h` to understand AGL index lookup behavior.
  - Follow `pscmaps_interface` consumers to see runtime call paths.
  - Check compile-time configs in the parent FreeType build to know which branches are active.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psnames/psmodule.h`
- **Purpose**: Public module declaration header for psnames.
- **Important symbols/config**:
  - `FT_DECLARE_MODULE(psnames_module_class)`.
  - Standard `FT_BEGIN_HEADER`/`FT_END_HEADER` for C++ compatibility.
- **Dependencies**: `freetype/ftmodapi.h`.
- **Integration role**: Exposes module class symbol to module registration/build glue.
- **Risks**: Low; primary risk is symbol mismatch with `FT_DEFINE_MODULE` in `psmodule.c`.
- **Study notes**: Minimal API surface; actual behavior is entirely in `psmodule.c`.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psnames/psnamerr.h`
- **Purpose**: Defines PS names module-specific error namespace by reusing FreeType error template.
- **Important symbols/config**:
  - `FT_ERR_PREFIX` set to `PSnames_Err_`.
  - `FT_ERR_BASE` set to `FT_Mod_Err_PSnames`.
  - Includes `fterrors.h` after prefix/base setup.
- **Dependencies**: `freetype/ftmoderr.h`, `freetype/fterrors.h`.
- **Integration role**: Ensures errors thrown in psnames map into module-specific error codes.
- **Risks**: Macro-order sensitivity; incorrect include order can produce wrong error enums.
- **Study notes**: Common FreeType pattern; compare with other module `*err.h` files for consistency.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psnames/psnames.c`
- **Purpose**: Single-object build wrapper that compiles `psmodule.c` as part of aggregate build mode.
- **Important symbols/config**:
  - `#define FT_MAKE_OPTION_SINGLE_OBJECT`
  - `#include "psmodule.c"` (amalgamation style).
- **Dependencies**: Directly depends on `psmodule.c`.
- **Integration role**: Supports FreeType “single object” build variant referenced by `rules.mk`.
- **Risks**: Include-based compilation can amplify macro side effects if build flags differ between units.
- **Study notes**: No standalone logic; treat as build-structure artifact.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psnames/rules.mk`
- **Purpose**: Makefile rules/variables for compiling and linking psnames in multi-object or single-object modes.
- **Important symbols/config**:
  - Paths/flags: `PSNAMES_DIR`, `PSNAMES_COMPILE`.
  - Sources: `PSNAMES_DRV_SRC` (`psmodule.c`), `PSNAMES_DRV_SRC_S` (`psnames.c`).
  - Headers: `PSNAMES_DRV_H` includes `psmodule.h`, `psnamerr.h`, `pstables.h`.
  - Objects: `PSNAMES_DRV_OBJ_M`, `PSNAMES_DRV_OBJ_S`.
  - Global object list integration: appends to `DRV_OBJS_S`, `DRV_OBJS_M`.
- **Dependencies**: FreeType top-level make variables (`SRC_DIR`, `OBJ_DIR`, `FREETYPE_H`, compiler macros).
- **Integration role**: Connects psnames sources into core build graph for both build strategies.
- **Risks**:
  - Dependency list assumes header derivation from `psmodule.c -> psmodule.h`; refactors can desync.
  - Build portability depends on macro/path substitution correctness (`COMPILER_SEP`, `$T`, `$I` usage).
- **Study notes**: Cross-check with `module.mk` to understand compile-vs-registration split in FreeType build system.

