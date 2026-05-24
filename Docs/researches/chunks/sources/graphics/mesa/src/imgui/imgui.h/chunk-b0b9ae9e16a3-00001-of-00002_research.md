## Chunk: `sources/graphics/mesa/src/imgui/imgui.h` (bytes `0-262144`, partial)

### Purpose
- Public C++ API header for Dear ImGui (`v1.92.8 WIP`) embedded in Mesa tree.
- Defines ABI-facing types, configuration macros, core function declarations, flags/enums, and foundational structs (`ImGuiStyle`, `ImGuiIO`, `ImVector`, etc.).
- Acts as the contract between app code, platform/renderer backends, and ImGui core implementation (`imgui.cpp`/other `.cpp` units).

### Important symbols and configuration
- Version/feature macros:
  - `IMGUI_VERSION`, `IMGUI_VERSION_NUM`, `IMGUI_HAS_TABLE`, `IMGUI_HAS_TEXTURES`.
- Compile-time customization:
  - `IMGUI_USER_CONFIG`, `imconfig.h`, `IMGUI_DISABLE`.
  - `IMGUI_API`, `IMGUI_IMPL_API` for symbol export/import.
  - `IM_ASSERT`, `IMGUI_CHECKVERSION()`, `IM_FMTARGS/IM_FMTLIST`.
  - Math/type customization hooks: `IM_VEC2_CLASS_EXTRA`, `IM_VEC4_CLASS_EXTRA`, `IMGUI_USE_WCHAR32`.
- Texture API transition (notable in this chunk):
  - `ImTextureID` default is `ImU64`.
  - New `ImTextureRef` (can carry `ImTextureID` or `ImTextureData*`) for user-facing image APIs.
- Core public data types:
  - Scalars (`ImS8/ImU8/...`), IDs (`ImGuiID`), UTF char types (`ImWchar*`), vectors (`ImVec2/ImVec4`).
- Major API namespaces/structs shown:
  - `namespace ImGui` declarations for frame lifecycle, windows/widgets, input, tables, drag-drop, popups, logging, debug, allocators.
  - Large enum surface (`ImGuiWindowFlags_`, `ImGuiInputTextFlags_`, `ImGuiKey`, `ImGuiTableFlags_`, etc.).
  - `ImVector<T>` raw-memory vector helper.
  - `ImGuiStyle` (visual/behavior tuning) and beginning of `ImGuiIO` (runtime config/input plumbing).

### Dependencies
- Standard headers only in this slice: `<float.h>`, `<stdarg.h>`, `<stddef.h>`, `<string.h>`, and `<assert.h>` unless overridden.
- Depends on `imconfig.h` and optional user config include.
- Backends must implement/update behavior implied by flags like `ImGuiBackendFlags_RendererHasTextures`.

### Integration role
- Central integration boundary for:
  - Application code calling ImGui API.
  - Platform backend feeding input/events (`ImGuiIO::Add*Event`).
  - Renderer backend consuming draw data and texture refs.
- Encodes migration guidance in comments (1.92 font sizing changes, popup flag behavior changes, legacy API notes), which is critical for downstream compatibility.

### Risks and migration hotspots
- `ImTextureRef` migration can break legacy code assuming `ImTextureID` in image/draw calls.
- `ImTextureID_Invalid` default reverted to `0`; custom backends using `0` as valid must override.
- `Begin/End` and `BeginChild/EndChild` invariant still strict despite `Begin*` false returns.
- `ImVector` does not run constructors/destructors automatically; misuse with non-trivial types is dangerous.
- Many obsolete aliases are compatibility shims; future cleanup may remove them.
- Input/popup semantics changed across recent 1.92.x notes (especially popup mouse button defaults).

### Study notes
- Treat comments as normative migration documentation, not just usage tips.
- Cross-read with `imgui.cpp` “API BREAKING CHANGES” and backend docs for texture/input flag upgrades.
- For consumers, prioritize understanding:
  - frame lifecycle (`NewFrame`/`Render`),
  - ID stack rules,
  - input routing (`Shortcut`, `ImGuiInputFlags_`),
  - table model (`BeginTable` + sort specs contract).
