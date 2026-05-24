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
