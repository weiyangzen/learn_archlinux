# Research: sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_demo.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_demo.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_demo.cpp/chunk-7fcc549ea180-00001-of-00002_research.md` |
| 2 | 262144-407787 | `Docs/researches/chunks/sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_demo.cpp/chunk-7fcc549ea180-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7fcc549ea180-00001-of-00002`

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

### Chunk 2: `chunk-7fcc549ea180-00002-of-00002`

## `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_demo.cpp` (CHUNK `chunk-7fcc549ea180-00002-of-00002`)

### Purpose
This chunk is the second half of Dear ImGui demo code, focused on advanced widget usage patterns and mini “example apps” (tables, legacy columns, input/debug panels, style editor, console/log viewers, document tabs, custom rendering, layout/window behaviors).

### Important Symbols / Configuration
- Table demos:
  - `ImGuiTableFlags_*` combinations (`Sortable`, `SortMulti`, `ScrollX/Y`, sizing/padding/border flags, freeze rows/cols).
  - Sort flow via `ImGui::TableGetSortSpecs()`, `SpecsDirty`, and `qsort(...)` with `MyItem::CompareWithSortSpecs`.
  - Large-list performance via `ImGuiListClipper`.
- Legacy columns demo:
  - `ImGui::Columns()` API shown as deprecated in comments (prefer `BeginTable()`).
- Input/navigation diagnostics:
  - `ImGuiIO` inspection (`WantCaptureMouse`, keyboard state, nav state, mouse state).
  - `SetNextFrameWantCaptureMouse/Keyboard()` override demo.
- Tool windows:
  - `ImGui::ShowAboutWindow`, `ShowFontSelector`, `ShowStyleSelector`, `ShowStyleEditor`.
  - Style editing tabs: `Sizes`, `Colors`, `Fonts`, `Rendering`; export via clipboard/TTY logging.
- Example app structs:
  - `ExampleAppConsole`: command parsing, history, completion callback, filtered scrolling log.
  - `ExampleAppLog`: buffered log + line offsets + optional clipper.
  - `MyDocument` / `ExampleAppDocuments`: tabbed document model, dirty-state, save/close confirmation queue.
- Window behavior demos:
  - Auto-resize, constrained resize (`SetNextWindowSizeConstraints`), fullscreen/work-area, overlay corner anchoring, title ID semantics (`##`, `###`).
- Custom rendering:
  - `ImDrawList` primitives, gradient fills, canvas interaction, background/foreground draw lists.

### Dependencies
- Dear ImGui core API/types: `ImGui`, `ImGuiIO`, `ImGuiStyle`, `ImDrawList`, `ImGuiTextFilter`, `ImGuiListClipper`, tab/table/window/input enums/flags.
- C/C++ runtime utilities: `qsort`, `malloc/free`, `memcpy/memcmp`, `strlen`, `toupper`, `sprintf`, `vsnprintf`, varargs.
- Compile-time feature branches:
  - `#ifdef IMGUI_DISABLE_OBSOLETE_KEYIO`
  - `#ifdef IMGUI_DISABLE_*` and platform/compiler macro reporting in About window.
  - End-of-file stubbed no-op functions under `#else` when demo/ImGui is disabled.

### Integration Role
- Acts as a manual testbed and reference implementation for UI behaviors in the `qtbase` manual RHI test context.
- Demonstrates canonical integration patterns (stateful widgets, clipper usage, sorting, popup workflows, draw-list rendering) rather than app-specific business logic.

### Risks / Caveats
- Demo-oriented patterns, not always production-grade:
  - Extensive `static` local state (global-ish behavior, not thread-safe).
  - Manual memory ownership in `ExampleAppConsole` (`char*` vectors + `malloc/free`) can be error-prone if adapted carelessly.
  - `qsort` + global comparator context (`MyItem::s_current_sort_specs`) is simple but brittle in concurrent/reentrant use.
- Performance pitfalls are explicitly documented:
  - Clipper not directly compatible with filtered/non-random-access views without extra indexing.
  - Non-clipped multi-line rendering path is intentionally slow for comparison.
- Legacy API section may mislead if copied without noticing deprecation comments.

### Study Notes
- Reusable patterns to extract:
  - Table sorting pipeline (`SpecsDirty` gate + deferred resort triggers).
  - Efficient huge-list rendering with `ImGuiListClipper`.
  - Document-tab close queue with unsaved-change modal and `SetTabItemClosed()` flicker avoidance.
  - Text input completion/history callback structure.
  - Custom canvas interaction model (`InvisibleButton` + clip rect + manual pan/draw).
- This chunk is a partial view of one large file; symbol definitions like `MyItem`, helpers (`HelpMarker`, `PushStyleCompact`) are assumed to be in earlier portions.
