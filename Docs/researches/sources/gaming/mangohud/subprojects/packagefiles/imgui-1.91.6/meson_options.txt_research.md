# Research: sources/gaming/mangohud/subprojects/packagefiles/imgui-1.91.6/meson_options.txt

Source group: `group-017910-78bdfb59bfaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/mangohud/subprojects/packagefiles/imgui-1.91.6/meson.build](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/subprojects/packagefiles/imgui-1.91.6/meson.build)

- **Purpose**: Meson build recipe for the vendored `imgui` C++ static library (`version: 1.91.6`), with optional renderer/platform backend compilation based on detected libs and feature options.
- **Important symbols/configuration**:
  - `project('imgui', 'cpp', ...)`, macOS adds `objcpp` for `.mm` backend files.
  - Core `sources`: `imgui*.cpp` + `misc/cpp/imgui_stdlib.cpp`.
  - Backend source inclusion is conditional (`dx*`, `metal`, `opengl`, `sdl*_renderer`, `vulkan`, `webgpu`, `glfw`, `sdl*`, `osx`, `win`, `allegro5`).
  - `api` macro sets `IMGUI_API` visibility/export behavior; Windows switches between `dllexport` (build side) and `dllimport` (consumer side).
  - `override_opts = ['cpp_std=c++17']` is an explicit workaround for Meson 1.8.4–1.9.0 option propagation issue.
  - Output is `static_library('imgui', ...)` with `gnu_symbol_visibility: 'hidden'`; `install: false`.
  - `imgui_dep = declare_dependency(...)` exposes include dirs + link target to parent build.
- **Dependencies**:
  - Direct3D (`d3d9/10/11/12`), `d3dcompiler` (Windows).
  - Apple frameworks (`Foundation`, `AppKit`, `GameController`, `Metal`, plus `Carbon`/`Cocoa` for osx backend).
  - `gl`, `dl` (optional), `vulkan`, `glfw3`, `sdl2`, `sdl3`, `allegro-5`, `allegro_primitives-5`.
  - `webgpu` path only checks header presence (`webgpu/webgpu.h`), no explicit link dep.
- **Integration role**: Acts as a configurable packaging layer so the parent MangoHud build can consume one `imgui_dep` while enabling only relevant backend files/libs per platform/toolchain.
- **Risks / gotchas**:
  - `feature=auto` can lead to non-deterministic backend set across machines depending on locally installed dev packages.
  - DX12 backend is intentionally blocked on non-MSVC (`MinGW` incompatibility note).
  - `osx_dep` is checked but not appended to `dependencies`; this can shift framework-link responsibility to downstream link stages.
  - `webgpu` backend may compile from header availability but still require extra linkage/configuration externally.
  - Export/import macro behavior depends on `default_library`; mismatched expectations in parent project can affect symbol visibility.
- **Study notes**:
  - Trace Meson option flow from parent project (`-D<opt>=enabled/disabled/auto`) to understand which backends compile.
  - Verify actual `imgui_dep` consumers in MangoHud to confirm where platform frameworks/libs are finally linked.

## [sources/gaming/mangohud/subprojects/packagefiles/imgui-1.91.6/meson_options.txt](/home/sansha/Github/learn_archlinux/sources/gaming/mangohud/subprojects/packagefiles/imgui-1.91.6/meson_options.txt)

- **Purpose**: Declares Meson feature toggles controlling optional ImGui backend/framework compilation.
- **Important symbols/configuration**:
  - Renderer options: `dx9`, `dx10`, `dx11`, `dx12`, `metal`, `opengl`, `sdl2_renderer`, `sdl3_renderer`, `vulkan`, `webgpu`.
  - Platform options: `glfw`, `sdl2`, `sdl3`, `osx`, `win`.
  - Combined framework option: `allegro5`.
  - All are `type: 'feature'`, default `value: 'auto'`.
- **Dependencies linkage behavior**:
  - These options directly gate `required:` checks and source inclusion in `meson.build`.
  - `auto` means “enable if dependency is found,” not strict on/off.
- **Integration role**: This file is the parent project’s control surface for minimizing or expanding backend coverage without editing build scripts.
- **Risks / gotchas**:
  - `auto` defaults can silently vary build outputs by host environment/package set.
  - For reproducible CI/release builds, explicit `enabled/disabled` values are safer than `auto`.
- **Study notes**:
  - For deterministic research/build comparisons, capture the exact option matrix used in each run (especially cross-platform).

