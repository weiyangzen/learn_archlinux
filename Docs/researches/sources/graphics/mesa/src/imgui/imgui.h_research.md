# Research: sources/graphics/mesa/src/imgui/imgui.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/imgui/imgui.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/imgui/imgui.h/chunk-b0b9ae9e16a3-00001-of-00002_research.md` |
| 2 | 262144-424912 | `Docs/researches/chunks/sources/graphics/mesa/src/imgui/imgui.h/chunk-b0b9ae9e16a3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b0b9ae9e16a3-00001-of-00002`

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

### Chunk 2: `chunk-b0b9ae9e16a3-00002-of-00002`

## `sources/graphics/mesa/src/imgui/imgui.h` (chunk `b0b9ae9e16a3-00002-of-00002`)

### Purpose
This chunk defines most of Dear ImGui’s public low-level interfaces beyond core widgets: input state internals, text callbacks, storage helpers, multi-select, draw command pipeline, texture/font systems, viewport/platform IO, and legacy compatibility shims.

### Important symbols / configuration
- **Input/event API and state (`ImGuiIO`)**
  - Event queue entry points: `AddInputCharacter*`, `SetKeyEventNativeData`, `SetAppAcceptingEvents`, `ClearInput*`.
  - Output capture flags: `WantCaptureMouse/Keyboard`, `WantTextInput`, `WantSetMousePos`.
  - Large internal state block (mouse/key timing, click ownership, surrogate/input queues) is explicitly marked unstable.
- **Callback/data structs**
  - `ImGuiInputTextCallbackData`, `ImGuiSizeCallbackData`, `ImGuiPayload` define contract for text editing, resize constraints, drag-drop payload delivery.
- **Utility containers/helpers**
  - `ImGuiTextFilter`, `ImGuiTextBuffer`, `ImGuiStorage`, `ImGuiListClipper`, `ImGuiOnceUponAFrame`.
- **Math/color compile-time switches**
  - `IMGUI_DEFINE_MATH_OPERATORS` enables `ImVec2/ImVec4` operators.
  - Color packing macros (`IM_COL32_*`) vary with `IMGUI_USE_BGRA_PACKED_COLOR`.
- **Multi-select API**
  - `ImGuiMultiSelectFlags_`, `ImGuiMultiSelectIO`, `ImGuiSelectionRequest`, plus helpers `ImGuiSelectionBasicStorage`/`ImGuiSelectionExternalStorage`.
- **Draw pipeline**
  - Core types: `ImDrawCmd`, `ImDrawVert`, `ImDrawList`, `ImDrawData`, `ImDrawListSplitter`, flags enums.
  - Texture indirection via `ImTextureRef` + `ImDrawCmd::GetTexID()` (post-1.92 behavior).
- **Texture API**
  - `ImTextureData` lifecycle (`WantCreate/WantUpdates/WantDestroy`) and backend handshake (`SetTexID`, `SetStatus`).
- **Font API modernization**
  - `ImFontConfig`, `ImFontAtlas`, `ImFont`, `ImFontBaked`; supports dynamic sizing and loader abstraction.
  - Many notes indicate migration from legacy atlas build APIs to runtime texture-updated backends.
- **Platform bridge**
  - `ImGuiViewport`, `ImGuiPlatformIO`, `ImGuiPlatformImeData` connect OS clipboard/shell/IME and renderer callbacks.
- **Obsolete section**
  - Extensive compatibility aliases and comments documenting removals/renames across versions.

### Dependencies
- Relies on earlier imgui core types/macros: `ImVec*`, `ImVector`, `ImGuiID`, `ImTextureID`, `ImGuiKey`, asserts/macros.
- Backend-facing dependencies:
  - Platform backend must provide clipboard/open-shell/IME handlers as needed.
  - Renderer backend must process `ImDrawData`, honor draw callbacks, and service `ImTextureData` status transitions.
- Compile-time behavior depends on flags like `IMGUI_DISABLE_OBSOLETE_FUNCTIONS`, `IMGUI_USE_BGRA_PACKED_COLOR`, `IMGUI_OVERRIDE_DRAWVERT_STRUCT_LAYOUT`.

### Integration role
This is the contract boundary between:
1. **Application code** (widgets, selection/state ownership, custom drawing),
2. **Platform backend** (input/IME/OS hooks),
3. **Renderer backend** (draw command execution + texture lifecycle),
4. **Legacy codepaths** kept alive through compatibility wrappers.

### Risks / pitfalls
- Writing directly to internal `ImGuiIO` state instead of `Add*Event` APIs risks breakage.
- `WantCapture*` timing caveat: should generally read before `NewFrame()`.
- Texture backend mismatch is high-risk: missing `SetTexID()` handling now asserts in `ImDrawCmd::GetTexID()`.
- `ImGuiStorage` reference invalidation on insertion can cause stale pointers.
- `ImDrawVert` layout override can introduce uninitialized custom fields.
- Font ownership/lifetime changed: `FontData` and glyph ranges persistence requirements are easy to violate.
- Heavy obsolete surface can hide silent API drift if `IMGUI_DISABLE_OBSOLETE_FUNCTIONS` is never tested.

### Study notes
- Treat this chunk as backend integration spec, not just UI API.
- For migration work, prioritize:
  1. `ImTextureData` workflow adoption,
  2. multi-select request handling model,
  3. new font/atlas runtime assumptions,
  4. periodic build with obsolete APIs disabled to detect debt.
