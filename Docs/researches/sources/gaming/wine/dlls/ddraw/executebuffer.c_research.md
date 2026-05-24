# Research: sources/gaming/wine/dlls/ddraw/executebuffer.c

Source group: `group-018724-fe830ed09a84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ddraw/executebuffer.c`
- **Purpose:** Implements legacy `IDirect3DExecuteBuffer` and the execute-buffer interpreter (`d3d_execute_buffer_execute`) for old Direct3D execute instruction streams.
- **Important symbols/configuration:** `d3d_execute_buffer_execute`, `d3d_execute_buffer_SetExecuteData`, `d3d_execute_buffer_init`, COM vtable `d3d_execute_buffer_vtbl`, handle translation via `ddraw_get_object(..., handle - 1, type)`, buffer ownership flag `need_free`.
- **Dependencies:** Heavy coupling to `wined3d` buffer/map/draw APIs, Direct3D 3 interface calls (`IDirect3DDevice3_Set*`), declaration lookup `ddraw_find_decl`, global handle table object lookup, and ddraw device state helpers (`d3d_device_apply_state`, `d3d_device_sync_surfaces`).
- **Integration role:** Bridges legacy execute opcodes (`D3DOP_*`) to modern draw/state calls, including dynamic index-buffer synthesis for line/triangle opcodes and vertex processing into TL vertices for downstream rendering.
- **Risks:** Opcode parsing trusts stream structure; malformed `bSize`/`wCount` can desynchronize parsing. `Lock`/`GetMaterial`-style size copying pattern appears here too (`memcpy` using caller-provided size). Many opcodes are partial (`FIXME`/`WARN`), so behavior differs for unimplemented flags/ops. Branching opcode can jump via relative offset with minimal validation.
- **Study notes:** Key dataflow is `SetExecuteData` staging vertices into internal src/dst buffers, then `execute` consuming instruction stream. Handle space is 1-based externally and converted internally by subtracting 1. Dynamic index ring behavior (`index_pos`, `NOOVERWRITE` vs `DISCARD`) is central for perf/compat.

## `sources/gaming/wine/dlls/ddraw/light.c`
- **Purpose:** Implements legacy `IDirect3DLight` object and maps `D3DLIGHT`/`D3DLIGHT2` semantics onto device7 light state.
- **Important symbols/configuration:** `light_update`, `light_activate`, `light_deactivate`, `d3d_light_SetLight`, `active_viewport`, `active_light_index`, `D3DLIGHT_ACTIVE`, `D3DLIGHT_NO_SPECULAR`.
- **Dependencies:** Depends on viewport/device linkage (`active_viewport->active_device`, `current_viewport`), viewport light-index allocator/free helpers, and `IDirect3DDevice7_SetLight` / `LightEnable`.
- **Integration role:** Keeps legacy light objects synchronized with active viewport/device, translating old struct variants into `D3DLIGHT7` and enabling/disabling runtime light slots.
- **Risks:** `QueryInterface` is stubbed to `E_NOINTERFACE` for all requests (nonstandard COM behavior risk for apps expecting `IUnknown`/self QI). `GetLight` copies `lpLight->dwSize` bytes without local validation, so caller-provided size correctness matters.
- **Study notes:** Activation is viewport-scoped, not globally device-scoped. Light mutability is protected by `wined3d_mutex_lock`, indicating concurrent state safety expectations across ddraw components.

## `sources/gaming/wine/dlls/ddraw/main.c`
- **Purpose:** Core module bootstrap for ddraw: object creation entrypoints, enumeration APIs, class factory, DLL lifecycle, and global handle table management.
- **Important symbols/configuration:** `DDRAW_Create`, `DirectDrawCreate`, `DirectDrawCreateEx`, `DirectDrawEnumerateExA`, `DllGetClassObject`, `DllMain`, globals `global_ddraw_list`, `global_handle_table`, `force_refresh_rate`.
- **Dependencies:** `wined3d_create`/adapter-output queries, COM interfaces (`IDirectDraw*`, `IClassFactory`), Win32 registry (`HKLM\Software\Microsoft\DirectDraw\ForceRefreshRate`), window class registration for hidden ddraw windows, Wine exception wrappers for callback faults.
- **Integration role:** Acts as ddraw’s process-level coordinator: creates ddraw instances, exposes COM class objects, enumerates adapters/outputs for legacy API expectations, and tracks global object/handle cleanup diagnostics on detach.
- **Risks:** Handle table operations are manual and type-checked but globally shared, so misuse elsewhere can leak or leave stale entries. Enumeration callback execution is app-controlled and guarded with page-fault handling, but behavior remains callback-dependent. Some flags/features are `FIXME` or partially supported.
- **Study notes:** Important compatibility details include forcing legacy FFP lighting for non-`IDirectDraw7`, dual enumeration behavior for Battle.net expectations, and module pinning to avoid unload-while-windowproc-active crashes.

## `sources/gaming/wine/dlls/ddraw/material.c`
- **Purpose:** Implements `IDirect3DMaterial`/`2`/`3` compatibility object with shared backing state and handle allocation.
- **Important symbols/configuration:** unified core via `d3d_material3_*`, interface forwarding in v1/v2 wrappers, `material_activate`, per-material handle `Handle` allocated through `ddraw_allocate_handle`.
- **Dependencies:** Global ddraw handle table for `D3DMATERIALHANDLE`, `unsafe_impl_from_IDirect3DDevice*` bridge helpers, `IDirect3DDevice7_SetMaterial` for actual activation, `wined3d_mutex_lock` for state safety.
- **Integration role:** Provides cross-version COM surface while storing one canonical material blob and exposing device-usable handle references for legacy execute/state paths.
- **Risks:** `SetMaterial`/`GetMaterial` copy based on caller `dwSize` without strict bounds validation shown here; malformed sizes can truncate or overread caller buffers. Handle lifecycle relies on proper release; leaked materials leave handle entries until teardown warnings.
- **Study notes:** Versioning pattern is representative: one implementation (`Material3`) with v1/v2 method shims. Activation only sends D3D7 material subset (`diffuse/ambient/specular/emissive/power`) derived from stored legacy struct.

## `sources/gaming/wine/dlls/ddraw/palette.c`
- **Purpose:** Implements `IDirectDrawPalette` wrapper over `wined3d_palette`, including refcounting, entry updates, and capability reporting.
- **Important symbols/configuration:** `ddraw_palette_SetEntries`, `ddraw_palette_GetEntries`, `palette_size(flags)`, `ddraw_palette_init`, mutable `ddraw_palette_vtbl` (comment notes wrapper expectations), flags mapping to `WINED3D_PALETTE_*`.
- **Dependencies:** `wined3d_palette_create/set_entries/get_entries/decref`, global ddraw primary surface linkage (`ddraw->primary->palette`), frontbuffer refresh hook `ddraw_surface_update_frontbuffer`.
- **Integration role:** Translates DirectDraw palette capabilities and entry operations into wined3d palette objects; triggers primary-surface present update when primary palette changes.
- **Risks:** Correctness depends on flag-derived entry count; invalid caps rejected, but app misuse in ranges/counts is delegated to wined3d return paths. Releasing palette affects primary-surface palette pointer; stale external assumptions can break app behavior.
- **Study notes:** Palette ownership keeps a ref on parent ddraw (`ifaceToRelease`) to stabilize parent lifetime. `Initialize` intentionally returns `DDERR_ALREADYINITIALIZED`, matching COM object already-initialized semantics.

