# Research: sources/graphics/mesa/src/imgui/imgui_internal.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/imgui/imgui_internal.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/imgui/imgui_internal.h/chunk-628889fc85bb-00001-of-00002_research.md` |
| 2 | 262144-303481 | `Docs/researches/chunks/sources/graphics/mesa/src/imgui/imgui_internal.h/chunk-628889fc85bb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-628889fc85bb-00001-of-00002`

## `sources/graphics/mesa/src/imgui/imgui_internal.h` (CHUNK 1/2)

- **Purpose:** Internal Dear ImGui contract (`v1.92.8 WIP`) for core runtime state, helper utilities, private enums/flags, and non-public APIs used by `imgui.cpp` and internal widget subsystems.
- **Scope in this chunk:** Header setup, portability/compiler macros, generic helpers, core internal data structures, input/nav/multiselect internals, window/table/tab/context structs, and the beginning of private `ImGui::` APIs.

### Important symbols/configuration
- `GImGui`: global implicit context pointer, central to almost every inline/internal access path.
- Build/config switches: `IMGUI_DISABLE`, `IMGUI_ENABLE_FREETYPE`, `IMGUI_ENABLE_STB_TRUETYPE`, `IMGUI_DISABLE_DEFAULT_*`, `IMGUI_DISABLE_FILE_FUNCTIONS`, `IMGUI_DEFINE_MATH_OPERATORS`.
- CPU feature toggles: `IMGUI_ENABLE_SSE`, `IMGUI_ENABLE_SSE4_2`, `IMGUI_ENABLE_SSE4_2_CRC` with Emscripten guard.
- Debug and safety macros: `IM_ASSERT_PARANOID`, `IM_DEBUG_BREAK`, `IMGUI_DEBUG_LOG_*`, `IM_ASSERT_USER_ERROR*`.
- Internal flag extensions: many `*Private_` enums (item/button/input/nav/hover/combo/slider/tree/etc.), signaling private behavior not stable as public API.
- Core containers/helpers: `ImBitArray`, `ImBitVector`, `ImSpan`, `ImSpanAllocator`, `ImStableVector`, `ImPool`, `ImChunkStream`, `ImGuiTextIndex`.
- Major state structs: `ImGuiContext`, `ImGuiWindowTempData`, `ImGuiWindow`, `ImGuiTable`, `ImGuiTabBar`, `ImGuiInputTextState`, `ImGuiViewportP`.
- Key routing/ownership model: `ImGuiKeyOwnerData`, `ImGuiKeyRoutingData`, `ImGuiKeyRoutingTable`, `ImGuiInputFlagsPrivate_`.

### Dependencies
- Depends on public `imgui.h` types/enums and many C/C++ runtime headers (`stdio`, `stdlib`, `math`, `limits`).
- Optional SIMD intrinsics (`immintrin.h`, `nmmintrin.h`).
- Integrates with `stb_textedit` via `IMSTB_TEXTEDIT_*` defines and `ImStbTexteditState`.
- File I/O abstraction via `ImFile*` wrappers with compile-time null implementations when file functions are disabled.

### Integration role in repository
- Acts as the **internal ABI** for Dear ImGui sources vendored under Mesa tree.
- Centralizes cross-cutting behavior for windows, input, navigation, tables, popups, settings, localization, logging, and debug tools.
- Defines the internal runtime model that downstream platform/render backends and higher-level widget code rely on indirectly.

### Risks / maintenance concerns
- Explicitly non-forward-compatible; downstream code using this header directly is fragile across ImGui upgrades.
- Dense macro/flag surface can create subtle behavior shifts from compile options alone.
- Heavy reliance on global mutable context (`GImGui`) complicates reentrancy and multi-context correctness.
- Internal packed fields/bitfields and low-level memory tricks (`memset`, placement new, typed aliasing patterns) increase portability/debug risk.
- Input ownership/routing is marked experimental in places; behavior can evolve and break assumptions.
- Mixed “obsolete/legacy + new” paths (old columns API, renamed flags) increase migration complexity.

### Study notes for next pass
- Track how `ImGuiContext` fields are consumed in `imgui.cpp` frame lifecycle (`NewFrame`/`EndFrame`/`Render`).
- Follow private API call chains for: input routing, nav move resolution, table layout/update, popup placement.
- Pay attention to experimental areas: refresh policies, typing-select, multi-select, key ownership/routing.
- In chunk 2, expect continuation of private API declarations and likely font-atlas/test-engine internals listed in file index.

### Chunk 2: `chunk-628889fc85bb-00002-of-00002`

## File: `sources/graphics/mesa/src/imgui/imgui_internal.h` (CHUNK `chunk-628889fc85bb-00002-of-00002`)

- **Purpose in this chunk**
  - Declares a large set of Dear ImGui internal APIs for table/tab internals, rendering helpers, widget low-level behavior, input/data-type plumbing, debug/error tooling, and font-atlas backend/build pipeline.
  - Defines backend-extensible font loading (`ImFontLoader`) and internal incremental font-atlas packing/build structures (`ImFontAtlasBuilder`, rect-id helpers).
  - Ends with optional test-engine hooks/macros and compiler warning-pop epilogue, indicating this is the tail section of `imgui_internal.h`.

- **Important symbols and configuration**
  - Table internals: `BeginTableEx`, `TableUpdateLayout`, `TableSortSpecsBuild`, `TableBeginRow/Cell`, `TableGcCompact*`, settings APIs (`TableLoadSettings`, `TableSettingsFindByID`).
  - Tab bar internals: `BeginTabBarEx`, reorder/focus queue APIs, `TabItemEx`, sizing/background/label helpers.
  - Render internals: `RenderText*`, `RenderFrame*`, `RenderNavCursor`, shape helpers (`RenderArrow`, `RenderCheckMark`, etc.).
  - Widget behavior core: `ButtonBehavior`, `DragBehavior`, `SliderBehavior`, `SplitterBehavior`; templated `*BehaviorT` and scalar/checkbox helpers.
  - Input/data utilities: `InputTextEx`, `TempInput*`, `DataType*` family for formatting/comparison/clamp/parse.
  - Error/debug APIs: `ErrorRecovery*`, `DebugNode*`, `DebugLocateItem*`, debug draw helpers.
  - Font system:
    - `ImFontLoader` function-pointer vtable-like contract.
    - `ImFontAtlasRectId_*` masks/shifts + `ImFontAtlasRectEntry` indirection/free-list model.
    - `ImFontAtlasBuilder` state for rect packing, baked glyph cache, texture sizing/compaction/discard.
    - Build/update/texture block APIs (`ImFontAtlasBuild*`, `ImFontAtlasTexture*`, `ImFontAtlasPack*`).
  - Feature flags and compatibility gates:
    - `IMGUI_DISABLE_OBSOLETE_FUNCTIONS`, `IMGUI_ENABLE_STB_TRUETYPE`, `IMGUI_DISABLE_DEBUG_TOOLS`, `IMGUI_ENABLE_TEST_ENGINE`, `IMGUI_DISABLE`.
    - Size constants: `IMGUI_FONT_SIZE_MAX`, `IMGUI_FONT_SIZE_THRESHOLD_FOR_LOADADVANCEXONLYMODE`.

- **Dependencies and coupling**
  - Heavily coupled to core ImGui internals: `ImGuiContext` (`GImGui`), `ImGuiTable`, `ImGuiTabBar`, `ImGuiWindow`, `ImDrawList`, font structs, storage containers (`ImVector`, `ImStableVector`, `ImGuiStorage`).
  - Uses stb rectpack via opaque type bridge (`stbrp_context_opaque`, `stbrp_node_im`) to avoid exposing stb headers publicly.
  - Test hook macros depend on runtime context flag `g.TestEngineHookItems`.

- **Integration role**
  - Serves as the internal contract between implementation units (`imgui.cpp`, widgets/tables/font files, backend adapters, optional test engine).
  - Enables pluggable font backends and incremental atlas maintenance while keeping public API narrower.
  - Provides central low-level primitives reused by higher-level widgets and layout systems.

- **Risks / maintenance concerns**
  - Explicitly unstable internal APIs (“not for public consumption” warning on render helpers); external use risks breakage across ImGui updates.
  - Bitfield/mask-based atlas rect IDs are correctness-sensitive; misuse can create stale-ID or free-list corruption bugs.
  - Many compile-time feature paths increase behavior variance and testing surface.
  - Global context/shared mutable state implies non-thread-safe expectations unless externally serialized.
  - Large surface area of debug/error/test hooks can drift if not kept in sync with core lifecycle invariants.

- **Study notes**
  - For behavior tracing, map declarations here to definitions in table/tab/widget/font implementation `.cpp` files and follow call chains from high-level public APIs.
  - Pay attention to conditional-compilation branches when auditing behavior differences between builds.
  - Font-atlas section is key for renderer-texture integration: start with `ImFontAtlasBuildMain`, then `ImFontAtlasTexture*`, then `ImFontAtlasPack*` lifecycle.
