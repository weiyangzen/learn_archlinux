# Research: sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui.h/chunk-a7c0d74576c4-00001-of-00002_research.md` |
| 2 | 262144-297473 | `Docs/researches/chunks/sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui.h/chunk-a7c0d74576c4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a7c0d74576c4-00001-of-00002`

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

### Chunk 2: `chunk-a7c0d74576c4-00002-of-00002`

## `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui/imgui.h` (chunk `...00002-of-00002`)

### Purpose
This chunk defines Dear ImGui’s public API/types for:
- Font loading, atlas building, glyph metadata, and text rendering (`ImFontConfig`, `ImFontGlyph`, `ImFontAtlas`, `ImFont`).
- Platform viewport and IME handoff structs (`ImGuiViewport`, `ImGuiPlatformImeData`).
- Backward-compatibility layer for obsolete APIs/macros/types.

It is the “integration surface” between application code, renderer/backend code, and optional font builder implementations.

### Important symbols and configuration
- `ImFontConfig`: per-font build config (builder flags, rasterizer multiplier, ellipsis override, destination font pointer).
- `ImFontGlyph`: packed glyph runtime data (`Codepoint`, UVs, bounds, `AdvanceX`, visibility/color flags).
- `ImFontGlyphRangesBuilder`: bitset-based Unicode usage collector with `AddText()`, `AddRanges()`, `BuildRanges()`.
- `ImFontAtlas`:
  - Input APIs: `AddFont*` variants (file, memory, compressed TTF/base85).
  - Build/output APIs: `Build()`, `GetTexDataAsAlpha8()`, `GetTexDataAsRGBA32()`, `SetTexID()`.
  - Tuning/flags: `ImFontAtlasFlags_*`, `TexDesiredWidth`, `TexGlyphPadding`, custom rect APIs.
  - Lifetime/state: `ClearInputData()`, `ClearTexData()`, `ClearFonts()`, `Clear()`, `Locked`, `TexReady`.
- `ImFont`: runtime lookup/render path (`FindGlyph*`, `CalcTextSizeA`, `RenderText`, lookup-table maintenance).
- `ImGuiViewportFlags_`, `ImGuiViewport`: platform window/work-area coordinates and native handle passthrough.
- Obsolete compatibility gates:
  - `#ifndef IMGUI_DISABLE_OBSOLETE_FUNCTIONS`
  - `#ifndef IMGUI_DISABLE_OBSOLETE_KEYIO`
  - macro rename bridge: `IMGUI_DISABLE_METRICS_WINDOW` -> `IMGUI_DISABLE_DEBUG_TOOLS`.

### Dependencies
- Internal ImGui core types/macros: `ImVector`, `ImVec2/ImVec4`, `ImWchar`, `ImTextureID`, `ImDrawList`, `ImGuiMouseCursor`, `ImGuiDataType`, `IM_ASSERT`, `IMGUI_API`, constants like `IM_UNICODE_CODEPOINT_MAX`.
- External font rasterizer backend via `ImFontBuilderIO` (default stb_truetype; optional FreeType via `IMGUI_ENABLE_FREETYPE`).
- C/C++ standard memory ops (`memset`) and compile-toolchain conditionals (`__clang__`, `__GNUC__`, `_MSC_VER`).

### Integration role
- Application code supplies font files/data and optional glyph ranges, then uploads atlas pixels to GPU and stores handle with `SetTexID`.
- Render backend consumes `ImTextureID` and draw commands expecting atlas UV/layout semantics defined here.
- Platform backend can consume viewport/IME structs for multi-window and text-input integration.
- Compatibility wrappers let older calling code compile while transitioning to newer API names/flags.

### Risks and pitfalls
- Ownership/lifetime hazards:
  - `AddFontFromMemoryTTF()` transfers ownership by default unless `FontDataOwnedByAtlas=false`.
  - `glyph_ranges` pointers are not deep-copied; caller must keep them alive until atlas build.
- Build-time mutation safety: `ImFontAtlas::Locked` implies modifications during frame can assert.
- Memory/perf tradeoff: `GetTexDataAsRGBA32()` may waste bandwidth if texture content is mostly alpha-only.
- Feature toggles can change behavior/capabilities (`NoMouseCursors`, `NoBakedLines`, obsolete-function disabling).
- Obsolete API use can mask migration debt; hard failures occur with some macro combinations.

### Study notes
- Track the full font pipeline: `AddFont*` -> `Build/GetTexData*` -> GPU upload -> `SetTexID` -> runtime text rendering.
- Focus on where “input config” ends and “runtime font data” begins (`ImFontConfig` vs `ImFont` fields).
- For migration audits, search for obsolete wrappers/types in downstream code and map to modern equivalents.
- For backend debugging, inspect `TexPixelsUseColors`, custom rect usage, and line/cursor atlas packing paths.
