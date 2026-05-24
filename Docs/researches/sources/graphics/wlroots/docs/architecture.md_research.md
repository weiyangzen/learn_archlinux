# Research: sources/graphics/wlroots/docs/architecture.md

Source group: `group-022278-e0de9a53d4b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/docs/architecture.md`
- **Purpose**: High-level map of wlroots’ modular architecture, explaining how compositors can adopt only needed subsystems (backend-only, protocol-only, etc.).
- **Important symbols/configuration**: Core module concepts are `backends`, `renderers`, protocol layers (`wl_compositor`, `wl_surface`, `wl_seat`, `wl_shm`, linux-dmabuf, xdg-shell, layer-shell, Xwayland), helpers (`wlr_output_layout`, `wlr_cursor`, `wlr_scene`), and learning reference `tinywl`.
- **Dependencies**: Mentions runtime/stack dependencies and interfaces: DRM, libinput, Wayland, X11, OpenGL ES 2, Vulkan, Pixman, DMA-BUF, Xwayland, plus Wayland protocol objects and shell protocols.
- **Integration role**: Acts as the conceptual glue for how device I/O (backends), drawing (renderers), protocol semantics (shells/plumbing), and compositor convenience helpers compose into a functioning Wayland compositor.
- **Risks/constraints**: “Modular” can hide complexity at boundaries (buffer import, sync, multi-backend composition, shell semantics). Choosing minimal modules may still require careful compatibility handling between backend, renderer, and protocol choices.
- **Study notes**: Good onboarding sequence is backend lifecycle -> renderer/buffer flow -> protocol object model -> `wlr_scene` orchestration. `tinywl` is the practical anchor for tracing these abstractions in code.

### `sources/graphics/wlroots/docs/env_vars.md`
- **Purpose**: Central reference of wlroots environment-variable controls for backend selection, renderer behavior, DRM tuning, scene debugging, and generic session/display probing.
- **Important symbols/configuration**: Key knobs include `WLR_BACKENDS`, `WLR_RENDERER`, `WLR_DRM_DEVICES`, `WLR_NO_HARDWARE_CURSORS`, `WLR_RENDERER_FORCE_SOFTWARE`, `WLR_RENDER_NO_EXPLICIT_SYNC`, scene debug flags (`WLR_SCENE_*`), and generic probes (`DISPLAY`, `WAYLAND_DISPLAY`, `WAYLAND_SOCKET`).
- **Dependencies**: Tied to backend/renderer stacks and platform services: DRM/KMS (atomic vs legacy), libliftoff, EGL modifiers, Xwayland binary path, logind session (`XDG_SESSION_ID`), X cursor assets (`XCURSOR_PATH`).
- **Integration role**: Operational override layer used at runtime for diagnosis, platform bring-up, fallback behavior, and forcing deterministic compositor startup paths without recompilation.
- **Risks/constraints**: Many flags are debug/workaround switches that can degrade behavior or mask bugs (e.g., disabling explicit sync/modifiers, forcing software paths, disabling direct scanout/visibility logic). Mis-set env can produce misleading performance/stability results.
- **Study notes**: Treat this as a troubleshooting matrix: first pin backend/renderer (`WLR_BACKENDS`, `WLR_RENDERER`), then narrow DRM/scanout/sync issues, then enable scene debug flags only long enough to isolate rendering correctness problems.

