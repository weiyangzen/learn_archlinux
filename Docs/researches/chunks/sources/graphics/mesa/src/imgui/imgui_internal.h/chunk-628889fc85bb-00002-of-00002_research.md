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
