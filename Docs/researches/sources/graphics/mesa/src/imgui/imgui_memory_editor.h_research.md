# Research: sources/graphics/mesa/src/imgui/imgui_memory_editor.h

Source group: `group-021457-7b5a417edbd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/imgui/LICENSE.txt`

- **Purpose**: Declares the third-party license for bundled Dear ImGui code (`MIT`).
- **Important symbols/configuration**: No code symbols; key legal conditions are notice preservation and broad reuse rights.
- **Dependencies**: None (legal text only).
- **Integration role**: Provides redistribution/compliance basis for vendored ImGui sources in this tree.
- **Risks**:
  - Removing or failing to ship the copyright + permission notice would violate license terms.
  - Warranty/liability disclaimers shift operational risk to integrators/users.
- **Study notes**: Keep this file synchronized with vendored ImGui updates and include it in downstream notices.

## FILE: `sources/graphics/mesa/src/imgui/README`

- **Purpose**: Provenance note for vendored components (Dear ImGui + `imgui_memory_editor`), with commit references and local-modification statement.
- **Important symbols/configuration**:
  - ImGui commit recorded: `f977871...` (2019-02-15).
  - Memory editor commit recorded: `e680ad8...` (2019-05-09).
  - Claims only local change is a GLEW include-path tweak.
- **Dependencies**: External upstream repos `ocornut/imgui` and `ocornut/imgui_club`.
- **Integration role**: Documents vendoring strategy (“embed directly”) and intended limited exposure (debugging tool use).
- **Risks**:
  - Provenance drift risk: repository contents may diverge from pinned commits over time.
  - If local edits exceed the stated GLEW tweak, update tracking/audits become unreliable.
- **Study notes**: Validate actual file versions against these commit IDs before upgrades or security triage.

## FILE: `sources/graphics/mesa/src/imgui/imconfig.h`

- **Purpose**: Central compile-time configuration template for Dear ImGui build behavior and ABI-affecting options.
- **Important symbols/configuration**:
  - Assertion/API/export controls: `IM_ASSERT`, `IMGUI_API`.
  - Feature stripping: `IMGUI_DISABLE_*` families (demo/debug/tools/platform/default funcs/fonts/SSE).
  - Platform linkage toggles: Win32 clipboard/IME/shell, OSX clipboard.
  - Font/render backends: `IMGUI_ENABLE_FREETYPE`, `IMGUI_ENABLE_*SVG`, `IMGUI_ENABLE_STB_TRUETYPE`.
  - Type/layout-affecting toggles: `IMGUI_USE_WCHAR32`, `ImDrawIdx`, math/operator extension macros.
  - Compatibility guard guidance: `IMGUI_CHECKVERSION()`.
- **Dependencies**:
  - Build/link dependencies vary by macro (e.g., `imm32`, `user32`, `shell32`, ApplicationServices, FreeType/plutosvg/lunasvg).
- **Integration role**: Must be consistent across all translation units using ImGui; acts as ABI/layout contract.
- **Risks**:
  - Inconsistent macro sets across TUs can cause struct layout/ABI mismatches and hard-to-debug runtime faults.
  - Disabling asserts can hide programmer errors that ImGui expects to surface.
  - DLL/shared-library usage is explicitly cautioned due to allocator/context boundary issues.
- **Study notes**: Treat this as a high-impact configuration surface; record any non-default macros in build docs/toolchains.

## FILE: `sources/graphics/mesa/src/imgui/imgui_memory_editor.h`

- **Purpose**: Header-only Dear ImGui widget for memory inspection/editing (hex + ASCII + typed preview), intended for debug tooling.
- **Important symbols/configuration**:
  - Core type: `struct MemoryEditor`.
  - UI entry points: `DrawWindow()`, `DrawContents()`, `DrawOptionsLine()`, `DrawPreviewLine()`, `GotoAddrAndHighlight()`.
  - Behavior flags: `ReadOnly`, `Cols`, `OptShowDataPreview`, `OptShowHexII`, `OptShowAscii`, `OptGreyOutZeroes`, `OptUpperCaseHex`, etc.
  - Extensibility hooks: `ReadFn`, `WriteFn`, `HighlightFn`, `BgColorFn`, `UserData`.
  - Preview internals: `DataTypeGetDesc/Size`, `EndiannessCopy*`, `DrawPreviewData()`.
- **Dependencies**:
  - Dear ImGui public API/types (`ImGui::*`, `ImU8/ImU32`, `ImGuiDataType`, clipper/input widgets).
  - C runtime formatting/parsing (`snprintf`/`sscanf` variants, MSVC compatibility macros).
- **Integration role**: Provides embeddable in-process memory visualization/editor for diagnostics without requiring separate tooling.
- **Risks**:
  - Header comments acknowledge technical debt (“old/crappy code”) and nav/input edge cases.
  - `DataTypeGetDesc()` assumes `ImGuiDataType` enum order; upstream enum changes could break mapping.
  - Static buffers/state in helper paths (`FormatBinary`, cached function pointer in `EndiannessCopy`) are not thread-safe.
  - `DrawOptionsLine()` range formatting uses `mem_size - 1`; zero-size buffers can underflow display range.
  - Callback signature changed to include `UserData` (noted as breaking in changelog); stale callsites may fail to compile.
- **Study notes**:
  - Changelog shows active maintenance through 2025 and compatibility fixes for newer ImGui.
  - Cross-check this file version against README’s pinned 2019 memory-editor commit; they appear inconsistent and should be reconciled in provenance docs.

