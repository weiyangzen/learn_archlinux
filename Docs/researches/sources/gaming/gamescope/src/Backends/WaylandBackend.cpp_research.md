# Research: sources/gaming/gamescope/src/Backends/WaylandBackend.cpp

Source group: `group-017871-342eda867819`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/gamescope/src/Backends/WaylandBackend.cpp`

### Purpose
Implements the nested Wayland backend for gamescope: creates Wayland surfaces/planes, imports DMA-BUF frames, presents/composites layers, forwards input events into `wlserver`, manages cursor/relative pointer, and negotiates HDR/color-management/fractional-scale behavior with the host compositor.

### Important symbols and configuration
- Core classes:
  - `CWaylandBackend`: backend lifecycle, Wayland globals binding, polling, cursor/selection handling, dmabuf import, capability reporting.
  - `CWaylandConnector`: virtual display connector, 8-plane present path, fullscreen state, HDR/EDID exposure, nested hints bridge.
  - `CWaylandPlane`: per-surface state (toplevel/subsurfaces), viewport/scaling, per-plane color metadata, presentation feedback.
  - `CWaylandFb`: host `wl_buffer` wrapper with compositor acquire/release ref tracking.
  - `CWaylandInputThread`: separate queue/thread for seat/pointer/keyboard/relative motion forwarding.
- Key structs/helpers:
  - `WaylandPlaneState`, `WaylandPlaneColorState`, `WaylandOutputInfo`, `ClipPlane`, `CreateShmBuffer`, fractional scale converters.
- Protocol listeners/macros:
  - Heavy callback wiring via `WAYLAND_USERDATA_TO_THIS` / `LIBDECOR_USERDATA_TO_THIS`.
  - Tagging via `wl_proxy_set_tag` and checks (`IsGamescopeToplevel/Plane/Proxy`) to filter relevant events.
- Runtime knobs (`ConVar` / globals):
  - Input behavior: `cv_wayland_mouse_warp_without_keyboard_focus`, `cv_wayland_mouse_relmotion_without_keyboard_focus`.
  - Buffer modifiers: `cv_wayland_use_modifiers`.
  - HDR behavior: `cv_hdr_enabled`, `cv_wayland_hdr10_saturation_scale`, global HDR flags.
  - Composition/visibility/fullscreen controlled by many globals (`g_bFullscreen`, filters, debug flags, etc.).

### Dependencies
- Wayland core + protocol extensions: `xdg-shell`, `linux-dmabuf`, `viewporter`, `presentation-time`, `fractional-scale`, pointer constraints/relative pointer, primary selection, toplevel icon, color management (`frog` and `wp_color_manager_v1`).
- `libdecor` for toplevel window/frame handling.
- Vulkan/gamescope internals: `vulkan_*` composition path, `backend.h` abstractions, `wlserver` input injection, `vblankmanager`, `steamcompmgr`, EDID patching.

### Integration role
- Acts as the adapter between gamescope’s backend abstraction and a host Wayland compositor.
- Present path:
  - Direct multi-plane submission when possible.
  - Falls back to `vulkan_composite` when filters/effects/HDR constraints require full composition.
- Feeds timing/VRR state via presentation feedback (`wp_presentation_feedback`) into vblank timing and refresh updates.
- Exposes nested-hints controls (cursor, relative mode, title/icon, clipboard/primary selection) to app-facing layers.
- Supports virtual connectors (`UsesVirtualConnectors = true`) and patches EDID/DXVK HDR env according to negotiated HDR capability.

### Risks / weak spots
- Global output state (`g_nOutputWidth/Height/Refresh`, fullscreen, etc.) is shared and noted in TODOs as problematic for multi-display/virtual-connector scaling.
- Threading complexity: input thread + main thread both interact with Wayland/display state; correctness depends on queue/proxy wrapping and atomic/shared-state discipline.
- Several callbacks are stubs/no-ops (`Output_*`, some image-description handlers), so protocol data may be partially ignored.
- Blocking `wl_display_roundtrip` calls (including during plane init/color-info update) can impact responsiveness.
- Manual lifetime management of many Wayland objects increases leak/use-after-free risk if future edits miss destroy/unref symmetry.
- Clipboard send paths assume non-null shared strings when source callbacks fire.

### Study notes
- Trace end-to-end present decision logic in `CWaylandConnector::Present` (direct planes vs Vulkan composite).
- Follow color-management branches separately:
  - `wp_color_manager_v1` parametric description path.
  - `frog_color_management` fallback path.
- Review input gating behavior around keyboard focus and relative mode (`cv_wayland_*_without_keyboard_focus`) to understand nested input policy.
- For further context, inspect corresponding backend interfaces and wlserver consumers to see how injected events/timing are consumed.

