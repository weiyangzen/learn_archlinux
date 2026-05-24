# Research: sources/gaming/vkd3d-proton/demos/gears_ps_smooth.h

Source group: `group-018300-b866d90f62f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/demos/.gitignore`
- Purpose: Ignores built demo binaries (`gears`, `triangle`) and compiled shader blobs (`*.spv`) in the demos directory.
- Important config: Assumes local shader compilation can produce SPIR-V side artifacts.
- Dependencies: Git ignore behavior only.
- Integration role: Keeps demo build outputs out of source control.
- Risks: If additional generated artifacts are introduced (e.g., `.dxbc`, `.cso`), they may be accidentally committed until added here.
- Study notes: Useful signal that demos may compile shaders in different formats depending on platform/tooling.

### `sources/gaming/vkd3d-proton/demos/demo.h`
- Purpose: Cross-platform demo utility header shared by `gears.c` and `triangle.c`; provides common types/helpers and selects platform backend (`demo_win32.h` vs `demo_xcb.h`).
- Important symbols/config:
  - `DEMO_KEY_*` key constants, `demo_key` type.
  - Math structs: `demo_vec3`, `demo_vec4`; setters.
  - `demo_swapchain_desc` for buffer count/size/format.
  - Default D3D12 state initializers: `demo_rasterizer_desc_init_default`, `demo_blend_desc_init_default`.
  - `demo_create_root_signature()` wrapper around `D3D12SerializeRootSignature` + `CreateRootSignature`.
- Dependencies: `vkd3d_windows.h`, `vkd3d_d3d12.h`, platform header includes, COM-style D3D12 API usage.
- Integration role: Normalizes low-level D3D12 boilerplate and input constants so app code stays backend-agnostic.
- Risks: Root signature serialization errors are passed through but mostly asserted at call sites; failures become abrupt exits in demos.
- Study notes: This is the central “portability seam”; read this first before backend-specific headers.

### `sources/gaming/vkd3d-proton/demos/demo_win32.h`
- Purpose: Windows backend for window/event/swapchain/event primitives expected by demo apps.
- Important symbols/config:
  - Core structs: `demo`, `demo_window`, `demo_swapchain`.
  - Win32 message loop in `demo_process_events()`, dispatching expose/key callbacks.
  - Key translation via `demo_key_from_vkey()`.
  - Swapchain creation with `CreateDXGIFactory1` + `CreateSwapChainForHwnd`, frame-latency waitable object enabled.
  - Present path uses `Present(..., 2, 0)` and optional frame stats logging.
- Dependencies: Win32 APIs, DXGI, D3D12 COM interfaces.
- Integration role: Implements platform contract consumed transparently by `gears.c`/`triangle.c`.
- Risks:
  - Hardcoded present sync interval `2` can cap frame pacing unexpectedly.
  - Some callback paths assume non-null members (e.g., key callback guard differs from expose path).
  - Debug output path (`OutputDebugStringA`) is non-portable and may hide timing issues outside debugger.
- Study notes: Event-driven on Windows; idle callback allows continuous rendering loop.

### `sources/gaming/vkd3d-proton/demos/demo_xcb.h`
- Purpose: Linux/X11 (XCB) backend with Vulkan-surface-based swapchain bridging through vkd3d-proton interfaces.
- Important symbols/config:
  - Core structs: `demo`, `demo_window`, `demo_swapchain`, `xcb_surface_factory`.
  - COM-style `IDXGIVkSurfaceFactory` implementation to create `VkSurfaceKHR` from XCB window.
  - Dynamic Vulkan symbol loading via `dlopen(SONAME_LIBVULKAN)` + `dlsym(vkCreateXcbSurfaceKHR)`.
  - Event loop handles expose, key press, WM delete via X atoms.
  - Swapchain uses `IDXGIVkSwapChainFactory`, frame latency event via `eventfd`.
- Dependencies: XCB libs, vkd3d swapchain factory interfaces, Vulkan loader soname, `eventfd`, `dlopen`.
- Integration role: Linux counterpart to Win32 backend while preserving same demo API surface.
- Risks:
  - `dlopen` handle is never closed; acceptable for demo lifetime, but leaks if reused.
  - Eventfd read expects exact value (`1`), logs odd cases without robust recovery.
  - `destroy_request` defers actual destroy; misuse can leave window list inconsistent if extended incorrectly.
- Study notes: Key architectural point is DXGI-like abstraction over Vulkan swapchain on non-Windows.

### `sources/gaming/vkd3d-proton/demos/gears.c`
- Purpose: Full D3D12 demo rendering animated 3D gears with flat + smooth shading paths; stress-tests more pipeline features than triangle sample.
- Important symbols/config:
  - Main state struct `cx_gears` holds device, swapchain, RTV/DSV, PSOs, command lists, meshes, CB/instance data, fence.
  - Geometry generation: `cxg_mesh_create()` procedurally builds gear vertices/faces.
  - Rendering: `cxg_populate_command_list()` records barriers, clears, draw calls for three gear instances and two PSOs.
  - Synchronization: `cxg_fence_create()`, `cxg_wait_for_previous_frame()`.
  - Transform/light updates: `cxg_update_mvp()`, per-frame instance transforms in `cxg_render_frame()`.
  - Input: arrows rotate view, `A` toggles animation, `Esc` requests close.
- Dependencies: `demo.h` platform abstraction, embedded shader headers (`gears_vs.h`, `gears_ps_flat.h`, `gears_ps_smooth.h`), D3D12/DXGI/vkd3d runtime.
- Integration role: Acts as advanced demo validating command recording, depth buffer, instancing, root CBV usage, and frame pacing.
- Risks:
  - Extensive `assert(SUCCEEDED(hr))` means hard abort on runtime failures.
  - Uses upload heaps for geometry/instance data (simple but not optimal for large/production meshes).
  - Hardcoded buffer count assumptions (`render_targets[3]`, prebuilt command lists per RT).
- Study notes: Best file to understand end-to-end vkd3d-proton demo architecture and API usage patterns.

### `sources/gaming/vkd3d-proton/demos/gears.hlsl`
- Purpose: Source shader logic for gears demo (vertex transform + basic directional lighting, two pixel variants).
- Important symbols/config:
  - `cbuffer gear_block` at `b0`: `mvp_matrix`, `normal_matrix`.
  - `vs_in` includes per-vertex position/normal plus per-instance diffuse/transform.
  - `vs_main`: applies 2D rotation/translation from instance transform, computes lighting attenuation.
  - `ps_main_smooth` vs `ps_main_flat`: same output but differ by interpolation qualifier (`nointerpolation` for flat).
- Dependencies: HLSL compiler pipeline (output embedded in `.h` byte arrays).
- Integration role: Semantic contract for input layout and root signature in `gears.c`.
- Risks: Shader source and embedded bytecode can drift if regenerated inconsistently.
- Study notes: Flat/smooth effect is interpolation-mode-driven, not different lighting equations.

### `sources/gaming/vkd3d-proton/demos/gears_ps_flat.h`
- Purpose: Embedded compiled DXBC bytecode for flat pixel shader (`g_ps_main_flat`).
- Important symbols/config: `const BYTE g_ps_main_flat[]`; disassembly comment shows constant interpolation input.
- Dependencies: Consumed by `ID3D12Device_CreateGraphicsPipelineState()` in `gears.c`.
- Integration role: Runtime shader artifact removing compile-at-startup requirement.
- Risks: Opaque binary blob; difficult to review/change without source (`gears.hlsl`) + recompilation pipeline.
- Study notes: Compare disassembly block against HLSL intent when validating shader regeneration.

### `sources/gaming/vkd3d-proton/demos/gears_ps_smooth.h`
- Purpose: Embedded compiled DXBC bytecode for smooth pixel shader (`g_ps_main_smooth`).
- Important symbols/config: `const BYTE g_ps_main_smooth[]`; disassembly notes linear interpolation.
- Dependencies: Bound in alternate PSO in `gears.c`.
- Integration role: Paired with flat shader to demonstrate interpolation differences.
- Risks: Same binary drift/maintainability concern as other generated shader headers.
- Study notes: Functional output code is nearly identical; interpolation mode is the meaningful distinction.

### `sources/gaming/vkd3d-proton/demos/gears_vs.h`
- Purpose: Embedded compiled DXBC vertex shader bytecode for gears (`g_vs_main`).
- Important symbols/config:
  - Input semantics expected: `POSITION`, `NORMAL`, `DIFFUSE`, `TRANSFORM`.
  - Constant buffer usage aligns with `gear_block`/root CBV `b0`.
- Dependencies: Input layout and root signature definitions in `gears.c` must match exactly.
- Integration role: Core transform+lighting stage for gears pipeline.
- Risks: Large generated blob is error-prone to manually audit; semantic mismatch causes hard-to-debug rendering failures.
- Study notes: Disassembly is valuable for confirming register mapping during portability debugging.

### `sources/gaming/vkd3d-proton/demos/meson.build`
- Purpose: Build definition for demo executables and platform-specific dependencies.
- Important symbols/config:
  - `demo_vkd3d_deps` base: threads + common vkd3d deps.
  - Non-Windows adds `lib_m`, `lib_xcb`, `lib_xcbkeysyms`, `lib_d3d12`.
  - Windows adds `lib_dxgi`, `lib_d3d12`.
  - Builds/installs GUI apps: `gears`, `triangle`.
- Dependencies: Meson variables defined in parent project (`threads_dep`, `vkd3d_platform`, libs, include dirs).
- Integration role: Encodes backend split at build time and wires demos into install artifacts.
- Risks: Dependency name/availability mismatches across distros/toolchains can break non-Windows demo builds.
- Study notes: Confirms demos are first-class build targets, not just developer-local samples.

### `sources/gaming/vkd3d-proton/demos/triangle.c`
- Purpose: Minimal D3D12 “hello triangle” style sample using shared demo framework.
- Important symbols/config:
  - Main state struct `cx_triangle` with one command allocator/list and triple-buffered RTs.
  - Pipeline setup in `cxt_load_pipeline()` parallels gears but omits depth/stencil complexity.
  - Asset setup in `cxt_load_assets()` builds root signature, PSO, upload-heap vertex buffer.
  - Render loop: expose callback triggers `cxt_render_frame()` -> record, execute, present, fence wait.
  - Input: only `Esc` to close.
- Dependencies: `demo.h` abstractions and embedded triangle shader headers.
- Integration role: Baseline functional test of swapchain, command submission, and shader pipeline.
- Risks:
  - Renders on expose events only (no idle callback), so continuous animation/fps behavior differs from gears.
  - Assert-based error handling again makes failures non-recoverable.
- Study notes: Good first read before `gears.c`; same lifecycle with reduced moving parts.

### `sources/gaming/vkd3d-proton/demos/triangle.hlsl`
- Purpose: Source HLSL for passthrough vertex + color output pixel shader.
- Important symbols/config:
  - `vs_main` forwards `POSITION` and `COLOR`.
  - `ps_main` returns interpolated color.
- Dependencies: Compiled into `triangle_vs.h` and `triangle_ps.h`.
- Integration role: Matches triangle input layout (`POSITION`, `COLOR`) and simple pipeline config.
- Risks: Source/bytecode drift if regenerated artifacts not synchronized.
- Study notes: Canonical minimal shader pair for validating toolchain.

### `sources/gaming/vkd3d-proton/demos/triangle_ps.h`
- Purpose: Embedded compiled pixel shader bytecode for triangle (`g_ps_main`).
- Important symbols/config: Simple `mov` from input color to `SV_TARGET` per disassembly.
- Dependencies: Used in triangle PSO creation.
- Integration role: Removes runtime shader compilation dependency.
- Risks: Same generated-binary maintainability concerns.
- Study notes: Acts as known-good minimal PS for debugging PSO creation issues.

### `sources/gaming/vkd3d-proton/demos/triangle_vs.h`
- Purpose: Embedded compiled vertex shader bytecode for triangle (`g_vs_main`).
- Important symbols/config: Pass-through of position and color semantics.
- Dependencies: Must align with `triangle.c` input layout and vertex structure.
- Integration role: Minimal VS stage for demo.
- Risks: Semantic/layout mismatches will manifest as malformed geometry/color with little diagnostics.
- Study notes: Small enough disassembly to manually verify register/semantic mapping quickly.

