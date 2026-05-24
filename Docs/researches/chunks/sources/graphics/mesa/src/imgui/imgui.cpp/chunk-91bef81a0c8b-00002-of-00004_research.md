## `sources/graphics/mesa/src/imgui/imgui.cpp` (chunk 2/4)

### Purpose
This chunk is the core runtime and rendering control layer of Dear ImGui: text/frame rendering helpers, context lifetime, per-frame state machine (`NewFrame`/`EndFrame`/`Render`), input-hover/active ID logic, window begin/end/layout/resize behavior, and font/texture update plumbing.

### Important Symbols and Configuration
- `FindRenderedTextEnd`, `RenderText*`, `RenderFrame*`, `RenderNavCursor`, `RenderMouseCursor`: low-level render helpers used by widgets/window decoration paths.
- `ImGuiContext` ctor + `Initialize`/`Shutdown`: initializes all global state, handlers, default viewport, key maps, platform callbacks, font atlas registration.
- `CreateContext`/`DestroyContext`, `GetCurrentContext`/`SetCurrentContext`: context ownership and switching around global `GImGui`.
- `SetActiveID`, `SetHoveredID`, `ItemHoverable`, `IsItemHovered`: central interaction state machine for hover/active transitions and delay rules.
- `UpdateHoveredWindowAndCaptureFlags`: computes `io.WantCaptureMouse`, `io.WantCaptureKeyboard`, click ownership, modal/popup blocking.
- Frame pipeline: `NewFrame` → input/events/nav/window GC/update → `EndFrame` finalization → `Render` draw list flattening and draw data output.
- Window pipeline: `Begin`/`End`, `BeginChildEx`/`EndChild`, `UpdateWindowManualResize`, `RenderWindowDecorations`, `RenderWindowTitleBarContents`.
- Next-window API staging: `SetNextWindowPos/Size/ContentSize/Scroll/Collapsed/BgAlpha/RefreshPolicy` via `g.NextWindowData`.
- Font/texture pipeline: `UpdateTexturesNewFrame/EndFrame`, `UpdateFontsNewFrame/EndFrame`, `RegisterFontAtlas`, `SetCurrentFont`, `UpdateCurrentFontSize`.

### Dependencies
- Heavy dependency on ImGui internals: `ImGuiContext`, `ImGuiWindow`, `ImDrawList`, `ImFont`, `ImFontAtlas`, `ImGuiIO`, `ImGuiPlatformIO`, tables/multiselect/nav subsystems.
- Uses platform callback hooks from `PlatformIO` (`clipboard`, `IME`, `open shell`) and backend feature flags (`RendererHasTextures`, `RendererHasVtxOffset`).
- Relies on draw/data types from `imgui_draw` side (atlas/texture/drawlist behavior) and settings handlers (`Window`, `Table`).
- Uses extensive compile-time feature switches (`IMGUI_DISABLE_DEBUG_TOOLS`, obsolete APIs, debug conflict flags, dock hooks).

### Integration Role
- This is the orchestration hub: converts raw IO + window/widget submissions into stable draw data for renderer backends.
- It defines contract boundaries for app integration:
- app drives `NewFrame`/UI calls/`Render`;
- backend consumes `GetDrawData()` + `PlatformIO.Textures`;
- platform/backend must clear userdata before `Shutdown` assertions.
- Multi-context support exists but is global-pointer based, so correct context switching is mandatory.

### Risks and Fragile Areas
- Global mutable `GImGui` means non-thread-safe usage unless caller strictly manages context/thread boundaries.
- Many comments flag legacy/transition code paths (`FIXME`, “legacy mess”, experimental refresh policy), so behavior may evolve.
- Hover/active logic has many edge-case gates (disabled items, popups, overlapping IDs, moving windows); custom widgets can easily violate invariants.
- `Begin`/`End` and `BeginChild`/`EndChild` pairing is strict; misuse triggers assertions and state corruption risk.
- Resize and scrollbar stabilization logic is complex; feedback loops are explicitly mitigated but still possible in dynamic layouts.
- Font/atlas sharing across contexts depends on consistent backend flags and atlas update discipline; misconfiguration can assert.
- Chunk ends mid-function (`UpdateCurrentFontSize`), so final font size assignment/continuation is not visible here.

### Study Notes
- Read this chunk as three major flows: interaction state (`HoveredId`/`ActiveId`), frame lifecycle, window lifecycle.
- Trace `Begin()` in order: find/create window → apply `NextWindowData` → sizing/position/scrollbars → decoration → clipping/state init.
- For debugging behavior bugs, inspect `NewFrame` state resets and `IsItemHovered`/`ItemHoverable` gates first.
- For rendering issues, follow `Render` path: viewport draw list init, window submission order, flattening, `_PopUnusedDrawCmd`.
- For integration checks, verify platform/backend callbacks and `BackendFlags` assumptions before blaming widget logic.
