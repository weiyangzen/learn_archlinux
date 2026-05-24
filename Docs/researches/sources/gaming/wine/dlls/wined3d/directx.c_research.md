# Research: sources/gaming/wine/dlls/wined3d/directx.c

Source group: `group-019731-0e52cc36d79d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wined3d/directx.c`

**Purpose**
- Core adapter/output/device plumbing for wined3d: GPU identity reporting, mode enumeration/switching, memory-budget queries, capability checks, and backend selection (`GL`, `Vulkan`, `NO3D`).
- Bridges D3D-style queries/expectations to host APIs (Win32 display APIs + `D3DKMT*` kernel thunks).

**Important symbols and configuration**
- Driver/OS modeling:
  - `enum wined3d_driver_model`
  - `driver_version_table[]` and `gpu_description_table[]` map PCI IDs to driver name/version/build + baseline VRAM.
  - `wined3d_driver_info_init()` synthesizes reported driver version fields from OS + feature level + table lookup.
- Output/adapter lifecycle:
  - `wined3d_output_init/cleanup/take_ownership/release_ownership()`
  - `wined3d_adapter_init/cleanup()`
  - `wined3d_adapter_create()` chooses backend via `WINED3D_NO3D` and `wined3d_settings.renderer`.
- Display modes:
  - `wined3d_output_update_modes()`, `wined3d_output_get_mode_count/get_mode/find_closest_matching_mode()`
  - `wined3d_output_set_display_mode()` + `wined3d_restore_display_modes()`.
- Capability/format checks:
  - `wined3d_check_device_format()`, `wined3d_check_device_type()`, `wined3d_check_depth_stencil_match()`, multisample checks.
- Memory budget notifications:
  - global list `adapter_budget_change_notifications`
  - background poll thread `notification_thread_func()` + register/unregister APIs.
- NO3D backend:
  - `wined3d_adapter_no3d_ops` and many `adapter_no3d_*` implementations for software/limited path.

**Dependencies**
- Internal: `wined3d_private.h`, backend ops (`adapter_ops`, shader/fragment/vertex pipes), format DB, state templates.
- External platform APIs: `EnumDisplaySettingsExW`, `ChangeDisplaySettingsExW`, monitor APIs, `D3DKMT*`, synchronization/threading/event APIs.

**Integration role**
- Central “capability and identity” layer consumed by higher D3D wrappers (`d3d8/9/10/11` paths via wined3d).
- Ensures app-facing adapter info, modes, and format support behave close to Windows driver expectations, even when emulated/fallback.
- Dispatch point that routes all object creation to the selected backend implementation.

**Risks / sharp edges**
- Large static GPU/driver tables are high-maintenance; stale mappings can affect compatibility and app heuristics.
- OS-version-to-driver-version synthesis is heuristic; compatibility depends on matching real-world app expectations.
- Multiple semi-stubs (`wined3d_register_software_device`, raster status emulation, NO3D `E_NOTIMPL` paths).
- Budget notification polling is coarse (1s) and thread/list management is global.
- Latent wraparound bug risk: `wined3d_adapter_register_budget_change_notification()` keeps `found` across loop iterations in wrapped-cookie path, which can mis-handle uniqueness after first collision.

**Study notes**
- Read this file as control-plane logic, not rendering hot-path.
- Track three concerns separately: identity spoofing, display mode management, and backend dispatch.
- Cross-check with backend files (`adapter_gl*`, `adapter_vk*`) to see where format/caps checks ultimately land.

---

## `sources/gaming/wine/dlls/wined3d/ffp_gl.c`

**Purpose**
- OpenGL state-application layer for fixed-function / mixed pipeline behavior.
- Translates wined3d state objects into concrete GL calls and assembles a per-device state handler table.

**Important symbols and configuration**
- State handlers:
  - Core setters like `blend*()`, `depth_stencil*()`, `rasterizer*()`, `viewport_miscpart*()`, `scissorrect()`, `indexbuffer()`.
  - Conversion helpers: `wined3d_gl_compare_func()`, `gl_blend_op()`, `gl_blend_factor()`, `gl_stencil_op()`.
- Extension-aware behavior:
  - Many handlers choose paths by capability (`ARB_CLIP_CONTROL`, `EXT_STENCIL_TWO_SIDE`, `ARB_DRAW_BUFFERS_BLEND`, etc.).
  - Warning-only fallbacks where feature is unsupported.
- State template:
  - `misc_state_template_gl[]` maps `STATE_*` IDs to representative states + apply functions + extension gates.
- State table compiler:
  - `compile_state_table()` merges misc/fragment/vertex templates, filters by supported extensions, supports multi-handler states (`multistate_apply_2/3`), then validates.
- Null pipeline objects:
  - `none_vertex_pipe`, `none_fragment_pipe` provide no-op capabilities used in NO3D / minimal paths.

**Dependencies**
- Internal: wined3d context/state structs, shader/fragment/vertex pipe ops, extension bitset, state IDs/macros.
- External: OpenGL entry points through `gl_info->gl_ops` and extension dispatch macros (`GL_EXTCALL`).

**Integration role**
- Executes dirty-state transitions during draw/dispatch setup.
- Serves as the compatibility translation layer from D3D semantics to GL semantics, including edge-case policy decisions (e.g., depth bias scaling, blend/stencil fallback behavior).
- Supplies “none” pipeline ops used by non-3D adapter mode.

**Risks / sharp edges**
- Behavior can diverge across drivers/extensions; many paths rely on nuanced extension combinations.
- Some unsupported features degrade via warnings/no-ops, which can cause subtle rendering differences instead of hard failure.
- Multi-render-target independent blending is only partially supported on some extension sets (warns, may approximate).
- State-table correctness is critical; wrong representative/apply mapping can create hard-to-debug render corruption.

**Study notes**
- Start from `misc_state_template_gl[]` to understand which states are actually wired and under what extension.
- Then follow `compile_state_table()` to see final dispatch composition.
- For rendering bugs, inspect conversion helpers first (blend/depth/stencil/rasterizer) before shader code.

