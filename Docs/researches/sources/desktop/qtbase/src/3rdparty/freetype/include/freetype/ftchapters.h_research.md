# Research: sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftchapters.h

Source group: `group-013904-e1658a7ba1b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/freetype.h`
- **Purpose**: Primary public FreeType 2 API surface. Defines core opaque handles, public structs, enums, macros, and function prototypes for library lifecycle, face loading, sizing, glyph loading/rendering, charmaps, kerning, variation selectors, and fixed-point math helpers.
- **Important symbols/configuration**:
  - Core handles/records: `FT_Library`, `FT_FaceRec`, `FT_SizeRec`, `FT_GlyphSlotRec`, `FT_CharMapRec`.
  - Capability flags/macros: `FT_FACE_FLAG_*`, `FT_HAS_*`, `FT_IS_*`.
  - Loading/render controls: `FT_LOAD_*`, `FT_LOAD_TARGET_*`, `FT_Render_Mode`.
  - Size APIs: `FT_Set_Char_Size`, `FT_Set_Pixel_Sizes`, `FT_Request_Size`, `FT_Select_Size`.
  - Face open model: `FT_Open_Args`, `FT_OPEN_*`, `FT_New_Face`, `FT_Open_Face`, `FT_New_Memory_Face`.
  - Versioning: `FREETYPE_MAJOR/MINOR/PATCH` (2.14.2 in this vendored header), `FT_Library_Version`.
- **Dependencies**: Includes `ft2build.h`, config header via `FT_CONFIG_CONFIG_H`, plus `fttypes.h`, `fterrors.h`. Many APIs reference other headers (`ftglyph`, `ftoutln`, CID/BDF/SFNT-specific headers) via documented sections.
- **Integration role**: Foundation contract for all higher wrappers (Qt text stack, shaping integration, caches, bitmap utilities). Other FreeType headers extend this API rather than replace it.
- **Risks**:
  - Threading: `FT_Face` is not multi-thread safe for concurrent use; creation/destruction with shared `FT_Library` needs synchronization.
  - Metrics correctness traps: hinted vs unhinted units, 26.6 vs font units, transformation not applied to all metric fields.
  - Load-flag interactions are subtle (`NO_SCALE` implies others; target hinting mode and render mode interactions).
  - Legacy/deprecated macros still present; accidental usage can hide modern behavior.
  - Character mapping assumptions can fail for complex scripts; this API is not shaping/layout.
- **Study notes**:
  - Treat this file as the “semantic map” of FreeType: object model (`Library -> Face -> Size/GlyphSlot/Charmap`) plus lifecycle APIs.
  - Pay extra attention to `FT_FaceRec` field semantics, `face_index` bit packing for named instances, and `FT_LOAD_*` behavior matrix.
  - For rendering quality issues, read `FT_Render_Glyph` notes on gamma/linear blending and subpixel handling.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftadvanc.h`
- **Purpose**: Fast advance-width/height retrieval API without fully loading/rendering outlines when backend supports it.
- **Important symbols/configuration**:
  - `FT_ADVANCE_FLAG_FAST_ONLY` forces failure if fast path unavailable.
  - `FT_Get_Advance` (single glyph), `FT_Get_Advances` (range).
  - Uses `load_flags` semantics aligned with `FT_Load_Glyph`; output scaled advances in 16.16 or font units.
- **Dependencies**: Includes `freetype/freetype.h`; compile-time guard against FreeType 1 header mismatch.
- **Integration role**: Performance path for layout engines or text measurement code where full glyph outlines aren’t needed.
- **Risks**:
  - `FAST_ONLY` can return errors depending on driver/hinting mode.
  - Returned advances are not affected by `FT_Set_Transform`.
- **Study notes**:
  - Use for bulk metrics prepass; fall back to `FT_Load_Glyph` when exact hinted advances are required.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftbbox.h`
- **Purpose**: Exact outline bounding-box computation utility.
- **Important symbols/configuration**:
  - `FT_Outline_Get_BBox` computes exact bounds (Bezier extrema), with fast path when control box equals exact box.
- **Dependencies**: Includes `freetype/freetype.h`; guard against FreeType 1 include order issues.
- **Integration role**: Support API for precise geometry tasks (glyph packing, collision/layout bounds, effects).
- **Risks**:
  - For “tricky” fonts loaded with `FT_LOAD_NO_SCALE`, BBox can be meaningless.
  - Slower than control box in nontrivial cases.
- **Study notes**:
  - Distinguish “control box” vs “exact box”; use exact only when precision matters.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftbdf.h`
- **Purpose**: BDF/PCF (and SFNT-with-`BDF ` table) specific metadata/property access.
- **Important symbols/configuration**:
  - Types: `BDF_PropertyType`, `BDF_PropertyRec`.
  - APIs: `FT_Get_BDF_Charset_ID`, `FT_Get_BDF_Property`.
- **Dependencies**: Includes `freetype/freetype.h`; FreeType 1 guard.
- **Integration role**: Format-specific extension used when bitmap/X11-era font properties matter.
- **Risks**:
  - Works only for relevant font formats; callers must handle errors on other faces.
  - Property typing differs across BDF vs PCF (`CARDINAL` only possible for BDF per notes).
- **Study notes**:
  - Useful companion when `FT_ENCODING_NONE` appears and charset must be disambiguated.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftbitmap.h`
- **Purpose**: Utility operations on `FT_Bitmap` objects (init/copy/convert/embolden/blend/free, bitmap ownership).
- **Important symbols/configuration**:
  - Lifecycle: `FT_Bitmap_Init`/deprecated `FT_Bitmap_New`, `FT_Bitmap_Done`.
  - Data ops: `FT_Bitmap_Copy`, `FT_Bitmap_Convert`, `FT_Bitmap_Embolden`, `FT_Bitmap_Blend`.
  - Slot ownership safety: `FT_GlyphSlot_Own_Bitmap`.
- **Dependencies**: Includes `freetype.h` and `ftcolor.h`; FreeType 1 guard.
- **Integration role**: Post-rasterization pixel processing and composition layer.
- **Risks**:
  - Source/target buffers must not overlap.
  - Flow (`pitch` sign) is preserved, not auto-normalized.
  - Blend has no clipping and expects compatible flow between source and target.
- **Study notes**:
  - Use `FT_GlyphSlot_Own_Bitmap` before mutating slot-owned bitmaps.
  - `FT_Bitmap_Blend` can allocate/reallocate target and updates target offset.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftbzip2.h`
- **Purpose**: bzip2-compressed stream wrapper support.
- **Important symbols/configuration**:
  - `FT_Stream_OpenBzip2` wraps an existing stream as bzip2-decoding stream.
- **Dependencies**: Includes `freetype/freetype.h`; FreeType 1 guard. Feature availability depends on FreeType build options.
- **Integration role**: Enables reading compressed font sources (notably `.pcf.bz2`) in compatible builds.
- **Risks**:
  - Backward seeks reset decompression, causing significant performance penalties.
  - Can return `FT_Err_Unimplemented_Feature` if bzip2 support not compiled in.
  - Closing wrapper stream does not close source stream automatically.
- **Study notes**:
  - Prefer uncompressed or seek-efficient sources when frequent random access is expected.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftcache.h`
- **Purpose**: FreeType cache subsystem API for faces/sizes/charmaps/glyphs/sbits under memory limits.
- **Important symbols/configuration**:
  - Manager and identity: `FTC_Manager`, `FTC_FaceID`, `FTC_Face_Requester`.
  - Face/size lookup: `FTC_Manager_LookupFace`, `FTC_Manager_LookupSize`, `FTC_ScalerRec`.
  - Node lifecycle: `FTC_Node`, `FTC_Node_Unref`, `FTC_Manager_RemoveFaceID`.
  - Specialized caches: `FTC_CMapCache_*`, `FTC_ImageCache_*`, `FTC_SBitCache_*`.
  - Cache key structs/macros: `FTC_ImageTypeRec`, `FTC_IMAGE_TYPE_COMPARE`.
- **Dependencies**: Includes `freetype/ftglyph.h` (and transitively core types).
- **Integration role**: Central performance/memory-control layer for high-throughput text rendering pipelines.
- **Risks**:
  - `FTC_FaceID` must be persistent; mutable/invalid IDs can cause incorrect behavior/crashes.
  - Cached objects are manager-owned; misuse (manual destroy/transform on managed faces) can corrupt assumptions.
  - Node persistence depends on refcount; unpinned entries may vanish after subsequent lookups.
- **Study notes**:
  - Build robust `FTC_Face_Requester` and face-ID invalidation path (`FTC_Manager_RemoveFaceID`) first.
  - Choose `ImageCache` vs `SBitCache` based on glyph size profile and memory budget.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftchapters.h`
- **Purpose**: Documentation taxonomy file defining chapter/section grouping for FreeType reference generation.
- **Important symbols/configuration**:
  - `@chapter` blocks: `general_remarks`, `core_api`, `extended_api`, `format_specific`, `module_specific`, `cache_subsystem`, `support_api`, `error_codes`.
- **Dependencies**: Documentation tooling (python doc generator), not runtime API.
- **Integration role**: Organizes how API docs are rendered/navigated; useful map for onboarding.
- **Risks**:
  - Drift between chapter mapping and actual headers can degrade generated docs discoverability.
- **Study notes**:
  - Use this as an index when systematically studying FreeType APIs by concern area.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ftcid.h`
- **Purpose**: CID-keyed font specific querying helpers.
- **Important symbols/configuration**:
  - `FT_Get_CID_Registry_Ordering_Supplement` (ROS triple).
  - `FT_Get_CID_Is_Internally_CID_Keyed` (detect CID-keyed internals, including SFNT wrapper cases).
  - `FT_Get_CID_From_Glyph_Index` (glyph index -> CID).
- **Dependencies**: Includes `freetype/freetype.h`; FreeType 1 guard.
- **Integration role**: Format-specific introspection for CJK/Adobe CID workflows and tooling.
- **Risks**:
  - Functions are format-limited; must handle errors on non-CID/non-OpenType contexts.
  - `FT_IS_CID_KEYED` macro and `FT_Get_CID_Is_Internally_CID_Keyed` answer different questions for SFNT-wrapped CID.
- **Study notes**:
  - Use these APIs when glyph identity semantics (CID vs glyph index) matter in export/subsetting/debug flows.

