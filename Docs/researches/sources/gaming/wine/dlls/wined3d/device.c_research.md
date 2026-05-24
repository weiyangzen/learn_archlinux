# Research: sources/gaming/wine/dlls/wined3d/device.c

Source group: `group-019730-8962b27a9625`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wined3d/device.c`

**Purpose**
- Central implementation of `wined3d_device` and immediate context behavior: lifecycle, render state mutation, resource binding, draw/clear/copy/map commands, swapchain reset/init/uninit, and backend-specific (GL/Vulkan) bootstrap/teardown.
- Acts as a bridge between high-level D3D-style API semantics and backend command emission (`wined3d_cs`).

**Important symbols / configuration**
- Device/context lifecycle: `wined3d_device_init()`, `wined3d_device_cleanup()`, `wined3d_device_uninit_3d()`, `wined3d_device_reset()`, `device_context_add()/remove()`.
- State object management and caching (RB trees): samplers, rasterizer/blend/depth-stencil states, SO descriptors, FFP shaders.
- Refcounted objects: `*_incref()/decref()` patterns, deferred destruction through CS (`wined3d_cs_destroy_object`).
- GL null-resource emulation: dummy textures, default/null samplers, buffer object allocator/chunk suballocation.
- Vulkan null-resource path: `wined3d_device_vk_create_null_resources()` and `..._create_null_views()`.
- Command-stream-facing context API: many `wined3d_device_context_set_*()` + `emit_*` calls.
- Legacy software vertex path: `wined3d_device_process_vertices()` and `process_vertices_strided()` (lighting/fog/FVF transform logic).
- Feature/behavior flags and policy hooks: `WINED3D_LEGACY_*`, `WINED3D_SWAPCHAIN_*`, `WINED3D_MAP_*`, feature-level checks, format compatibility checks.

**Dependencies**
- Internal modules: `wined3d_private.h`, GL/VK backends, adapter/shader/fragment/vertex pipeline ops, allocator, command stream, state tables, format utilities.
- System APIs: Win32 window/cursor/DC management (`CreateWindow`, `SetCursor`, `SystemParametersInfoW`, etc.).
- Graphics APIs: OpenGL object creation/binding/storage paths; Vulkan image/buffer/view creation and barriers.
- Data structures: Wine RB trees and linked lists for resource/state tracking.

**Integration role**
- Core orchestration layer that normalizes D3D behavior across backends.
- Owns state shadowing and synchronizes app-visible state with backend execution through CS emission.
- Enforces API validation/rules for copies, maps, view binding conflicts (SRV/RTV/DSV), and reset semantics.
- Coordinates swapchain/device transitions (windowed/fullscreen, focus window, depth-stencil/backbuffer view rebuilds).

**Risks / edge cases**
- Refcount + threading correctness is critical; many paths lock context/mutex and defer destruction.
- Multiple stubs/FIXMEs (`clip_status`, predication behavior, NPatch/software VP notes, clipping disabled in process-vertices) can cause behavioral gaps.
- Reset path is complex and high-risk for leaks/state desync if callback/resource enumeration assumptions break.
- Backend-specific null resource/view creation has many failure branches; partial cleanup correctness matters.
- Map/copy compatibility logic is strict and nuanced (typeless/block format/feature level), easy source of app-specific regressions.

**Study notes**
- Read in this order: init/cleanup/reset -> context set/get APIs -> resource copy/map/update -> GL/VK null-resource setup -> software vertex processing.
- Track the recurring pattern: validate input -> lock context -> emit CS command -> update shadow state + refcounts -> unlock.
- For debugging regressions, focus on SRV/RTV unbind logic, reset resource teardown/rebind, and format compatibility checks in copy paths.

