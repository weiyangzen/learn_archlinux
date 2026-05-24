# Research: sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/svginterface.h

Source group: `group-013910-957801ed3fcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/pshints.h`
- **Purpose:** Internal ABI for PostScript hint recording/apply pipeline used by Type1/CID/CFF drivers.
- **Important symbols/config:** `PSH_Globals*` lifecycle (`create/set_scale/destroy`), `T1_Hints_FuncsRec`, `T2_Hints_FuncsRec`, and top-level `PSHinter_Interface` service getters.
- **Dependencies:** `freetype.h`, `t1tables.h`; relies on core types (`FT_Fixed`, `FT_Outline`, `FT_Render_Mode`, `T1_Private`).
- **Integration role:** Charstring parsers record hint ops (`stem/stem3/reset`, `stems/hintmask/counter`), then call `apply` to transform outlines from font units to 26.6 pixels using `PSH_Globals`.
- **Risks:** Open/close sequencing is mandatory but mostly unchecked at call sites; several recorder methods are `void` (errors deferred to `close`), so invalid hint streams can fail late; ghost-stem conventions (`-20/-21`) are easy to mishandle.
- **Study notes:** Trace where `get_t1_funcs/get_t2_funcs` are wired into Type1/CID/CFF drivers, then inspect concrete hinter implementation for validation/error propagation.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/sfnt.h`
- **Purpose:** High-level SFNT service contract: table loading, metrics, kerning, bitmap strikes, COLR/CPAL paint graph access, SVG doc lookup.
- **Important symbols/config:** Large callback typedef set and `SFNT_Interface` vtable; construction macro `FT_DEFINE_SFNT_INTERFACE(...)` fixes ABI field order.
- **Dependencies:** `ftdrv.h`, `tttypes.h`, `wofftypes.h`; tightly coupled to `TT_Face` internals and stream/table loaders.
- **Integration role:** Main TrueType/OpenType/CFF-in-SFNT drivers delegate almost all table IO and optional feature handling through this interface.
- **Risks:** Interface evolution is sensitive; comments record historical field renames/order changes. Any mismatch in macro argument order vs struct fields can silently miswire callbacks. Mixed `FT_Error` and `FT_Bool` return styles require careful caller handling.
- **Study notes:** Verify actual `SFNT_Interface` initializer in implementation and audit call chains for optional table guards (`COLR/CPAL/SVG/sbit/kern`).

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/svginterface.h`
- **Purpose:** Minimal internal service interface for OT-SVG module interaction with glyph slots.
- **Important symbols/config:** `Preset_Bitmap_Func` and `SVG_Interface { preset_slot }`.
- **Dependencies:** `ft2build.h`, public `freetype/otsvg.h`.
- **Integration role:** Lets a module preset/render/cache bitmap content for SVG glyphs via `FT_Module` + `FT_GlyphSlot`.
- **Risks:** Single-function interface means behavior (especially `cache` semantics) is concentrated and must stay consistent with slot lifecycle expectations.
- **Study notes:** Follow `preset_slot` implementation to understand when SVG rendering populates slot bitmaps versus deferred rendering.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/t1types.h`
- **Purpose:** Core internal data model for Type1/Type2/CID faces, encodings, MM blend data, and AFM kerning metadata.
- **Important symbols/config:** `T1_FontRec`, `PS_BlendRec` (`T1_MAX_MM_AXIS/DESIGNS` arrays), `T1_FaceRec`, `CID_FaceRec`, `AFM_FontInfoRec`; `pshinter` service pointer embedded in faces.
- **Dependencies:** `ftmm.h`, `pshints.h`, `ftserv.h`, `fthash.h`, `svpscmap.h`.
- **Integration role:** Backing storage for parsed Type1/CID programs, glyph names/charstrings/subrs, custom encodings, and multi-master interpolation state.
- **Risks:** Heavy manual ownership (`*_block`, arrays, hashes) and many typeless service pointers (`void*`/`const void*`) increase lifetime/type-safety risk; MM-related vectors/maps must stay dimension-consistent.
- **Study notes:** Map allocator/free paths for `subrs`, `glyph_names`, blend vectors, and AFM data; then check where `pshinter` is fetched and applied.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/tttypes.h`
- **Purpose:** Central internal TrueType/SFNT type system and `TT_FaceRec` definition, including optional feature state (variations, sbit, color, SVG, kerning tables).
- **Important symbols/config:** Core table structs (`SFNT_HeaderRec`, `TT_TableRec`, `TT_Name*`, sbit structs), loader function types, `TT_SbitTableType`, variation flags (`TT_FACE_FLAG_VAR_*`), and massive `TT_FaceRec`/`TT_LoaderRec`.
- **Dependencies:** `tttables.h`, `ftobjs.h`, `ftcolor.h`, `fttypes.h`; conditional fields gated by `TT_CONFIG_OPTION_GX_VAR_SUPPORT`, `TT_CONFIG_OPTION_BDF`, `TT_CONFIG_OPTION_EMBEDDED_BITMAPS`, `TT_CONFIG_OPTION_GPOS_KERNING`.
- **Integration role:** Shared face representation across TrueType/OpenType-TT/OpenType-CFF paths; SFNT service and glyph loader callbacks operate against this struct.
- **Risks:** Very high ABI/layout sensitivity; many optional compile-time branches alter struct shape; numerous raw pointers/offset tables demand strict bounds/ownership discipline for malformed fonts.
- **Study notes:** Prioritize `TT_FaceRec` field lifecycle by load stage (init face, load common tables, optional tables, glyph load path) and correlate each pointer field with its loader/free function.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/internal/wofftypes.h`
- **Purpose:** Internal metadata structs for WOFF/WOFF2 headers, table directory entries, TTC metadata, and WOFF2 glyf-transform reconstruction helpers.
- **Important symbols/config:** `WOFF_HeaderRec`, `WOFF_TableRec`, `WOFF2_HeaderRec`, `WOFF2_TableRec`, `WOFF2_InfoRec`, `WOFF2_SubstreamRec`, `WOFF2_PointRec`.
- **Dependencies:** `tttables.h`, `ftobjs.h`; designed to feed SFNT reconstruction pipeline.
- **Integration role:** Provides parsed container metadata needed to rebuild/validate an SFNT stream from compressed WOFF/WOFF2 input before normal SFNT loaders run.
- **Risks:** Multiple size/offset fields (`length`, `totalSfntSize`, `actual_sfnt_size`, per-table src/dst offsets) create overflow and consistency-check hotspots; TTC-in-WOFF2 adds index indirection complexity.
- **Study notes:** Review validation logic around offset arithmetic and transformed `glyf/loca/head` reconstruction, especially `WOFF2_InfoRec` invariants.

