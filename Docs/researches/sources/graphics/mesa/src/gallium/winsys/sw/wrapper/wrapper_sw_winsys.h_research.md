# Research: sources/graphics/mesa/src/gallium/winsys/sw/wrapper/wrapper_sw_winsys.h

Source group: `group-021372-b9ab784239c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/winsys/sw/wrapper/meson.build`
- **Purpose**: Defines `libwsw`, a static helper library implementing the software winsys wrapper (`wrapper_sw_winsys.c/.h`).
- **Important build configuration**:
  - `static_library('wsw', ...)` and `build_by_default: false` indicate this is an internal, opt-in component (consumed by other Mesa targets, not always built standalone).
  - `gnu_symbol_visibility: 'hidden'` keeps symbols private unless explicitly exported.
  - Includes Gallium/core include dirs: `inc_gallium`, `inc_include`, `inc_src`, `inc_gallium_aux`.
  - Depends on `idep_mesautil`.
- **Dependencies / integration role**: Build-level glue connecting wrapper code into Gallium winsys stack.
- **Risks**:
  - Hidden visibility can break downstream direct linkage if callers assume exported symbols.
  - Not built by default can hide regressions unless a target enabling it is covered by CI.
- **Study notes**: Trace where `libwsw` is linked in parent Meson files to identify runtime users and test coverage paths.

### `sources/graphics/mesa/src/gallium/winsys/sw/wrapper/wrapper_sw_winsys.c`
- **Purpose**: Adapts a `pipe_screen`/`pipe_context` to the `sw_winsys` interface so software rasterizers can operate through Gallium resources/handles.
- **Key symbols and behavior**:
  - `struct wrapper_sw_winsys`: owns `sw_winsys` vtable, wrapped `pipe_screen`, created `pipe_context`, and chosen texture target (`2D` vs `RECT`).
  - `struct wrapper_sw_displaytarget`: wraps `pipe_resource`, active `pipe_transfer`, map refcount (`map_count`), cached stride/pointer.
  - Vtable hooks:
    - format support: `wsw_is_dt_format_supported`
    - resource lifecycle: `wsw_dt_create`, `wsw_dt_from_handle`, `wsw_dt_get_handle`, `wsw_dt_destroy`
    - CPU access: `wsw_dt_map` / `wsw_dt_unmap`
    - winsys teardown: `wsw_destroy`
  - Entry points:
    - `wrapper_sw_winsys_wrap_pipe_screen(screen)` creates wrapper + context.
    - `wrapper_sw_winsys_dewrap_pipe_screen(ws)` destroys wrapper/context but intentionally returns screen without destroying it.
- **Dependencies**:
  - Gallium pipe interfaces (`pipe_screen`, `pipe_context`, `pipe_resource`, `pipe_transfer`).
  - `frontend/sw_winsys.h` contract.
  - Utility helpers/macros (`CALLOC_STRUCT`, `FREE`, `pipe_texture_map` helpers).
- **Integration role**:
  - Bridge layer between software winsys consumers and Gallium driver resource management.
  - Enables handle import/export (`resource_from_handle` / `resource_get_handle`) for framebuffer-write usage.
- **Risks / edge cases**:
  - `wsw_dt_map` ignores incoming `flags` and always uses `PIPE_MAP_READ_WRITE`.
  - Error path in `wsw_dt_map` calls `texture_unmap` on potentially uninitialized `tr` after failed map.
  - `alignment` argument in create is explicitly ignored.
  - Stride consistency only asserted (`assert(tr->stride == wdt->stride)`), not handled in release builds.
  - `map_count` relies on balanced map/unmap by callers; misuse can leak mappings or trip asserts.
  - `wsw_destroy` destroys wrapped screen; callers needing screen ownership must use dewrap path correctly.
- **Study notes**:
  - Compare this wrapper’s map/unmap/error handling with other Gallium winsys wrappers for consistency.
  - Check callers to confirm whether `flags`/`alignment` are expected to matter.
  - Validate ownership expectations between `wrap`+`destroy` vs `dewrap` lifecycle flows.

### `sources/graphics/mesa/src/gallium/winsys/sw/wrapper/wrapper_sw_winsys.h`
- **Purpose**: Public interface for creating/removing the sw-winsys wrapper around a `pipe_screen`.
- **Important symbols**:
  - `wrapper_sw_winsys_wrap_pipe_screen(struct pipe_screen *screen)`
  - `wrapper_sw_winsys_dewrap_pipe_screen(struct sw_winsys *sw_winsys)`
- **Dependencies**: Forward declarations only (`struct sw_winsys`, `struct pipe_screen`), minimizing header coupling.
- **Integration role**:
  - Small API boundary used by external Gallium components needing the wrapper.
  - Documents lifecycle distinction: normal `destroy` frees screen; `dewrap` returns screen without destroying.
- **Risks**:
  - Misusing destroy path can cause double-destroy or leaked screen ownership.
  - Header guard uses `WRAPPER_SW_WINSYS` (non `_H` suffix); fine but easier to collide than longer guards.
- **Study notes**:
  - Audit call sites for explicit ownership transitions when switching between wrapped and dewrapped screen flows.

