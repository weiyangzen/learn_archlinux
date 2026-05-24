# Research: sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ttnameid.h

Source group: `group-013907-1561f71d816e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/ttnameid.h`

- **Purpose:** Specification header of numeric IDs for SFNT/OpenType naming and encoding metadata: platform IDs, encoding IDs, language IDs, name IDs, and OS/2 Unicode-range bit masks.
- **Important symbols/configuration:**  
  - Platform/encoding families: `TT_PLATFORM_*`, `TT_APPLE_ID_*`, `TT_MAC_ID_*`, `TT_ISO_ID_*`, `TT_MS_ID_*`, `TT_ADOBE_ID_*`.  
  - Language IDs: large `TT_MAC_LANGID_*` and `TT_MS_LANGID_*` sets, including many legacy aliases.  
  - Name IDs: `TT_NAME_ID_*` (copyright, family/subfamily, PS name, typographic family, variation prefix, etc.).  
  - Unicode coverage bits: `TT_UCR_*` maps `OS/2.ulUnicodeRange1..4` bits to Unicode blocks.
- **Dependencies:** Uses FreeType base header conventions (`FT_BEGIN_HEADER`/`FT_END_HEADER`) and FreeType integer types indirectly via related APIs; no implementation code.
- **Integration role:** Central constant source for interpreting `'name'`, `'cmap'`, and `'OS/2'` table fields across FreeType consumers; enables stable parsing/branching by IDs instead of hardcoded literals.
- **Risks:**  
  - Heavy legacy/deprecated alias surface can cause duplicate/ambiguous mappings.  
  - Some names reflect historical terminology/spec snapshots; upstream spec drift is possible.  
  - Unicode-range bits indicate coarse block presence, not guaranteed full script support.
- **Study notes:** Treat as authoritative ID dictionary for parser logic; when adding new font-feature handling, verify whether modern IDs exist here versus legacy compatibility aliases.

## `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/tttables.h`

- **Purpose:** Public data-structure/API header for core SFNT table access in FreeType (spec-level structs + lookup/load helpers).
- **Important symbols/configuration:**  
  - Struct models: `TT_Header`, `TT_HoriHeader`, `TT_VertHeader`, `TT_OS2`, `TT_Postscript`, `TT_PCLT`, `TT_MaxProfile`.  
  - Table selector enum: `FT_Sfnt_Tag` (`FT_SFNT_HEAD`, `FT_SFNT_OS2`, etc.) with deprecated lowercase aliases.  
  - Access APIs: `FT_Get_Sfnt_Table`, `FT_Load_Sfnt_Table`, `FT_Sfnt_Table_Info`, `FT_Get_CMap_Language_ID`, `FT_Get_CMap_Format`.  
  - Notes on variable fonts (`MVAR`) indicate fields that can mutate after variation coordinate changes.
- **Dependencies:** Directly includes `freetype/freetype.h`; guarded against FreeType 1 header mix-ups via `#ifdef FREETYPE_H` error checks.
- **Integration role:** Bridge between FreeType face objects and raw/parsed SFNT table data; used by clients that need precise metadata/metrics beyond high-level glyph loading.
- **Risks:**  
  - Returned pointers from `FT_Get_Sfnt_Table` are face-owned and lifetime-bound; misuse after face destruction is unsafe.  
  - `FT_Load_Sfnt_Table` returns raw bytes; callers must manage size queries, allocation, and endian/packing concerns.  
  - Struct layout is API-defined but not suitable for binary file memcpy assumptions across architectures.
- **Study notes:** Prefer `FT_Get_Sfnt_Table` for parsed canonical structs; use `FT_Load_Sfnt_Table` for arbitrary/unparsed tables and directory/file views (`tag==0` or `tag==1` behavior).

## `sources/desktop/qtbase/src/3rdparty/freetype/include/freetype/tttags.h`

- **Purpose:** Defines 4-byte SFNT/OpenType table tag constants as `FT_MAKE_TAG(...)` macros.
- **Important symbols/configuration:**  
  - Core tags like `TTAG_head`, `TTAG_hhea`, `TTAG_hmtx`, `TTAG_cmap`, `TTAG_name`, `TTAG_OS2`, `TTAG_glyf`, `TTAG_GPOS`, `TTAG_GSUB`, `TTAG_fvar`, `TTAG_MVAR`, `TTAG_wOFF`, `TTAG_wOF2`.  
  - Includes both lowercase/uppercase tag forms where specs/filesystems historically differ (`TTAG_post` vs `TTAG_POST`, etc.).  
  - Legacy Mac-specific tags: `TTAG_0xA5kbd`, `TTAG_0xA5lst`.
- **Dependencies:** Includes `freetype/freetype.h` for `FT_MAKE_TAG`; same FreeType 1/2 include-order guard pattern as `tttables.h`.
- **Integration role:** Canonical tag constants passed to APIs such as `FT_Load_Sfnt_Table` and table-directory logic; avoids magic literals in table selection code.
- **Risks:**  
  - Case-sensitive tag confusion can cause silent table misses.  
  - Nonstandard/legacy tags may not exist in most fonts; callers must handle absence.  
  - Macro namespace is broad; potential collisions if wrapped poorly in external code.
- **Study notes:** Use these macros instead of manual tag construction to keep table access readable and spec-aligned; validate table existence via `FT_Sfnt_Table_Info`/error codes before parsing.

