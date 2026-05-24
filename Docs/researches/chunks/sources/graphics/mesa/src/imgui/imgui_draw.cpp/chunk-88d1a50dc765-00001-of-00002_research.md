## `sources/graphics/mesa/src/imgui/imgui_draw.cpp` (chunk `0-262144`, partial)

### Purpose
Core Dear ImGui rendering implementation layer for:
- style presets (`Dark/Classic/Light`),
- `ImDrawList` command/index/vertex generation for 2D primitives and text,
- concave polygon triangulation (`ImTriangulator`),
- draw-list channel splitting/merging (`ImDrawListSplitter`),
- `ImDrawData` finalization helpers,
- font atlas + texture lifecycle (dynamic glyph baking, packing, upload queueing),
- stb_truetype backend integration and glyph range helpers.

This chunk is the first half of the file and ends mid text-classifier utilities.

### Important symbols/configuration
- Build/config gates:
  - `IMGUI_ENABLE_STB_TRUETYPE`, `IMGUI_ENABLE_FREETYPE`
  - `IMGUI_DISABLE_STB_TRUETYPE_IMPLEMENTATION`, `IMGUI_DISABLE_STB_RECT_PACK_IMPLEMENTATION`
  - `IMGUI_DISABLE_DEFAULT_FONT`, `IMGUI_DISABLE_OBSOLETE_FUNCTIONS`
  - `IMGUI_STB_NAMESPACE`, `IMGUI_STB_*_FILENAME`
- Draw command internals:
  - `ImDrawCmd_HeaderCompare/HeaderCopy`, `ImDrawCmd_AreSequentialIdxOffset`
  - `ImDrawList::_OnChangedClipRect/_OnChangedTexture/_OnChangedVtxOffset`
  - `PrimReserve/PrimUnreserve/PrimRect/PrimRectUV/PrimQuadUV`
- Geometry tessellation:
  - circle/arc auto-segmentation via `CircleSegmentCounts`, `_CalcCircleAutoSegmentCount`, `_PathArcToFastEx`
  - AA line/poly fill paths (`AddPolyline`, `AddConvexPolyFilled`)
- Concave fill:
  - `ImTriangulator` ear-clipping, `AddConcavePolyFilled`
- Font/texture system:
  - `ImTextureData` status machine (`WantCreate/WantUpdates/WantDestroy/Destroyed`)
  - atlas pack/repack/grow (`ImFontAtlasPackAddRect`, `ImFontAtlasTextureRepack/Grow/Compact`)
  - dynamic baked font cache (`ImFontBaked`, `BakedPool`, `BakedMap`, discard GC)
  - lazy glyph loading path (`ImFontBaked_BuildLoadGlyph`, `FindGlyph`, fallback/ellipsis setup)

### Dependencies
- Internal ImGui APIs/types (`imgui.h`, `imgui_internal.h`), context/style/backend flags.
- Embedded stb libs (`imstb_rectpack.h`, `imstb_truetype.h`) with ImGui allocator/math hooks.
- Optional FreeType loader bridge (`misc/freetype/imgui_freetype.h`).
- C stdlib functions (`memcpy`, `memset`, `strlen`, file loading helpers through ImGui wrappers).

### Integration role
- Sits between high-level widgets and renderer backends:
  - Widgets emit draw primitives into `ImDrawList`.
  - `ImDrawData` aggregates validated command buffers for backend submission.
- Coordinates font/glyph demand loading with backend texture update capabilities:
  - legacy static-atlas path vs dynamic texture-update path (`ImGuiBackendFlags_RendererHasTextures`).
- Keeps active draw lists in sync when atlas texture references/UVs change.

### Risks / fragile areas
- Heavy reliance on low-level memory assumptions (`offsetof` asserts, `memcpy` on command headers/vectors).
- Subtle state coupling in draw command merging/splitting; mistakes can corrupt `IdxOffset`/command boundaries.
- Ear-clipping is `O(N^2)` and sensitive to degenerate/self-intersecting polygons.
- Font ownership pitfalls: `AddFontFromMemoryTTF` defaults to atlas-owned data; invalid ownership causes frees/crashes.
- Dynamic atlas churn (frequent repack/grow/discard) can create performance spikes and backend sync complexity.
- Threading is not generally safe for shared draw data (explicit note points to separate threaded rendering approach).

### Study notes
- Follow two core execution flows:
  1. **Frame draw flow**: `ImDrawList` state reset → primitive emission → command merge/split → `AddDrawListToDrawDataEx`.
  2. **Glyph flow**: `GetFontBaked`/`FindGlyph` → lazy load via font loader → pack rect → rasterize/convert/postprocess → queue upload.
- Key invariants worth tracking while reading:
  - draw list always expects a trailing usable draw command,
  - `_VtxWritePtr/_IdxWritePtr` must match buffer ends before finalization,
  - texture status transitions must be backend-acknowledged (`TexID/BackendUserData` consistency).
- Since this is chunk 1/2, remaining classifier/text-render helper details are incomplete here.
