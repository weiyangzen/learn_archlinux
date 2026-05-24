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
