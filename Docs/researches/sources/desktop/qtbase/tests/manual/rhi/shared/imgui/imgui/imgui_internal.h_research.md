# Research: sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_internal.h

Source group: `group-017309-810afd0ade86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui_internal.h`

### Purpose
Internal Dear ImGui v1.88 header exposing non-public engine internals: core state (`ImGuiContext`), window/layout internals, input/event pipeline, navigation, tables/tabs/clipper, draw-list shared data, settings serialization, debug hooks, and many low-level helpers. It is intended for ImGui core and advanced extensions, not stable user API.

### Important symbols and configuration
- Global/internal context:
  - `GImGui` implicit context pointer.
  - `ImGuiContext` is the central runtime state object (windows, IDs, nav, drag-drop, tables, logging, settings, debug).
- Core internal data structures:
  - `ImGuiWindow`, `ImGuiWindowTempData`, `ImGuiLastItemData`, `ImGuiNextWindowData`, `ImGuiNextItemData`.
  - `ImGuiInputTextState`, `ImGuiPopupData`, `ImGuiNavItemData`.
  - `ImGuiTable`, `ImGuiTableColumn`, `ImGuiTableTempData`, `ImGuiTabBar`, `ImGuiTabItem`.
  - Helpers: `ImRect`, `ImBitArray`, `ImBitVector`, `ImPool`, `ImChunkStream`, `ImSpan`.
- Internal APIs (namespace `ImGui`):
  - Window/focus/navigation internals (`FocusWindow`, `NavMoveRequest*`, `SetNavID`, etc.).
  - Item registration/layout internals (`ItemAdd`, `ItemSize`, `SetLastItemData`).
  - Table/tab internals (`BeginTableEx`, `TableUpdateLayout`, `TabItemEx`).
  - Rendering helpers (`RenderText*`, `RenderFrame*`, `RenderNavHighlight`, etc.).
- Key compile-time switches/macros:
  - `IMGUI_DEFINE_MATH_OPERATORS` enables internal `ImVec2/ImVec4` operators.
  - `IMGUI_ENABLE_STB_TRUETYPE` defaulted unless `IMGUI_ENABLE_FREETYPE`.
  - `IMGUI_ENABLE_SSE` auto-enabled for x86/x64 unless disabled.
  - `IMGUI_DISABLE_*` feature switches (file/maths/format/test-engine/obsolete).
  - Debug and diagnostics: `IMGUI_DEBUG_PRINTF`, `IMGUI_DEBUG_LOG*`, `IM_DEBUG_BREAK`, `IM_ASSERT_USER_ERROR`.

### Dependencies
- Public ImGui API/types via `imgui.h`.
- C/C++ runtime headers: `stdio.h`, `stdlib.h`, `math.h`, `limits.h`.
- Optional SIMD intrinsics: `<immintrin.h>`.
- Embedded stb text edit through `imstb_textedit.h` (under `ImStb` namespace with configured macros).
- Relies on many ImGui core types declared/defined elsewhere (`ImVector`, `ImGuiStorage`, `ImDrawList`, `ImFontAtlas`, etc.).

### Integration role in this repository
- Located under Qt `qtbase/tests/manual/rhi/shared/imgui/...`, so this is vendored third-party UI internals used by manual RHI test tooling.
- Acts as a bridge layer allowing the test app and ImGui core compilation units to share internal declarations/macros.
- Supports advanced debug/test workflows (metrics/debug windows, optional test engine hooks) likely useful in manual graphics backend validation.

### Risks
- Forward-compatibility explicitly not guaranteed; internal fields/flags/functions can change across ImGui versions.
- High coupling: direct use of internals in local code can break on vendor updates.
- Macro/config mismatch risk across translation units (e.g., SSE/math/file-function/test-engine defines).
- ABI/layout sensitivity: many structs are large, packed with assumptions (`memset` init, bitfields, enum extension ranges).
- Legacy/obsolete compatibility sections can hide technical debt if downstream code depends on deprecated paths.

### Study notes
- Treat this file as a map of ImGui subsystems; follow section indices to corresponding `.cpp` implementations.
- For extension work, first trace:
  - Item lifecycle: `ItemAdd` → `LastItemData` flags.
  - Focus/nav flow: `NavMoveRequest*`, `SetNavID`, `ActiveId/NavId` fields.
  - Table pipeline: `BeginTableEx` + `TableUpdateLayout` + sort/settings helpers.
- Prefer using public `imgui.h` APIs unless a concrete internal hook is required.
- If patching, isolate changes and pin ImGui version to reduce upgrade breakage.

