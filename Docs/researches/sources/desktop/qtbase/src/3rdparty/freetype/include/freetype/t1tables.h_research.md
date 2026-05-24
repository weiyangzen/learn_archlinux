# Research: sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/t1tables.h

Source group: `group-013906-72739282765a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftmm.h`
- **Purpose:** Public API for variable-font handling across Adobe MM, TrueType GX, and OpenType Variations.
- **Important symbols/config:** `FT_MM_Axis`, `FT_Multi_Master` (Adobe-only), `FT_Var_Axis`, `FT_Var_Named_Style`, `FT_MM_Var`; limits `T1_MAX_MM_AXIS/DESIGNS/MAP_POINTS`; setters/getters for design/blend coords, weight vectors, named instances.
- **Dependencies:** Includes `freetype.h`; behavior is format-sensitive (`FT_IS_SFNT` distinction noted in docs).
- **Integration role:** Main entry points for querying axes/instances and selecting variation state on `FT_Face`; `FT_Get_MM_Var` + `FT_Done_MM_Var` define allocation lifecycle.
- **Risks:** Mixed coordinate conventions (MM `[0,1]` blend vs GX/OT `[-1,1]`; MM whole-number design coords vs GX/OT 16.16); named-instance indexing starts at `1`; `FT_FACE_FLAG_VARIATION` semantics changed across versions and reset behavior can surprise callers.
- **Study notes:** Reset patterns (`num_coords==0` with `coords=NULL`) and default-instance synthesis are key for reproducible behavior.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftmodapi.h`
- **Purpose:** Runtime module management API (drivers/renderers/hinters), module properties, library lifecycle, and debug hooks.
- **Important symbols/config:** Module flags (`FT_MODULE_*`), `FT_Module_Class`, `FT_Add_Module`/`FT_Get_Module`/`FT_Remove_Module`, property APIs, `FT_New_Library`/`FT_Done_Library`/`FT_Reference_Library`, debug hook API, `FT_TrueTypeEngineType`.
- **Dependencies:** Built on `freetype.h`; interacts with module names and optional property/environment support (`FT_CONFIG_OPTION_ENVIRONMENT_PROPERTIES`).
- **Integration role:** Used for custom FreeType bootstrap flows (custom allocator + explicit module loading + default properties).
- **Risks:** Module version mismatch and duplicate names fail registration; changing module properties after cache initialization requires cache reset (`FTC_Manager_Reset`) to avoid stale behavior.
- **Study notes:** `FT_FACE_DRIVER_NAME(face)` is for module-property targeting, not equivalent to `FT_Get_Font_Format`.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftmoderr.h`
- **Purpose:** Defines module error-offset layer (high byte) over base FreeType errors.
- **Important symbols/config:** `FT_MODERRDEF`, `FT_Mod_Err_*` values (`0x100` steps), optional list-generation macros, cleanup macro undef pattern.
- **Dependencies:** Controlled by `FT_CONFIG_OPTION_USE_MODULE_ERRORS`; used with error helper macros documented in `fttypes.h`.
- **Integration role:** Enables module-aware diagnostics and optional generation of module-error message tables via macro redefinition include pattern.
- **Risks:** Comparing raw error integers is brittle when module errors are enabled; callers should use `FT_ERR_EQ`/`FT_ERROR_BASE`/`FT_ERROR_MODULE`.
- **Study notes:** `*_Err_Ok` remains zero even with module offsets enabled.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftotval.h`
- **Purpose:** API to validate key OpenType layout tables before higher-level layout use.
- **Important symbols/config:** Validation flags `FT_VALIDATE_BASE/GDEF/GPOS/GSUB/JSTF/MATH` and aggregate `FT_VALIDATE_OT`; functions `FT_OpenType_Validate`, `FT_OpenType_Free`.
- **Dependencies:** Requires OpenType-capable face/module support.
- **Integration role:** Defensive preprocessing step so layout engines can consume validated table blobs with reduced per-access checks.
- **Risks:** Only valid for OpenType fonts; returned buffers must be released with `FT_OpenType_Free`; output pointer `NULL` can mean “not requested” or “missing table.”
- **Study notes:** API includes a `MATH` validation bit, so consumers should confirm expected behavior per FreeType version when relying on that table path.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftoutln.h`
- **Purpose:** Core outline creation, validation, transformation, decomposition, orientation, and rendering API.
- **Important symbols/config:** `FT_Outline_*` family (`New/Done/Copy/Check/Translate/Transform/Embolden/Render/Get_Bitmap/Get_CBox/Decompose/Get_Orientation`), `FT_Orientation` enum.
- **Dependencies:** Uses core FreeType types and raster pipeline; exact bbox references `ftbbox` component in docs.
- **Integration role:** Central path for scalable glyph geometry processing before rasterization or geometry effects.
- **Risks:** `FT_Outline_Get_Bitmap` renders into preallocated bitmap and OR-composes; embolden algorithm keeps point count (can mishandle acute/intersections); degenerate/empty outlines are considered valid and may need caller filtering.
- **Study notes:** Orientation/fill-convention handling matters when mixing TrueType/PostScript contour logic and mirrored paths.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftparams.h`
- **Purpose:** Declares `FT_Parameter` tag constants for face-open and face-property behavior switches.
- **Important symbols/config:** Tags for typographic family/subfamily ignore, incremental loading, `sbix` ignore, random seed, stem darkening, and deprecated/no-op tags.
- **Dependencies:** Tag values built via `FT_MAKE_TAG`.
- **Integration role:** Fine-grained behavior control passed into APIs like `FT_Open_Face` / `FT_Face_Properties`.
- **Risks:** Some tags are deprecated or ignored (`LCD_FILTER_WEIGHTS`, `UNPATENTED_HINTING`); stem-darkening effect is driver/hint-mode dependent.
- **Study notes:** Typographic-name ignore tags are primarily compatibility knobs for legacy “4 faces per family” systems.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftpfr.h`
- **Purpose:** PFR/TrueDoc-specific metrics, kerning, and advance accessors.
- **Important symbols/config:** `FT_Get_PFR_Metrics`, `FT_Get_PFR_Kerning`, `FT_Get_PFR_Advance`.
- **Dependencies:** Requires PFR face for success semantics.
- **Integration role:** Supports clients needing original PFR metric units instead of normalized outline units.
- **Risks:** Calls return error on non-PFR faces; unit interpretation differs from generic kerning/advance APIs.
- **Study notes:** Use returned `x_scale`/`y_scale` from `FT_Get_PFR_Metrics` to convert metrics units to device subpixels.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftrender.h`
- **Purpose:** Public renderer-module interfaces and glyph-class callback contracts.
- **Important symbols/config:** Callback typedefs (`FT_Renderer_RenderFunc`, etc.), `FT_Glyph_Class_`, `FT_Renderer_Class`, `FT_Get_Renderer`, `FT_Set_Renderer`.
- **Dependencies:** Includes `ftmodapi.h` and `ftglyph.h`; tightly coupled to module system.
- **Integration role:** Extension point for custom glyph-format renderers/raster backends.
- **Risks:** Structs are public but largely engine-facing; misuse can create ABI/behavior issues; `FT_Set_Renderer` params currently unused by built-in renderers.
- **Study notes:** Deprecated callback aliases remain for source compatibility.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftsizes.h`
- **Purpose:** Manage multiple `FT_Size` objects per `FT_Face`.
- **Important symbols/config:** `FT_New_Size`, `FT_Done_Size`, `FT_Activate_Size`.
- **Dependencies:** Core face/size lifecycle from `freetype.h`.
- **Integration role:** Enables one face object to switch between multiple cached size states.
- **Risks:** Easy to load glyphs with wrong metrics if caller forgets `FT_Activate_Size`; most apps should avoid unless required.
- **Study notes:** `FT_Done_Face` cleans sizes created via `FT_New_Size`; caching subsystem often obviates manual size juggling.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftsnames.h`
- **Purpose:** Access SFNT/OpenType `name` table entries and language-tag records.
- **Important symbols/config:** `FT_SfntName`, `FT_SfntLangTag`, `FT_Get_Sfnt_Name_Count`, `FT_Get_Sfnt_Name`, `FT_Get_Sfnt_LangTag`.
- **Dependencies:** Depends on SFNT-name support compile option (`TT_CONFIG_OPTION_SFNT_NAMES`).
- **Integration role:** Metadata extraction (family/version/copyright/localized naming) for UI, indexing, and font management.
- **Risks:** Returned strings are byte buffers without null terminator; encoding depends on platform/encoding IDs; language IDs `>=0x8000` require lang-tag handling.
- **Study notes:** Memory for returned string buffers is face-owned and released with `FT_Done_Face`.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftstroke.h`
- **Purpose:** Stroke/generate borders from outline glyph paths.
- **Important symbols/config:** `FT_Stroker` API family, line join/cap/border enums, border export/count APIs, `FT_Glyph_Stroke` and `FT_Glyph_StrokeBorder`.
- **Dependencies:** Includes `ftoutln.h` and `ftglyph.h`.
- **Integration role:** Produces outlined/bordered glyph variants for effects like “text with colored border.”
- **Risks:** Export APIs append into caller outline without resizing; must query counts first; inside/outside mapping depends on contour orientation; open paths collapse into left border.
- **Study notes:** Stateful API requires disciplined `Set/Rewind/BeginSubPath/.../EndSubPath` sequencing.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftsynth.h`
- **Purpose:** Synthetic embolden/slant helpers for glyph slots.
- **Important symbols/config:** `FT_GlyphSlot_Embolden`, `FT_GlyphSlot_AdjustWeight`, `FT_GlyphSlot_Oblique`, `FT_GlyphSlot_Slant`.
- **Dependencies:** Uses glyph slot/outlines/bitmaps from core FreeType.
- **Integration role:** Fallback style synthesis when real bold/italic faces are unavailable.
- **Risks:** Header explicitly marks API as alpha/subject to change; effect parameters are not fully configurable; metrics/advances are modified (including monospace faces).
- **Study notes:** Comments suggest treating implementation as adaptable reference code if precise style control is required.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftsystem.h`
- **Purpose:** Low-level abstraction for memory management and stream I/O backends.
- **Important symbols/config:** `FT_MemoryRec` with `alloc/free/realloc`; `FT_StreamRec` with descriptors, read/close callbacks, and internal parsing cursors.
- **Dependencies:** Foundational type layer consumed by library creation and font loading internals.
- **Integration role:** Required for custom allocators and custom data sources (non-file streams, embedded assets, etc.).
- **Risks:** Callback contracts are strict (`realloc` failure must preserve old block; stream `read` semantics differ when `count==0`); several stream fields are internal and should not be mutated by client code.
- **Study notes:** `size==0x7FFFFFFF` is a hint for unknown compressed length, not a guaranteed special value.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/fttrigon.h`
- **Purpose:** Fixed-point trig and vector-geometry utility functions.
- **Important symbols/config:** `FT_Angle` (16.16 degrees), `FT_ANGLE_PI*` macros, trig funcs (`FT_Sin/Cos/Tan/Atan2/Angle_Diff`) and vector ops (`Unit/Rotate/Length/Polarize/From_Polar`).
- **Dependencies:** Core numeric/vector types from FreeType.
- **Integration role:** Geometry math for transformation, stroking, and outline operations without floating point.
- **Risks:** Angle unit is degrees-in-16.16 (not radians); fixed-point precision/overflow assumptions must be respected in caller math.
- **Study notes:** `FT_Vector_Unit` is preferred when both sine and cosine are needed.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/fttypes.h`
- **Purpose:** Central scalar/container types and shared utility macros for the entire FreeType API.
- **Important symbols/config:** Core typedefs (`FT_Fixed`, `FT_Error`, `FT_Pos`, etc.), `FT_MAKE_TAG`, generic client-data hooks (`FT_Generic`), list nodes/records, and error helpers (`FT_ERR`, `FT_ERR_EQ`, `FT_ERROR_BASE/MODULE`).
- **Dependencies:** Includes build/config headers plus `ftsystem.h` and `ftimage.h`.
- **Integration role:** ABI foundation used transitively by nearly all public headers and modules.
- **Risks:** Fixed-size/signedness assumptions impact portability; many APIs expose non-null-terminated buffers and fixed-point values; module-aware error comparisons should use provided macros.
- **Study notes:** Error-prefix abstraction here is designed to pair with `ftmoderr.h` module offset model.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftwinfnt.h`
- **Purpose:** Windows FNT/FON-specific constants, header structure, and metadata retrieval API.
- **Important symbols/config:** `FT_WinFNT_ID_*` charset constants, `FT_WinFNT_HeaderRec`, `FT_Get_WinFNT_Header`.
- **Dependencies:** Uses standard face handle from `freetype.h`.
- **Integration role:** Legacy Windows bitmap/font tooling and codepage-aware metadata inspection.
- **Risks:** Charset IDs map to legacy/locale-dependent codepages (not Unicode-safe by themselves); API errors on non-WinFNT faces.
- **Study notes:** Header exposes raw file-era metrics/offsets useful for converters and diagnostics.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/otsvg.h`
- **Purpose:** Hook contract for OT-SVG glyph rendering via external SVG engine.
- **Important symbols/config:** Four callbacks (`SVG_Lib_Init_Func`, `SVG_Lib_Free_Func`, `SVG_Lib_Render_Func`, `SVG_Lib_Preset_Slot_Func`), `SVG_RendererHooks`, `FT_SVG_DocumentRec`.
- **Dependencies:** Requires FreeType SVG module path and client-supplied renderer hooks.
- **Integration role:** Bridges FreeType glyph loading with third-party SVG rasterization for `SVG ` table glyphs.
- **Risks:** All hooks must be non-`NULL`; lifecycle is lazy (init/free run only if SVG glyphs are actually rendered); preset/render cache-state contract can cause hard-to-debug mismatches.
- **Study notes:** `FT_SVG_DocumentRec` duplicates metrics/`units_per_EM` to support dummy-slot flows like `FT_Glyph_To_Bitmap`.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/t1tables.h`
- **Purpose:** PostScript Type1/Type2/CID table structures and dictionary-value query APIs.
- **Important symbols/config:** `PS_FontInfoRec`, `PS_PrivateRec`, `CID_FaceDictRec`, `CID_FaceInfoRec`; enums `T1_Blend_Flags`, `T1_EncodingType`, `PS_Dict_Keys`; APIs `FT_Has_PS_Glyph_Names`, `FT_Get_PS_Font_Info`, `FT_Get_PS_Font_Private`, `FT_Get_PS_Font_Value`.
- **Dependencies:** PostScript-capable drivers (`type1`, `cff`, `cid`, `type42`) and core types.
- **Integration role:** Deep metadata/hinting introspection for PS-family fonts and MM blend-related data.
- **Risks:** API support is format-specific; some returned data is face-owned while `FT_Get_PS_Font_Value` writes caller-owned copies; `PS_DICT_BLUE_SCALE` has extra scaling semantics.
- **Study notes:** `FT_Has_PS_Glyph_Names` is a stricter reliability check than generic glyph-name availability.

