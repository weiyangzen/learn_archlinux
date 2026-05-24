## `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_demo.cpp` (chunk 1/2)

### Purpose
This chunk is the front half of Dear ImGui’s demo source (`v1.88`), used as an executable reference for API usage patterns, widget behavior, layout systems, popups, and especially table APIs. In Qt’s `qtbase` manual RHI test tree, it serves as vendor demo code rather than product logic.

### Important symbols and configuration
- `ImGui::ShowDemoWindow(bool* p_open)`: main entry point; wires feature menus, debug tools, and all demo sections.
- `ImGui::ShowUserGuide()`: inline interaction cheat-sheet (keyboard/mouse/nav usage).
- Demo helper globals/macros:
  - `GImGuiDemoMarkerCallback`, `GImGuiDemoMarkerCallbackUserData`
  - `IMGUI_DEMO_MARKER(section)` for external section tracking/integration.
- Compile-time gates:
  - `#ifndef IMGUI_DISABLE`
  - `#if !defined(IMGUI_DISABLE_DEMO_WINDOWS)` (can compile out demo windows entirely).
  - `#ifndef IMGUI_DISABLE_DEBUG_TOOLS` (gates metrics/debug tools menu entries).
- Platform/compiler compatibility shims:
  - `_CRT_SECURE_NO_WARNINGS`, `snprintf/vsnprintf` remaps on MSVC.
  - Warning suppressions for MSVC/Clang/GCC.
  - `IM_PRId64`, `IM_PRIu64` formatting macros.
  - `IM_NEWLINE` platform newline macro.
- Local utility macros/functions:
  - `IM_MIN`, `IM_MAX`, `IM_CLAMP`
  - `HelpMarker()` tooltip helper
  - `PushStyleCompact()/PopStyleCompact()` for dense controls in table demos.

### Dependencies
- Core dependency: `imgui.h` public API only (demo intentionally avoids internals).
- C/C++ stdlib headers for formatting/math/string/memory operations.
- Strong runtime dependency on a valid ImGui context (`IM_ASSERT(GetCurrentContext()!=NULL)`).
- Uses backend capability flags indirectly via `ImGuiIO::BackendFlags` display and behavior docs.

### Integration role
- Acts as an API cookbook and behavior baseline for:
  - Widgets (input, sliders, colors, selectables, tabs, DnD, status queries)
  - Layout/scrolling/clipping patterns
  - Popup/modal/context-menu flows
  - Advanced tables configuration (sizing, borders, reorder, hide, scroll, nesting, sorting scaffolding).
- In this repo path (`tests/manual/rhi/shared/...`), likely used to validate renderer/backend behavior and provide manual exploratory test coverage for ImGui integration across RHI backends.

### Risks and caveats
- Heavy use of `static` local state is intentional for demo UX, but non-reentrant/non-thread-safe.
- Warning suppressions are broad; acceptable for demo vendored code but can mask issues if treated as production style.
- Contains legacy/C-style constructs (`sprintf`, raw buffers, function pointers, `qsort`-style comparator patterns).
- Large monolithic demo logic can increase compile/link cost (file itself comments on this and splits large sections).
- Interaction assumptions depend on backend flags and font setup (e.g., CJK/UTF-8 display quality).
- Chunk ends mid-`Sorting` section; full sorting flow and later sections are not visible in this partial view.

### Study notes
- Good reference for canonical ImGui idioms:
  - ID stack discipline (`PushID/PopID`)
  - `Begin*/End*` pairing patterns
  - per-widget flag toggling and “live config” UIs
  - table APIs (`TableSetupColumn`, `TableHeadersRow`, clipping, freeze, sizing policies).
- For practical adoption, copy patterns but move state out of static locals into app/model state.
- If minimizing binary or debug surface, prefer `IMGUI_DISABLE_DEMO_WINDOWS` over deleting file.
