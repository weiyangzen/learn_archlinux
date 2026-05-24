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
