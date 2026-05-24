## `sources/graphics/mesa/src/imgui/imgui_internal.h` (CHUNK 1/2)

- **Purpose:** Internal Dear ImGui contract (`v1.92.8 WIP`) for core runtime state, helper utilities, private enums/flags, and non-public APIs used by `imgui.cpp` and internal widget subsystems.
- **Scope in this chunk:** Header setup, portability/compiler macros, generic helpers, core internal data structures, input/nav/multiselect internals, window/table/tab/context structs, and the beginning of private `ImGui::` APIs.

### Important symbols/configuration
- `GImGui`: global implicit context pointer, central to almost every inline/internal access path.
- Build/config switches: `IMGUI_DISABLE`, `IMGUI_ENABLE_FREETYPE`, `IMGUI_ENABLE_STB_TRUETYPE`, `IMGUI_DISABLE_DEFAULT_*`, `IMGUI_DISABLE_FILE_FUNCTIONS`, `IMGUI_DEFINE_MATH_OPERATORS`.
- CPU feature toggles: `IMGUI_ENABLE_SSE`, `IMGUI_ENABLE_SSE4_2`, `IMGUI_ENABLE_SSE4_2_CRC` with Emscripten guard.
- Debug and safety macros: `IM_ASSERT_PARANOID`, `IM_DEBUG_BREAK`, `IMGUI_DEBUG_LOG_*`, `IM_ASSERT_USER_ERROR*`.
- Internal flag extensions: many `*Private_` enums (item/button/input/nav/hover/combo/slider/tree/etc.), signaling private behavior not stable as public API.
- Core containers/helpers: `ImBitArray`, `ImBitVector`, `ImSpan`, `ImSpanAllocator`, `ImStableVector`, `ImPool`, `ImChunkStream`, `ImGuiTextIndex`.
- Major state structs: `ImGuiContext`, `ImGuiWindowTempData`, `ImGuiWindow`, `ImGuiTable`, `ImGuiTabBar`, `ImGuiInputTextState`, `ImGuiViewportP`.
- Key routing/ownership model: `ImGuiKeyOwnerData`, `ImGuiKeyRoutingData`, `ImGuiKeyRoutingTable`, `ImGuiInputFlagsPrivate_`.

### Dependencies
- Depends on public `imgui.h` types/enums and many C/C++ runtime headers (`stdio`, `stdlib`, `math`, `limits`).
- Optional SIMD intrinsics (`immintrin.h`, `nmmintrin.h`).
- Integrates with `stb_textedit` via `IMSTB_TEXTEDIT_*` defines and `ImStbTexteditState`.
- File I/O abstraction via `ImFile*` wrappers with compile-time null implementations when file functions are disabled.

### Integration role in repository
- Acts as the **internal ABI** for Dear ImGui sources vendored under Mesa tree.
- Centralizes cross-cutting behavior for windows, input, navigation, tables, popups, settings, localization, logging, and debug tools.
- Defines the internal runtime model that downstream platform/render backends and higher-level widget code rely on indirectly.

### Risks / maintenance concerns
- Explicitly non-forward-compatible; downstream code using this header directly is fragile across ImGui upgrades.
- Dense macro/flag surface can create subtle behavior shifts from compile options alone.
- Heavy reliance on global mutable context (`GImGui`) complicates reentrancy and multi-context correctness.
- Internal packed fields/bitfields and low-level memory tricks (`memset`, placement new, typed aliasing patterns) increase portability/debug risk.
- Input ownership/routing is marked experimental in places; behavior can evolve and break assumptions.
- Mixed “obsolete/legacy + new” paths (old columns API, renamed flags) increase migration complexity.

### Study notes for next pass
- Track how `ImGuiContext` fields are consumed in `imgui.cpp` frame lifecycle (`NewFrame`/`EndFrame`/`Render`).
- Follow private API call chains for: input routing, nav move resolution, table layout/update, popup placement.
- Pay attention to experimental areas: refresh policies, typing-select, multi-select, key ownership/routing.
- In chunk 2, expect continuation of private API declarations and likely font-atlas/test-engine internals listed in file index.
