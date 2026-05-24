# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/hb-script-list.h

Source group: `group-013916-993f3f75cdd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afshaper.c`
- **Purpose**: Implements autofit’s shaping/feature bridge. With HarfBuzz enabled, it discovers OpenType feature coverage and shapes text clusters; without HarfBuzz, it falls back to charmap-only behavior.
- **Important symbols/config**:
  - `af_shaper_get_coverage_hb`: collects GSUB/GPOS lookups/glyph sets per style coverage/script and assigns `gstyles`.
  - `af_shaper_get_cluster_hb` / `af_shaper_get_elem_hb`: shape cluster and extract glyph id/advance/y-offset.
  - `af_shaper_*_nohb`: fallback path for no HarfBuzz.
  - Compile/runtime gates: `FT_CONFIG_OPTION_USE_HARFBUZZ`, `ft_hb_enabled(globals)`.
  - Macro-generated maps from `afcover.h` and `afscript.h`.
- **Dependencies**: FreeType core (`FT_Get_Char_Index`, `FT_Get_Advance`), autofit globals/types (`afglobal.h`, `aftypes.h`), HarfBuzz wrappers via `hb(...)`.
- **Integration role**: Central glue between style metadata (`AF_StyleClass`) and runtime glyph/style assignment for autofit; affects which style metrics/hinting rules apply to each glyph.
- **Risks**:
  - Heuristic subtraction of `gpos_glyphs` from `gsub_glyphs` for non-default coverage can miss valid glyphs.
  - Blue-zone precheck can skip entire style if no “blue chars” detected through substitutions.
  - Ignores HarfBuzz-internal fake glyph IDs by bounds check; safe, but may reduce coverage.
  - NoHB path cannot represent true clusters (returns zero when multi-char cluster seen).
- **Study notes**: Read together with `afstyles.h`/`afcover.h`; behavior depends heavily on style order and `AF_COVERAGE_DEFAULT` semantics.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afshaper.h`
- **Purpose**: Public autofit-internal API for shaping/coverage operations.
- **Important symbols/config**:
  - `af_shaper_get_coverage`, buffer lifecycle, cluster extraction, element extraction.
  - `af_hb_scripts[]` declared only under `FT_CONFIG_OPTION_USE_HARFBUZZ`.
- **Dependencies**: `freetype.h`, autofit type forward declarations from included headers in users.
- **Integration role**: Interface consumed by autofit global/style logic to remain backend-agnostic (HB vs noHB).
- **Risks**: API assumes caller passes backend-appropriate buffer object; misuse can cause type confusion.
- **Study notes**: Signature names use `x_advance` in header but implementation uses `advance` variable; semantic match is straightforward.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afstyles.h`
- **Purpose**: X-macro style catalog for autofit styles (script + writing system + blue stringset + coverage).
- **Important symbols/config**:
  - `STYLE`, `STYLE_LATIN`, `META_STYLE_LATIN` macro patterns.
  - Ordering rule: non-default coverages before `AF_COVERAGE_DEFAULT` styles.
  - Feature-derived Latin variants (`smcp`, `sups`, `subs`, etc.) and many script default styles.
  - Optional blocks: `AF_CONFIG_OPTION_INDIC`, `AF_CONFIG_OPTION_CJK`.
- **Dependencies**: Consumed by `aftypes.h` and class-definition sites that redefine `STYLE`.
- **Integration role**: Defines style universe used for glyph classification and downstream hinting strategy selection.
- **Risks**:
  - Style order is behavior-critical (default coverage fallback and overwrite behavior).
  - Macro misuse or inconsistent script/blue-stringset pairing can silently misclassify glyphs.
- **Study notes**: `none_dflt` acts as sentinel/no-style; Latin meta styles expand into many concrete style IDs.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/aftypes.h`
- **Purpose**: Core autofit type system: writing systems, scripts, coverages, styles, metrics/hints callbacks, scaler and utility structs.
- **Important symbols/config**:
  - Enums: `AF_WritingSystem`, `AF_Script`, `AF_Coverage`, `AF_Style`.
  - Class records: `AF_WritingSystemClassRec`, `AF_ScriptClassRec`, `AF_StyleClassRec`.
  - Metrics container: `AF_StyleMetricsRec`.
  - Callback typedefs for init/scale/hint workflows.
  - Macro constructors: `AF_DEFINE_*_CLASS`.
- **Dependencies**: FreeType internals (`ftobjs`, `fthash`, debug), `afblue.h`, macro-included lists `afws-iter.h`, `afscript.h`, `afcover.h`, `afstyles.h`.
- **Integration role**: Contract layer linking script detection, style selection, and writing-system-specific hint engines.
- **Risks**:
  - X-macro list drift can break enum/class alignment.
  - ABI/layout sensitivity inside internal module structures.
  - Conditional compile options can change enum contents and expected tables.
- **Study notes**: The coverage model explanation here is key to understanding why `afshaper.c` exists.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afws-decl.h`
- **Purpose**: Aggregates writing-system module declarations by explicit includes.
- **Important symbols/config**: Includes `afdummy.h`, `aflatin.h`, `afcjk.h`, `afindic.h`.
- **Dependencies**: Relies on those headers exporting writing-system class declarations.
- **Integration role**: Keeps writing-system declaration set centralized for compile units that need all classes.
- **Risks**: Missing include when adding a new writing system causes unresolved class references.
- **Study notes**: Comment explains preprocessor limitation driving explicit include list.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/afws-iter.h`
- **Purpose**: X-macro iterator list of writing systems.
- **Important symbols/config**: `WRITING_SYSTEM(dummy,latin,cjk,indic)` entries.
- **Dependencies**: Included with different `WRITING_SYSTEM` macro definitions (enum/table generation).
- **Integration role**: Single source of truth for writing-system ordering.
- **Risks**: Ordering/entry mismatch with declarations/implementations can desync enums and dispatch tables.
- **Study notes**: Keep this synchronized with `afws-decl.h` and implementation files.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/autofit.c`
- **Purpose**: Single-object amalgamation unit for autofit module.
- **Important symbols/config**:
  - `#define FT_MAKE_OPTION_SINGLE_OBJECT`.
  - Includes all autofit `.c` files plus HB bridge files.
- **Dependencies**: Build mode using single-object compilation.
- **Integration role**: Produces `autofit` module object in single-build configurations.
- **Risks**: Include-order coupling; macro/environment side effects propagate across included C files.
- **Study notes**: Mirrors `rules.mk` single-build path (`AUTOF_DRV_SRC_S`).

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/ft-hb-decls.h`
- **Purpose**: Central declaration list of HarfBuzz APIs used by FreeType via `HB_EXTERN` macro indirection.
- **Important symbols/config**: Function list spanning blob, buffer, face, font, OT layout, set, shape, version.
- **Dependencies**: Consumed by `ft-hb.h` for typedefs/prototypes and by `ft-hb.c` for dynamic symbol loading.
- **Integration role**: Prevents divergence between declared function pointer table and loader/prototype set.
- **Risks**: Missing/new HarfBuzz symbols require synchronized updates here and call sites.
- **Study notes**: This is effectively an API manifest for the bridge.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/ft-hb-ft.c`
- **Purpose**: FreeType-to-HarfBuzz face/font construction helpers (adapted from HarfBuzz `hb-ft.cc`).
- **Important symbols/config**:
  - `ft_hb_ft_reference_table`: loads SFNT tables via `FT_Load_Sfnt_Table`.
  - `ft_hb_ft_face_create`: creates `hb_face_t` from stream memory or callback table fetcher.
  - `ft_hb_ft_font_create`: exported local helper creating `hb_font_t`.
  - Guarded by `FT_CONFIG_OPTION_USE_HARFBUZZ`.
- **Dependencies**: FreeType SFNT APIs, HarfBuzz blob/face/font APIs, `AF_FaceGlobals`.
- **Integration role**: Supplies `globals->hb_font` foundation used by `afshaper.c`.
- **Risks**:
  - Memory ownership correctness is critical (`HB_MEMORY_MODE_WRITABLE` with `ft_sfree`).
  - Behavior differs for stream-backed vs memory-mapped faces.
- **Study notes**: Handles “NONE tag means entire blob” convention explicitly.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/ft-hb-ft.h`
- **Purpose**: Header for HB font creation helper.
- **Important symbols/config**: `ft_hb_ft_font_create(AF_FaceGlobals)`.
- **Dependencies**: `ft-hb.h`, `afglobal.h`.
- **Integration role**: Declares bridge function for autofit globals initialization path.
- **Risks**: Minimal; mostly declaration synchronization.
- **Study notes**: Internal-only (`FT_LOCAL`) API.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/ft-hb-types.h`
- **Purpose**: Vendored minimal HarfBuzz type/macro layer for dynamic loading without depending on external HB headers.
- **Important symbols/config**:
  - Basic HB scalar/types (`hb_tag_t`, `hb_script_t`, opaque structs, `hb_feature_t`, glyph structs).
  - Tag macros and constants (`HB_OT_TAG_GSUB/GPOS`, `HB_OT_TAG_DEFAULT_SCRIPT`).
  - Includes `hb-script-list.h`.
- **Dependencies**: C integer headers with portability branches (AIX/MSVC).
- **Integration role**: Type compatibility backbone for `ft-hb.h`, `ft-hb-decls.h`, and bridge code.
- **Risks**:
  - Vendored copy can drift from upstream HB ABI expectations.
  - Platform typedef branches must stay correct for older MSVC/AIX targets.
- **Study notes**: Designed to keep FreeType self-contained while still interoperating with shared HarfBuzz.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/ft-hb.c`
- **Purpose**: Runtime HarfBuzz bridge initialization and availability checks.
- **Important symbols/config**:
  - Dynamic mode (`FT_CONFIG_OPTION_USE_HARFBUZZ_DYNAMIC`): loads `libharfbuzz` and resolves all symbols from `ft-hb-decls.h`.
  - Static mode: `ft_hb_enabled` returns compile-time truth of `FT_CONFIG_OPTION_USE_HARFBUZZ`.
  - Platform library names via `FT_LIBHARFBUZZ`.
  - Public internals: `ft_hb_funcs_init`, `ft_hb_funcs_done`, `ft_hb_enabled`.
- **Dependencies**: `dlopen/dlsym` or `LoadLibraryA/GetProcAddress`, FreeType memory allocators.
- **Integration role**: Controls whether autofit uses HB code paths at runtime; exposes function table through `hb(x)` macro indirection.
- **Risks**:
  - Partial symbol load failure disables HB entirely.
  - Library lifetime intentionally not closed on POSIX (global symbol retention), which is intentional but subtle.
  - Cross-platform naming/versioned soname assumptions may fail on nonstandard installs.
- **Study notes**: `version_atleast` is probed first as sanity check before mass symbol resolution.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/ft-hb.h`
- **Purpose**: Bridge spec for HB integration, covering dynamic and static linkage modes.
- **Important symbols/config**:
  - Dynamic mode typedef/function-table generation from `ft-hb-decls.h`.
  - `hb(x)` macro maps to either function table calls or direct `hb_*` symbols.
  - `ft_hb_enabled` declaration always available.
- **Dependencies**: `ft-hb-types.h` when HB enabled; `AF_ModuleRec_` forward decl for init/done.
- **Integration role**: Uniform call surface used by `afshaper.c` and `ft-hb-ft.c` independent of link strategy.
- **Risks**: Macro-based dispatch depends on expected local variable naming (`globals`) in call sites.
- **Study notes**: This macro indirection is the key reason bridge code can be compiled both dynamic and static with same call syntax.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/hb-script-list.h`
- **Purpose**: Vendored HarfBuzz `hb_script_t` enum list extracted from `hb-common.h`.
- **Important symbols/config**:
  - Extensive script enum tagged with ISO 15924-like 4-char tags.
  - Includes recent scripts up to Unicode 16.0-era additions.
  - Guard checks for expected include context (`HB_H_IN` / `HB_NO_SINGLE_HEADER_ERROR`).
- **Dependencies**: Used by `ft-hb-types.h`.
- **Integration role**: Ensures script constants used by autofit/HB mapping are available without full HB headers.
- **Risks**:
  - Upstream growth requires periodic sync; stale enum can limit script recognition parity.
- **Study notes**: FreeType comment notes this extraction was done specifically to simplify syncing large evolving enum content.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/module.mk`
- **Purpose**: Registers autofit module with FreeType module list generation.
- **Important symbols/config**:
  - Adds `AUTOFIT_MODULE` to `FTMODULE_H_COMMANDS`.
  - Emits `autofit_module_class` driver registration and description.
- **Dependencies**: FreeType build system macros (`OPEN_DRIVER`, `ECHO_DRIVER`, etc.).
- **Integration role**: Build-time module discovery/registration plumbing.
- **Risks**: Misregistration would hide module from driver table even if compiled.
- **Study notes**: Small but required for module visibility in generated `ftmodule.h`.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/autofit/rules.mk`
- **Purpose**: Build rules for autofit module (multi-object and single-object paths).
- **Important symbols/config**:
  - `AUTOF_DRV_SRC` includes classic autofit sources plus new HB bridge files (`ft-hb.c`, `ft-hb-ft.c`).
  - `AUTOF_DRV_H` dependency set includes macro catalogs and HB decls.
  - Defines compile command, object lists, and pattern rules.
- **Dependencies**: FreeType top-level make variables (`SRC_DIR`, `OBJ_DIR`, `FT_CFLAGS`, etc.).
- **Integration role**: Ensures consistent compilation and dependency tracking for autofit across build modes.
- **Risks**:
  - Source/header list drift can cause stale rebuilds or missing symbols.
  - Single-object rule depends on `autofit.c` include list consistency.
- **Study notes**: Compare `AUTOF_DRV_SRC` with `autofit.c` include set during upgrades to avoid mismatch.

