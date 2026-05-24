# Research: sources/gaming/wine/dlls/dwrite/font.c

Source group: `group-018802-e1a878795d29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dwrite/font.c`

**Purpose**
- Core Wine DirectWrite font layer implementation: font files/loaders, font faces, families, collections, font sets/builders, glyph run analysis, and color glyph enumeration.
- Bridges COM-facing DWrite APIs (`IDWriteFont*`, `IDWriteFontFace*`, `IDWriteFontSet*`, etc.) to OpenType parsing helpers and Unix backend rasterization/shaping calls.

**Important symbols / configuration**
- Table tags/constants: `MS_HEAD_TAG`, `MS_OS2_TAG`, `MS_CMAP_TAG`, `MS_NAME_TAG`, `MS_VDMX_TAG`, `MS_GASP_TAG`, `MS_CPAL_TAG`, `MS_COLR_TAG`.
- Rendering thresholds: `RECOMMENDED_OUTLINE_AA_THRESHOLD=100`, `RECOMMENDED_OUTLINE_A_THRESHOLD=350`, `RECOMMENDED_NATURAL_PPEM=20`.
- Glyph cache:
  - Keyed by `{size, glyph, mode}` (`struct cache_key`), MRU + RB-tree.
  - Max size default `0x8000` bytes (`fontface_cache_init`).
  - Cached values include advance, bbox, bitmap, contour presence.
- Heavy COM vtables:
  - `dwritefontfacevtbl`, `dwritefontvtbl`, `fontfamilyvtbl`, `fontcollectionvtbl`, `fontsetvtbl`, `fontsetbuildervtbl`, loader/file stream vtables.
- Core structs:
  - Metadata/data: `dwrite_font_data`, `dwrite_fontfamily_data`, `dwrite_fontcollection`.
  - Runtime face/rendering: `dwrite_fontface`, `dwrite_glyphrunanalysis`, `dwrite_colorglyphenum`.
  - Storage/loaders: `dwrite_fontfile`, local/in-memory file loader/stream structs.
- Name differentiation logic:
  - Tokenization and pattern matching (`font_extract_weight/stretch/style`, `font_apply_differentiation_rules`) to normalize WWS family/face names.
- Simulation expansion:
  - Synthetic bold/oblique generation per family (`fontfamily_add_bold_simulated_face`, `fontfamily_add_oblique_simulated_face`).

**Dependencies**
- Internal modules: `dwrite_private.h`, `unixlib.h`, many `opentype_*` helpers, shaping cache (`create_scriptshaping_cache`).
- Unix backend RPC-style calls via `UNIX_CALL(...)` for glyph metrics/bitmap/outline/font object lifecycle.
- Windows APIs: registry (`Reg*`), file mapping (`CreateFileMappingW`, `MapViewOfFile`), `SystemParametersInfoW`, file metadata.
- COM and DirectWrite interfaces through Wine’s implementation patterns (`QueryInterface/AddRef/Release`, `CONTAINING_RECORD`, interlocked refs).

**Integration role**
- Acts as the central “object model + glue” for DWrite in Wine:
  - Builds collections from enumerators/font sets/system/EUDC sources.
  - Creates and caches font faces used by layout/render paths.
  - Supplies glyph metrics, outlines, kerning, rendering recommendations.
  - Produces texture data via `IDWriteGlyphRunAnalysis`.
  - Supports color glyph layer enumeration (`COLR/CPAL` path).
  - Exposes font resources/references/set abstractions for newer DWrite APIs.

**Risks / gaps**
- Many API stubs and `FIXME`/`E_NOTIMPL` paths:
  - Variable font variation APIs, glyph image data APIs, locality/download APIs, many font-set filtering/index APIs.
- Partial transform/sideways support:
  - Multiple methods log unsupported transform/sideways behavior; can diverge from native DWrite.
- Cache behavior:
  - Float used in cache key (`size`) can cause subtle key mismatch behavior.
  - Eviction removes only one MRU-tail entry per insertion; large entries near limit may stress churn.
- Potential correctness edge cases:
  - Name parsing heuristics may misclassify uncommon family naming.
  - Several methods return fallback/local defaults for locality/network-related semantics.
- Concurrency:
  - Uses critical sections around face cache/metrics paths, but behavior depends on backend call safety and object lifecycle ordering.

**Study notes**
- Best reading order:
  1. `create_fontface` and `dwritefontface_*` methods (runtime behavior).
  2. Cache functions (`fontface_get_cache_entry`, advance/bbox/bitmap paths).
  3. Collection/family/font construction (`create_font_collection_from_set`, `collection_add_font_entry`, `create_fontfamily`, `create_font`).
  4. Glyph analysis/color run paths (`create_glyphrunanalysis`, `glyphrunanalysis_render`, `create_colorglyphenum`).
  5. Loader implementations (local/in-memory stream lifecycles).
- Focus on how `opentype_*` parsing and `UNIX_CALL` backend raster/shaping split responsibilities.
- Track ownership carefully: many objects share underlying file/strings via explicit AddRef/Release and lazy table contexts.

