# Research: sources/graphics/xserver/hw/xwayland/xwayland-window-buffers.h

Source group: `group-022490-83e2a2c29a39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xwayland/xwayland-screen.c`
- **Purpose:** Core Xwayland screen lifecycle and event pump: parses CLI flags, connects to Wayland globals, wires Xorg screen hooks, dispatches/flushes Wayland events, and coordinates window/output/seat teardown.
- **Important symbols/config:** `xwl_screen_init`, `xwl_close_screen`, `xwl_screen_roundtrip`, `xwl_screen_validate_options`; `_XWAYLAND_ALLOW_COMMITS` atom; mode flags (`-rootless`, `-fullscreen`, `-geometry`, `-host-grab`, `-hidpi`, `-clipboard`, glamor/libdecor/EI toggles); `DEFAULT_DPI`.
- **Dependencies:** Xorg DIX/FB/RandR plumbing, Wayland core (`wl_display`, `wl_registry`, `wl_surface`), protocol extensions (xdg-shell, viewporter, xdg-output, fractional-scale, tearing-control, drm-lease, primary-selection), optional glamor/libdecor/EI.
- **Integration role:** Central coordinator that installs function overrides (`RealizeWindow`, `DestroyWindow`, `SetShape`, etc.), registers callbacks (property/root finalize/XACE), and manages global protocol objects used by `xwayland-window`, `xwayland-output`, `xwayland-selection`, `xwayland-shm`.
- **Risks:** Event-loop correctness (`prepare_read`/`wait_flush` state machine), callback ordering during shutdown, protocol availability assumptions per mode, and compatibility hacks (fake `GrabServer` success for non-WM clients).
- **Study notes:** Track rootful vs rootless branches first; then follow registry binding paths to see which downstream modules become active.

## `sources/graphics/xserver/hw/xwayland/xwayland-screen.h`
- **Purpose:** Declares `struct xwl_screen` and public screen-level APIs.
- **Important symbols/config:** Large state carrier for protocol handles, screen hooks, feature flags (`rootless`, `fullscreen`, `hidpi`, `clipboard`, etc.), lists (`output_list`, `seat_list`, drm lease lists), and scaling fields (`global_surface_scale`).
- **Dependencies:** Pulls in key module headers (`window`, `output`, `glamor`, `drm-lease`, `dmabuf`, `selection`) and optional libdecor.
- **Integration role:** Shared contract across most Xwayland modules; virtually all subsystems read/write this struct.
- **Risks:** High coupling; field additions can silently break invariants. Header declares `xwl_screen_verify_command_line` while implementation shown uses `xwl_screen_validate_options` (potential API drift to verify in tree).
- **Study notes:** Treat this as the map of subsystem ownership and lifetime.

## `sources/graphics/xserver/hw/xwayland/xwayland-selection.c`
- **Purpose:** Bidirectional X11 <-> Wayland clipboard/primary selection bridge, including MIME/atom mapping and data transfer.
- **Important symbols/config:** `struct xwl_selection`, `struct xwl_selection_attrs`; bridge atoms (`XWAYLAND_CLIPBOARD`, `XWAYLAND_PRIMARY`, `..._TARGETS`); MIME limits `MAX_OFFER_MIME_TYPES`; payload limit via `maxBigRequestSize`; no-INCR policy.
- **Dependencies:** X selection callbacks (`SelectionBridgeCallback`, `SelectionCallback`, `PropertyStateCallback`), Wayland data-device + primary-selection protocols, FD I/O (`SetNotifyFd`, nonblocking pipe reads/writes).
- **Integration role:** Owns an internal bridge window, becomes synthetic selection owner for data imported from Wayland, and exports X11 owner data to Wayland sources on demand.
- **Risks:** INCR unsupported (explicitly rejected), potential truncation at big-request payload cap, serial/generation race handling complexity, and stall/partial-write behavior on slow readers.
- **Study notes:** Two directions to study separately: Wayland->X prefetch/read batches vs X->Wayland lazy send queue.

## `sources/graphics/xserver/hw/xwayland/xwayland-selection.h`
- **Purpose:** Minimal public API for selection bridge lifecycle.
- **Important symbols/config:** `xwl_selection_init`, `xwl_selection_fini`.
- **Dependencies:** `xwayland-types.h` (`struct xwl_seat`).
- **Integration role:** Called from seat/input lifecycle to attach selection bridge once data device exists.
- **Risks:** Tiny surface area, but lifecycle ordering is critical (must match seat/device availability).
- **Study notes:** Use alongside call sites in input/seat code for init timing.

## `sources/graphics/xserver/hw/xwayland/xwayland-shm.c`
- **Purpose:** Software-rendering/shared-memory pixmap path for Xwayland when glamor is off/unavailable.
- **Important symbols/config:** `xwl_shm_create_pixmap`, `xwl_shm_destroy_pixmap`, `xwl_shm_create_screen_resources`; anonymous file creation (`memfd_create`/`XDG_RUNTIME_DIR` fallback), `WL_SHM_FORMAT_*` selection by depth.
- **Dependencies:** Xorg fb/pixmap internals, Wayland `wl_shm` pools/buffers, mmap/ftruncate/posix_fallocate.
- **Integration role:** Provides backing pixmaps and root screen storage for SHM mode; exposes `wl_buffer` for surface attach flow in window code.
- **Risks:** Size overflow guard is essential (`INT32_MAX` protocol limit), allocation failures can be frequent under pressure, and environment dependence on `XDG_RUNTIME_DIR` fallback path.
- **Study notes:** Follow memory ownership: fd -> mmap -> pixmap header -> wl_buffer listener -> destroy path.

## `sources/graphics/xserver/hw/xwayland/xwayland-shm.h`
- **Purpose:** Public SHM pixmap API.
- **Important symbols/config:** Screen resource hook + pixmap create/destroy + `xwl_shm_pixmap_get_wl_buffer`.
- **Dependencies:** Xorg `ScreenPtr`/`PixmapPtr`, Wayland buffer type.
- **Integration role:** Used by screen/window/pixmap subsystems to switch into SHM backend.
- **Risks:** API is thin; misuse is mostly lifetime/refcount-related in callers.
- **Study notes:** Read with `xwayland-pixmap` and `xwayland-window` attach path.

## `sources/graphics/xserver/hw/xwayland/xwayland-types.h`
- **Purpose:** Forward declarations for core Xwayland structs.
- **Important symbols/config:** `xwl_window`, `xwl_screen`, `xwl_output`, `xwl_seat`, etc.
- **Dependencies:** None beyond include guards.
- **Integration role:** Breaks cyclic include dependencies and reduces compile coupling.
- **Risks:** Minimal; stale forward declarations can still hide type refactors until compile/link stage.
- **Study notes:** Baseline include-hygiene utility header.

## `sources/graphics/xserver/hw/xwayland/xwayland-vidmode.c`
- **Purpose:** XF86VidMode compatibility layer on top of Xwayland RandR/output state.
- **Important symbols/config:** `xwlVidModeExtensionInit`, mode translation (`xwlRRModeToDisplayMode`), mode enumeration callbacks, switch-mode behavior (`xwl_output_set_emulated_mode` rootless / fixed-output mode set rootful).
- **Dependencies:** `XF86VIDMODE` extension, RandR structures, Xwayland output/screen helpers.
- **Integration role:** Lets legacy fullscreen/mode-switch clients interact via vidmode API while internally routing to RandR/emulated modes.
- **Risks:** Many ops are “pretend success” or unsupported (gamma ramp, lock zoom), so client expectations may diverge; relies on output availability and emulation state.
- **Study notes:** Understand this as compatibility shim, not full hardware mode-control implementation.

## `sources/graphics/xserver/hw/xwayland/xwayland-vidmode.h`
- **Purpose:** Conditional declaration for vidmode extension init.
- **Important symbols/config:** `xwlVidModeExtensionInit` under `#ifdef XF86VIDMODE`.
- **Dependencies:** `xwayland-config.h`.
- **Integration role:** Hook point for extension registration during server init.
- **Risks:** Build-flag dependent behavior can surprise packagers/users.
- **Study notes:** Verify where extension init is called in overall startup.

## `sources/graphics/xserver/hw/xwayland/xwayland-window-buffers.c`
- **Purpose:** Reusable window-buffer pool and pixmap swap/copy pipeline for presenting to Wayland surfaces.
- **Important symbols/config:** `struct xwl_window_buffer`; available/unavailable lists; `BUFFER_TIMEOUT`; `xwl_window_swap_pixmap`; explicit/implicit sync handling with glamor syncobj.
- **Dependencies:** Xorg pixmap/GC copy ops, timer APIs, `xwayland-pixmap`, glamor GBM helpers, DRM syncobj protocol.
- **Integration role:** Decouples compositor buffer release timing from X rendering by pooling buffers, tracking per-buffer damage, and reassigning window pixmaps safely.
- **Risks:** Refcount/list/timer correctness is delicate; sync fallback path may force `glamor_finish` (latency), and client pixmap special-casing can reduce reuse.
- **Study notes:** Track one frame lifecycle: swap -> attach -> compositor release callback -> available-list aging.

## `sources/graphics/xserver/hw/xwayland/xwayland-window-buffers.h`
- **Purpose:** Exposes window-buffer management operations to window code.
- **Important symbols/config:** init/dispose, swap/realloc, damage propagation, release callback entry.
- **Dependencies:** `xwayland-types.h` and Xorg types.
- **Integration role:** Boundary between window lifecycle and buffering internals.
- **Risks:** Correct caller sequencing required (init before use, dispose on teardown).
- **Study notes:** Pair with `xwl_window_attach_buffer`/`xwl_window_post_damage`.

## `sources/graphics/xserver/hw/xwayland/xwayland-window.c`
- **Purpose:** Core X11 window <-> Wayland surface bridge: creation, damage tracking, buffer attach/commit, scale/viewport/fullscreen behavior, and teardown.
- **Important symbols/config:** `ensure_surface_for_window`, `xwl_window_post_damage`, `xwl_window_set_input_region`, `xwl_window_check_resolution_change_emulation`; allow-commits property handling; delayed surface destroy fallback (`DELAYED_WL_SURFACE_DESTROY`).
- **Dependencies:** Xorg Composite/Damage/GC paths, Wayland core + xdg-shell + xwayland-shell + viewporter + fractional-scale + tearing-control + syncobj, plus present/dmabuf/shm buffer backends.
- **Integration role:** Main per-window orchestrator tying together screen settings, output info, buffer backend, present timing, and input region semantics.
- **Risks:** High complexity around rootful/rootless split, viewport/fractional-scale interactions, deferred wl_surface destruction races (legacy path), and hook chaining correctness across many screen callbacks.
- **Study notes:** Best read as pipelines: realize -> surface/buffer setup -> damage->attach/commit -> configure/scale updates -> unrealize/destroy.

## `sources/graphics/xserver/hw/xwayland/xwayland-window.h`
- **Purpose:** Declares `struct xwl_window` and window-facing APIs.
- **Important symbols/config:** Tracks Wayland objects (`wl_surface`, `xdg_*`, viewport, tearing/fractional/syncobj), X window bindings (`toplevel`, `surface_window`), buffer lists/timer, output membership, and commit gating.
- **Dependencies:** DIX/Xorg window/property/validation headers, Wayland util, DRM, dmabuf types.
- **Integration role:** Shared per-window state contract across window, buffers, present, dmabuf, and input/output modules.
- **Risks:** Struct is mutation-heavy; subtle lifetime dependencies across optional protocol objects.
- **Study notes:** Compare field writes in `xwayland-window.c` against cleanup in `xwl_window_dispose` for ownership model.

## `sources/graphics/xserver/hw/xwayland/xwayland-xtest.c`
- **Purpose:** Replaces/augments XTEST event injection by forwarding synthetic input through libei (optionally portal-backed) instead of only local X server injection.
- **Important symbols/config:** `xwayland_override_xtest`, `xwayland_restore_xtest`, `setup_ei`, event queueing/dequeue, reusable EI clients keyed by command line, 10-minute reuse timeout, optional `XWL_HAS_EI_PORTAL`.
- **Dependencies:** X input device internals, libei, optional liboeffis portal transport, notify fd/timer callbacks.
- **Integration role:** Hooks device `sendEventsProc`; maps motion/buttons/keys to EI device events, with fallback to original XTEST path when EI unavailable/not ready.
- **Risks:** Async state machine (seat/device pause/resume/disconnect) can drop or reorder queued events; command-line-based reuse heuristic may mis-associate in edge cases.
- **Study notes:** Trace readiness gates (`accept_*`) and fallback paths to understand reliability under reconnect/disconnect.

## `sources/graphics/xserver/hw/xwayland/xwayland-xtest.h`
- **Purpose:** Public API for EI-backed XTEST override control.
- **Important symbols/config:** `xwayland_ei_init`, `xwayland_override_xtest`, `xwayland_restore_xtest`.
- **Dependencies:** Build config.
- **Integration role:** Enables screen/init code to opt into EI pipeline and later toggle behavior.
- **Risks:** If override is enabled before EI initialization/device-private setup, behavior depends on caller ordering.
- **Study notes:** Verify init order in startup path (`xwl_screen_init` already calls `xwayland_ei_init` when enabled).

