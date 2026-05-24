# Research: sources/gaming/wine/dlls/ddraw/vertexbuffer.c

Source group: `group-018726-c9d6cf3e4b12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ddraw/utils.c`

- **Purpose**
  - Shared conversion/debug utility layer between legacy DirectDraw/Direct3D structs and WineD3D internals.
  - Centralizes pixel-format translation, lock/map flag translation, structure version conversion, matrix math, and verbose TRACE dumping.

- **Important symbols / configuration**
  - `ddrawformat_from_wined3dformat()` and `wined3dformat_from_ddrawformat()`: bidirectional `DDPIXELFORMAT` <-> `enum wined3d_format_id` mapping.
  - `wined3dmapflags_from_ddrawmapflags()`: maps `DDLOCK_*` flags to `WINED3D_MAP_*`.
  - `wined3d_colour_from_ddraw_colour()`: decodes packed colors (RGB/palette/Z/alpha) into `struct wined3d_color`.
  - `DDSD_to_DDSD2()` / `DDSD2_to_DDSD()`: compatibility bridge between `DDSURFACEDESC` and `DDSURFACEDESC2`.
  - `get_flexible_vertex_size()`: computes FVF stride; used by VB code paths.
  - Heavy debug helpers (`DDRAW_dump_*`) gated by `TRACE_ON(ddraw)`.

- **Dependencies**
  - `ddraw_private.h`, Wine debug macros, many DirectDraw/Direct3D constants.
  - WineD3D APIs and types (`wined3d_palette_get_entries`, format enums, map flags, matrices).
  - Assumes legacy struct unions/field aliasing semantics.

- **Integration role**
  - Used as low-level glue by surface, vertex buffer, and viewport/device paths that must reconcile old COM-era DDraw/D3D contracts with modern WineD3D resource APIs.
  - Also acts as diagnostics backbone when debugging app compatibility issues.

- **Risks / edge cases**
  - Format coverage is partial; unknown formats fall through to `WINED3DFMT_UNKNOWN` or `FIXME`.
  - Several legacy “best-effort” mappings (not exact round-trip for all bit layouts / luminance oddities).
  - `wined3d_colour_from_ddraw_colour()` palette path sets alpha from palette index (`colour/255.0f`), which is non-obvious and may surprise.
  - Struct conversion functions intentionally write full struct sizes; unsafe for app buffers with smaller `dwSize` unless caller guards.

- **Study notes**
  - Treat this file as canonical for DDraw<->WineD3D semantic translation.
  - When debugging rendering mismatches, first verify format/flag mapping here before inspecting higher-level device logic.
  - `TRACE` dump helpers are useful to correlate app-provided descriptors with mapped internal state.

---

## `sources/gaming/wine/dlls/ddraw/vertexbuffer.c`

- **Purpose**
  - Implements COM `IDirect3DVertexBuffer7` (and D3D3 compatibility behavior) on top of WineD3D buffers/declarations.

- **Important symbols / configuration**
  - COM lifecycle: `d3d_vertex_buffer7_QueryInterface/AddRef/Release`.
  - Creation: `d3d_vertex_buffer_create()`, helper `d3d_vertex_buffer_create_wined3d_buffer()`.
  - Data access: `d3d_vertex_buffer7_Lock()` / `Unlock()`.
  - Transform path: `d3d_vertex_buffer7_ProcessVertices()` maps old `D3DVOP_*` behavior into render states + `wined3d_device_process_vertices()`.
  - `Optimize()` is mostly stub behavior but sets `D3DVBCAPS_OPTIMIZED`.
  - Version-sensitive behavior: v7 vs v3 interface acceptance and flag handling.

- **Dependencies**
  - WineD3D resource/stateblock/buffer APIs and global `wined3d_mutex_*`.
  - DDraw device list/state ownership (`buffer->ddraw->d3ddevice_list` cleanup on release).
  - Utility function `get_flexible_vertex_size()` from `utils.c`.

- **Integration role**
  - Bridges legacy VB usage patterns (including ddraw4 quirks) to WineD3D buffer semantics.
  - Maintains correctness across multiple active D3D devices by unbinding stream source on destruction.
  - Couples VB FVF to declaration lookup (`ddraw_find_decl`), ensuring downstream pipeline compatibility.

- **Risks / edge cases**
  - `Lock()` may promote to dynamic buffer on `DDLOCK_DISCARDCONTENTS`; failure logs warning and continues, so behavior may degrade rather than fail fast.
  - `Lock()` assigns `*data = wined3d_map_desc.data` after map call; callers rely on `hr` correctness.
  - `ProcessVerticesStrided()` is stubbed (`DD_OK`), so apps relying on full functionality may see silent no-op behavior.
  - `Optimize()` is not real optimization; only capability bit toggled.

- **Study notes**
  - Key compatibility logic is around lock flags and v3/v7 differences, not just buffer allocation.
  - For performance/behavior issues, inspect dynamic-promotion path and `sysmem` choice logic (explicitly tuned for older ddraw versions).

---

## `sources/gaming/wine/dlls/ddraw/viewport.c`

- **Purpose**
  - Implements `IDirect3DViewport`, `IDirect3DViewport2`, `IDirect3DViewport3` with activation, transform, clear, and light-management logic.

- **Important symbols / configuration**
  - `viewport_activate()` + `update_clip_space()`: computes clip-space transform and applies projection + viewport state.
  - Versioned viewport storage and conversion (`DDRAW_VIEWPORT_VERSION_1/2`).
  - `d3d_viewport_TransformVertices()`: software-style transform/clip path with legacy `D3DHVERTEX` outputs.
  - Light index management: `viewport_alloc_active_light_index()` / `viewport_free_active_light_index()` with bitmask + FIFO recycle when limit hit.
  - Clear paths: `d3d_viewport_Clear()` and `Clear2()` temporarily activate viewport, call device clear, then restore prior viewport.

- **Dependencies**
  - Device stateblock transforms/render-state APIs in WineD3D.
  - DDraw light/material/surface objects (`light_activate/deactivate`, material handle lookup, render target bounds checks).
  - Matrix multiply helper from `utils.c`.

- **Integration role**
  - Core legacy D3D1-3 compatibility adapter, translating old viewport semantics (scale/clip parameters, per-viewport lights) into WineD3D pipeline state.
  - Ensures viewport-scoped operations (transform/clear/light activation) coexist with device-global state.

- **Risks / edge cases**
  - `TransformVertices()` intentionally mirrors native crash-prone behavior in some invalid cases (commented rationale); can be fragile with bad caller inputs.
  - Potential divide-by-zero sensitivity in clip/transform math if degenerate clip dimensions or `w == 0`.
  - Several methods are stubs (`Set/GetBackgroundDepth*`, `LightElements`), returning success/unsupported without full behavior.
  - `Clear()` ignores calls when `rects` null or `rect_count` zero (warn + `D3D_OK`), which may differ from expected “full clear” assumptions.

- **Study notes**
  - Understand this file as “state shimming”: it temporarily mutates device state to emulate old API contracts, then restores prior state.
  - Debug viewport issues by tracing version conversion (`SetViewport` vs `SetViewport2`) and clip-space matrix updates first.

