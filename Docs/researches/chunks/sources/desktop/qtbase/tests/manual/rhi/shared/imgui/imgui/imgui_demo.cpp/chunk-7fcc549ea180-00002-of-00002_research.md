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
