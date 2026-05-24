# Research: sources/gaming/gamescope/src/steamcompmgr.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/gamescope/src/steamcompmgr.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/gamescope/src/steamcompmgr.cpp/chunk-8fbfa77ac452-00001-of-00002_research.md` |
| 2 | 262144-286150 | `Docs/researches/chunks/sources/gaming/gamescope/src/steamcompmgr.cpp/chunk-8fbfa77ac452-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8fbfa77ac452-00001-of-00002`

## `sources/gaming/gamescope/src/steamcompmgr.cpp` (chunk `00001/00002`)

### Purpose
This chunk is the core compositor/control plane for Gamescope’s Xwayland path: window tracking, focus arbitration, commit ingestion, composition layer building, color/HDR pipeline setup, cursor handling, screenshot capture, runtime property control, and X11 event dispatch.

### Important symbols and configuration
- `global_focus_t`, `focus_t`, `g_VirtualConnectorFocuses`, `MakeFocusDirty()`:
  Primary focus model across Xwayland/XDG + virtual connectors (including VR split keyboard/mouse focus behavior).
- `paint_all(...)`, `paint_window(...)`, `paint_window_commit(...)`:
  Builds `FrameInfo_t` scene layers (base, override, overlays, cursor, mura plane), blur, scaling, FSR/NIS flags, VRR options, and presents via backend connector.
- `create_color_mgmt_luts(...)`, `update_color_mgmt()`, `g_ColorMgmt*`, screenshot LUTs:
  Dynamic LUT generation for SDR/HDR transforms, tonemapping, night mode, gamut mapping, and optional external LUT/look overrides.
- `MouseCursor` class:
  XFixes cursor image ingestion, scaling, hotspot mapping, nested feedback, texture upload, hide/suspend policy.
- Commit flow: `import_commit(...)`, `update_wayland_res(...)`, `handle_done_commit(...)`, `handle_done_commits_xwayland/xdg(...)`:
  Imports wl buffers -> Vulkan textures, tracks present timing/fences/FIFO behavior, and promotes completed commits into render state.
- X11 control surface:
  `handle_property_notify(...)` processes a very large set of root/window atoms for runtime control (scaling, HDR, blur, VRR, screenshots, focus control, Xwayland server create/destroy, reshade, mura, etc.).
- Startup path:
  `init_xwayland_ctx(...)` performs X extension checks, atom registration, compositor ownership (`_NET_WM_CM_Sn`), root event selection, initial window scan, cursor init.
- CLI/entry (partial):
  `steamcompmgr_main(...)` parses options and initializes runtime state (truncated in this chunk).

### Dependencies
- Heavy X11 stack: `Xlib`, `Xrender`, `Xdamage`, `Xfixes`, `Xshape`, `Xres`, `XI2`, `XComposite`.
- Wayland/wlroots integration via `wlserver`, `wlr_surface`, `wlr_buffer`.
- Vulkan renderer/backend abstractions (`CVulkanTexture`, backend connector/fb/blob, `vulkan_*` helpers).
- Optional subsystems: PipeWire (`HAVE_PIPEWIRE`), AVIF (`HAVE_AVIF`), ReShade pipeline, GPU trace (`gpuvis`), convar/command framework.

### Integration role
This file appears to be the central orchestrator between:
- X11 window/event world,
- Wayland surface/commit world,
- Vulkan composition/presentation world,
- Runtime control channels (X atoms + convars + CLI).
It is effectively the compositor “brain” where policy and per-frame execution meet.

### Risks and maintenance concerns
- Very large global mutable state (`g_*`) with cross-cutting side effects; hard to reason about ordering.
- Concurrency complexity across waiter threads, commit queues, detached screenshot/stats threads, and wlserver locks.
- Potential safety/robustness issues:
  - `vsprintf` in `stats_printf` (fixed buffer, overflow risk).
  - Manual memory/FILE handling and many ad hoc error paths.
  - Property-driven file path loading (`set_mura_overlay`, LUT overrides) without broader validation policy.
- Focus heuristics are extensive and app-specific (special cases for Wine/Steam/game IDs), likely regression-prone.
- Single translation unit contains many responsibilities, making testing/refactoring difficult.

### Study notes
- Best pipeline to trace first:
  1. X/Wayland events -> `update_wayland_res` / commit queue updates  
  2. done-commit promotion -> `handle_done_commit*`  
  3. focus recomputation -> `determine_and_apply_focus`  
  4. frame build/present -> `paint_all`.
- For behavior tuning, prioritize atom handlers in `handle_property_notify(...)`; most runtime switches land there.
- This is only chunk 1/2; `steamcompmgr_main` and likely some main-loop teardown/remaining paths are incomplete in this view.

### Chunk 2: `chunk-8fbfa77ac452-00002-of-00002`

## [sources/gaming/gamescope/src/steamcompmgr.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/gamescope/src/steamcompmgr.cpp) (chunk-8fbfa77ac452-00002-of-00002)

- **Purpose**
  - Runs the compositor’s main runtime loop after backend/X setup, driving event dispatch, vblank timing, focus/connector management, repaint decisions, presentation signaling, and shutdown.
  - Exposes small helpers for querying current input surface/cursor and mapping XID to surface info.

- **Important symbols/configuration**
  - Global/state flags and counters: `g_bRun`, `hasRepaint`, `hasRepaintNonBasePlane`, `g_bForceRepaint`, `inputCounter`, `g_bFSRActive`, `g_bOutputHDREnabled`, `g_bAppWantsHDRCached`.
  - X11 root properties updated here: `gamescopeInputCounterAtom`, `gamescopeFSRFeedback`, `gamescopeHDROutputFeedback`, `gamescopeColorAppWantsHDRFeedback`, `gamescopeColorAppHDRMetadataFeedback`.
  - Virtual connector/focus map lifecycle: `g_VirtualConnectorFocuses`, `cv_backend_virtual_connector_strategy`, `s_KeysToClose`.
  - Flip/pacing control knobs: `cv_tearing_enabled`, `cv_adaptive_sync_ignore_overlay`, `cv_adaptive_sync_overlay_cycles`, `g_nSteamCompMgrTargetFPS`.
  - HDR/color objects: `g_ColorMgmt.pending.appHDRMetadata`, `s_scRGB709To2020Matrix`.
  - Startup VRAM capacity import from `/sys/fs/cgroup/dmem.capacity` into `g_vramCapacities`.

- **Dependencies**
  - X11/XWayland APIs: `XChangeProperty`, `XFlush`, `XSendEvent`, `XDeleteProperty`.
  - Wayland server integration: `wlserver_get_xwayland_server`, `wlserver_lock/unlock`, mode updates.
  - Backend/Vulkan path: swapchain/output image recreation, connector VRR state, frame end callback.
  - Optional PipeWire (`#if HAVE_PIPEWIRE`) and script hook system (`OnPostPaint`).

- **Integration role**
  - Central orchestrator between client commits, compositor timing, backend presentation, and UI/overlay behavior.
  - Bridges app-facing feedback (atoms/properties) with backend state (HDR/VRR/output size/refresh).
  - Coordinates per-focus painting policy across normal, async-tearing, and VRR modes.

- **Risks and edge cases**
  - High global-state coupling and acknowledged race-prone update ordering (comment explicitly notes non-atomic output state updates).
  - Heuristic-heavy paint/flip policy may cause corner-case stutter/latency (overlay suppression, async fallback, VRR in-flight present guard).
  - Window-close path only supports XWayland (`Wayland windows not supported yet` branch).
  - Startup sysfs read appears to omit `fclose`/`free(line)` in shown chunk; likely minor one-time leak if not handled elsewhere.
  - Hardcoded Steam focus behavior mutates upscaler/filter at runtime (`XXX ... this is bad` comment), increasing policy complexity.

- **Study notes**
  - Follow call chain around `paint_all`, `handle_done_commits_xwayland`, `steamcompmgr_check_xdg`, and `handle_presented_xwayland` to map frame lifecycle end-to-end.
  - Inspect `global_focus_t::IsDirty()` and `determine_and_apply_focus()` for focus churn behavior under multi-connector mode.
  - Verify where `g_bForceRepaint`, `hasRepaintNonBasePlane`, and `g_HeldCommits` are set to understand repaint triggers and async eligibility.
  - Helper APIs at end:
    - `steamcompmgr_get_server_input_surface(idx)` returns focused XWayland main surface.
    - `lookup_x11_surface_info_from_xid(...)` does locked `find_win(..., include_children=true)` lookup.
    - `steamcompmgr_get_current_cursor()` / `steamcompmgr_get_server_cursor(idx)` expose cursor objects for input subsystems.
