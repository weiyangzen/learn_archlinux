## `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui.h` (chunk 1/2)

### Purpose
This chunk is the main public API header for Dear ImGui `v1.88`, vendored into Qt’s manual RHI test tree. It defines compile-time config hooks, core public types, the large `ImGui::` API surface, enums/flags, utility containers/helpers, draw API types, style/IO state structs, and the start of font configuration types.

### Important symbols and configuration
- Version/ABI checks: `IMGUI_VERSION`, `IMGUI_VERSION_NUM`, `IMGUI_CHECKVERSION()`.
- Config inclusion chain: `IMGUI_USER_CONFIG`, `imconfig.h`, `IMGUI_DISABLE`.
- Export/assert/format macros: `IMGUI_API`, `IM_ASSERT`, `IM_FMTARGS`, `IM_FMTLIST`.
- Core scalar and vector types: `ImVec2`, `ImVec4`, `ImGuiID`, `ImTextureID`, `ImDrawIdx`, `ImWchar`.
- Main lifecycle API: `CreateContext`, `DestroyContext`, `NewFrame`, `Render`, `GetDrawData`.
- UI/state APIs: windows, widgets, tables, drag/drop, input query, styling stacks, logging, clipboard, ini load/save.
- Major state structs: `ImGuiStyle`, `ImGuiIO`, `ImGuiInputTextCallbackData`, `ImGuiPayload`, `ImGuiTableSortSpecs`.
- Internal-ish helper container exposed publicly: `ImVector<T>` (raw-memory semantics, no automatic ctor/dtor behavior).
- Draw pipeline structs: `ImDrawCmd`, `ImDrawVert`, `ImDrawList`, `ImDrawData`.
- Extensive flag enums: `ImGuiWindowFlags_`, `ImGuiInputTextFlags_`, `ImGuiTableFlags_`, `ImGuiColorEditFlags_`, etc.
- Chunk ends during `ImFontConfig` declaration (font API section continues in chunk 2).

### Dependencies
- Standard C headers: `<float.h>`, `<stdarg.h>`, `<stddef.h>`, `<string.h>`, optional `<assert.h>`.
- Compile-time dependence on backend integration via `ImGuiIO` function pointers and backend flags.
- Runtime dependence on renderer/platform backends honoring `ImDrawData`, key/mouse event APIs, cursor/clipboard/IME hooks.

### Integration role in repo
This header is the contract between Qt’s manual RHI ImGui test code and the vendored Dear ImGui implementation/backends. It controls how test code builds UI, feeds input events, and consumes draw command lists for rendering.

### Risks and caveats
- ABI/API drift risk: this is pinned to 1.88; mixing with other ImGui versions can break.
- Config mismatch risk: `ImTextureID`, `ImDrawIdx`, `IMGUI_USE_WCHAR32`, and user config macros must match all translation units/backends.
- Legacy/obsolete paths are present (`IMGUI_DISABLE_OBSOLETE_*` guards); migration mistakes can create subtle behavior differences.
- `ImVector` raw-copy semantics can cause lifetime bugs if treated like `std::vector` for non-trivial types.
- Input system transition notes (legacy key arrays vs `AddKeyEvent`) indicate compatibility pitfalls in backend code.

### Study notes
- Read this with `imgui.cpp` to map declarations to behavior and lifecycle rules.
- Pay close attention to comments documenting begin/end pairing conventions and exceptions (`Begin/End`, `BeginChild/EndChild`).
- For backend work, focus on `ImGuiIO` input queue APIs, backend flags, and `ImDrawData` consumption.
- For feature usage, table and popup sections include critical call-order constraints that are easy to misuse.
