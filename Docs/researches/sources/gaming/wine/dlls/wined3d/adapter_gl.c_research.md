# Research: sources/gaming/wine/dlls/wined3d/adapter_gl.c

Source group: `group-019725-3823fe554343`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wined3d/Makefile.in`

**Purpose**
- Build definition for `wined3d.dll` (Wine’s core D3D translation library), including source compilation unit list and external link dependencies.

**Important symbols / configuration**
- `MODULE = wined3d.dll`, `IMPORTLIB = wined3d`: defines produced DLL and import lib.
- `IMPORTS = $(VKD3D_PE_LIBS) dxguid opengl32 user32 gdi32 advapi32`: links both graphics backends and required Win32/OpenGL APIs.
- `EXTRAINCL = $(VKD3D_PE_CFLAGS)`: pulls vkd3d-related compile flags.
- `SOURCES`: mixes GL path (`adapter_gl.c`, `context_gl.c`, `texture_gl.c`, `ffp_gl.c`), Vulkan path (`adapter_vk.c`, `context_vk.c`, `texture_vk.c`, `shader_spirv.c`), shader layers (`shader_sm1.c`, `shader_sm4.c`, `glsl_shader.c`), and core device/resource/swapchain infrastructure.

**Dependencies**
- OpenGL stack (`opengl32`) and Win32 windowing/DC stack (`user32`, `gdi32`).
- DX GUID and registry/system utilities (`dxguid`, `advapi32`).
- vkd3d PE libs/cflags indicate Vulkan/D3D12-related integration.

**Integration role**
- Central compilation manifest joining backend-specific and backend-agnostic wined3d code into one runtime module.

**Risks**
- Backend parity risk: GL/VK features coexist in one module; inconsistent feature behavior can appear if source lists diverge.
- Build-flag coupling risk: `VKD3D_PE_*` variables must stay aligned with actual Vulkan-side source expectations.

**Study notes**
- Use this file first to map architecture by source filename families (adapter/context/texture/shader/resource).


## `sources/gaming/wine/dlls/wined3d/adapter_gl.c`

**Purpose**
- OpenGL adapter implementation for wined3d: creates probe context, discovers GL/WGL capabilities, applies driver quirks, maps GPU identity, initializes limits/caps, and exposes the GL adapter vtable for device/resource/view/swapchain/query operations.

**Important symbols / configuration**
- Extension maps: `gl_extension_map[]`, `wgl_extension_map[]` convert extension strings to internal `supported[]` flags.
- Context lifecycle: `wined3d_caps_gl_ctx_create()`, `_create_attribs()`, `_destroy()` build and tear down temporary probing context.
- Capability probing/tests: `test_pbo_functionality()`, `test_arb_vs_offset_limit()`, `match_*` hardware/driver behavior tests.
- Quirk system: `fixup_extensions()` + `quirk_table[]` applies targeted workarounds (`WINED3D_QUIRK_*`) based on runtime probes and guessed GPU/vendor.
- Function pointer loading: `load_gl_funcs()` + core/ARB/EXT fallback mapping (`MAP_GL_FUNCTION`) unify API entry points across driver generations.
- Limits/caps init: `wined3d_adapter_init_limits()`, `wined3d_adapter_init_gl_caps()`, `wined3d_adapter_gl_init_d3d_info()`.
- GPU identification: `query_gpu_description()` (WGL_WINE path), fallback heuristics via `wined3d_guess_gl_vendor()`, `wined3d_guess_card_vendor()`, `wined3d_guess_card()` and large renderer tables.
- Adapter integration: `wined3d_adapter_gl_ops` vtable and `wined3d_adapter_gl_create()` entrypoint.

**Dependencies**
- Heavy Win32/WGL usage: `CreateWindowA`, `GetDC/ReleaseDC`, `wglCreateContext`, `wglMakeCurrent`, `wglGetProcAddress`.
- Dynamic OpenGL symbol resolution from `opengl32.dll` (`GetProcAddress`) plus extension entry points.
- Internal wined3d subsystems: shader backends, context manager, command stream (`wined3d_cs_*`), format info init, resource/view/swapchain/query object implementations.

**Integration role**
- Acts as the OpenGL backend “adapter driver” under wined3d core.
- Bridges low-level GL capabilities to high-level D3D feature levels/caps and object lifecycle operations used by devices and command submission.

**Risks**
- Heuristic GPU mapping is table-driven and can age; unknown strings fall back to generic defaults, potentially affecting app compatibility behavior.
- Many runtime quirk probes are vendor/driver specific; regressions possible when drivers change behavior.
- Extension/function fallback matrix is large and error-prone; subtle missing pointer or mismapped function can fail late at runtime.
- Capability gating is highly conditional; minor detection errors can incorrectly disable/enable features (performance or correctness impact).
- Probe-context and test rendering paths add startup complexity and potential platform-specific failure points.

**Study notes**
- Read init flow in order: `wined3d_adapter_gl_init()` → `wined3d_adapter_init_gl_caps()` → `wined3d_adapter_init_limits()` → `fixup_extensions()` → `wined3d_adapter_gl_init_d3d_info()`.
- Track `gl_info->supported[]`, `gl_info->limits`, and `gl_info->quirks` as the primary state carriers.
- Use `wined3d_adapter_gl_ops` as a map of which GL-specific implementation handles each core adapter operation.
- For compatibility investigations, start with `quirk_table[]` and the vendor/card guess paths before deep-diving shader/resource code.

