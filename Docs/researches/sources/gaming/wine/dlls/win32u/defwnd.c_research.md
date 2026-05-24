# Research: sources/gaming/wine/dlls/win32u/defwnd.c

Source group: `group-019631-ab4fbcd21ae0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/win32u/dc.c`

- **Purpose:** Core win32u GDI Device Context (DC) lifecycle/state manager: allocate/free DCs, initialize defaults, manage save/restore stacks, mapping transforms, bounds tracking, layout, gamma ramp calls, and driver dispatch via `PHYSDEV`.
- **Important symbols/config:**
  - `alloc_dc_ptr()`, `free_dc_ptr()`, `get_dc_ptr()`, `release_dc_ptr()` define DC ownership/refcount/thread affinity rules.
  - `DC_ATTR` pool (`alloc_dc_attr()`/`free_dc_attr()`) uses allocation-granularity virtual memory buckets protected by `dc_attr_lock`.
  - `set_initial_dc_state()` defines canonical default GDI state (map mode, colors, alignment, transforms, etc.).
  - `DC_UpdateXforms()`, `DC_InvertXform()`, `construct_window_to_viewport()` maintain world/page/device transforms.
  - Exported NtGdi entrypoints (`NtGdiOpenDCW`, `NtGdiCreateCompatibleDC`, `NtGdiSaveDC`, `NtGdiRestoreDC`, `NtGdiGet/Set*`).
- **Dependencies:** `ntgdi_private.h` internals, driver vtables (`gdi_dc_funcs`, `PHYSDEV`), stock object refcounting, OpenGL drawable hooks, region/path helpers, and user-side helpers (`delete_dce`, `update_dc_clipping`, `NtUserSelectPalette`).
- **Integration role:** This is the DC state backbone used by USER painting/DCE code; `dce.c` attaches `struct dce` through `set_dc_dce()/get_dc_dce()`, marks dirty/disabled via `set_dce_flags()`, and relies on `reset_dc_state()` behavior.
- **Risks/edge cases:**
  - Strict per-thread DC ownership in `get_dc_ptr()` can reject cross-thread use.
  - Save/restore copies many fields manually; omissions/regressions are easy.
  - Gamma ramp validator (`check_gamma_ramps`) may reject app-provided ramps for compatibility-sensitive games.
  - DC deletion path must avoid deleting “busy” DCs (refcount guard).
- **Study notes:** Trace flow `NtUserGetDCEx` (in `dce.c`) → `update_visible_region`/dirty flags → `update_dc()` calls before state-sensitive operations. For transform bugs, focus on `NtGdiComputeXformCoefficients` callers and `DC_UpdateXforms()` reselection behavior.

---

## FILE: `sources/gaming/wine/dlls/win32u/dce.c`

- **Purpose:** USER-side Device Context Entry (DCE) and paint pipeline manager: DC caching/ownership (`GetDC`/`ReleaseDC`), visible region computation, window-surface creation/flush, redraw/update region orchestration, and scroll/paint helpers.
- **Important symbols/config:**
  - `struct dce` + global `dce_list`; fixed `DCE_CACHE_SIZE 64`.
  - `NtUserGetDCEx()` is the central allocator/reuser with DCX flag normalization and clip-region handling.
  - `update_visible_region()` talks to Wine server (`get_visible_region`) then installs vis region/surface via `set_visible_region`.
  - Window surface subsystem: `window_surface_create/release/flush`, `create_window_surface`, scaled/offscreen/dummy surfaces, layered/shape handling.
  - Paint/update entrypoints: `NtUserBeginPaint`, `NtUserEndPaint`, `NtUserRedrawWindow`, `NtUserGetUpdateRgn/Rect`, `NtUserScrollWindowEx`.
- **Dependencies:** `ntuser_private.h`, Wine server protocol requests (`get_visible_region`, `redraw_window`, `get_update_region`), driver callbacks (`user_driver->pCreateWindowSurface`, `pGetDC`, `pReleaseDC`), GDI region/bitmap APIs, OpenGL drawable helpers.
- **Integration role:** Bridges USER window invalidation semantics to GDI DC state and backend surfaces. It is the glue between window manager state, server-side dirty regions, and actual blit/flush behavior.
- **Risks/edge cases:**
  - Locking complexity (`user_lock`, surface mutexes, interlocked dirty/disable flags) is race-prone.
  - Cache reuse logic plus `clip_rgn` mutation is subtle; one path intentionally keeps stale clip object semantics for Windows compatibility.
  - Cross-process invalidation explicitly unsupported, forcing conservative vis-region updates.
  - Scroll/update logic combines multiple regions and caret behavior; regressions likely around large scroll deltas and child windows.
- **Study notes:** For paint bugs, follow `NtUserRedrawWindow` → `send_ncpaint`/`send_erase` → `NtUserBeginPaint`. For rendering artifacts, inspect `window_surface_flush()` bounds accumulation and scaled-surface DPI mapping.

---

## FILE: `sources/gaming/wine/dlls/win32u/defwnd.c`

- **Purpose:** Default window procedure implementation for non-client behavior and generic message fallback: frame/caption drawing, hit testing, system commands, text/icon state, painting defaults, keyboard/menu semantics, and desktop proc specialization.
- **Important symbols/config:**
  - `default_window_proc()` giant message switch handling WM_NC*, WM_SYSCOMMAND, WM_PRINT, WM_GET/SETTEXT, icon/cursor/menu/key flows.
  - Non-client geometry/drawing helpers: `adjust_window_rect`, `handle_nc_calc_size`, `handle_nc_hit_test`, `nc_paint`, `draw_nc_caption`, button painters.
  - Move/size engine: `sys_command_size_move()` with modal message loop, min/max constraints, drag-full-windows behavior (`SPI_GETDRAGFULLWINDOWS`).
  - Desktop specialization: `desktop_window_proc()` handles display-change geometry propagation.
- **Dependencies:** USER/GDI internals (`ntuser_private.h`, `ntgdi_private.h`), menu/scroll/caret helpers, system metrics/colors/fonts, hooks (`WH_CBT`, `WH_SHELL`), DPI conversion utilities.
- **Integration role:** This is the fallback behavior layer many windows rely on when class/window proc does not override a message. It consumes DCE/DC services (`NtUserGetDCEx`, `NtUserBeginPaint`, `offset_viewport_org`) and drives visible OS-like window behavior.
- **Risks/edge cases:**
  - Very large switch with mixed responsibilities; behavior regressions can be message-order sensitive.
  - Interactive move/size loops are reentrancy-heavy and depend on capture/message filtering correctness.
  - Non-client hit-testing depends on style/ex-style/DPI/layout RTL interactions; easy source of off-by-one issues.
  - Global static key-tracking state (`f10_key`, `menu_sys_key`) can be sensitive in multi-window/thread scenarios.
- **Study notes:** Start with WM_NC* path (`WM_NCCALCSIZE`, `WM_NCHITTEST`, `WM_NCPAINT`, `WM_NCLBUTTONDOWN`) to understand frame behavior, then WM_SYSCOMMAND handling for move/size/min/max/close. For DPI bugs, inspect conversions around hit-test and caption/menu rendering.

