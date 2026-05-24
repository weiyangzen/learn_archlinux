# Research: sources/graphics/xserver/hw/xwayland/xwayland-present.c

Source group: `group-022489-81541ca82bbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xwayland/xwayland-input.c`
- **Purpose:** Core Xwayland input bridge: discovers Wayland seats/protocols, creates X input devices, translates Wayland pointer/keyboard/touch/tablet/gesture events into XInput/XKB events, and manages pointer confinement/warp emulation.
- **Important symbols/configuration:** `xwl_seat` lifecycle (`create_input_device`, `seat_handle_capabilities`, `xwl_seat_destroy`), device procs (`xwl_pointer_proc*`, `xwl_keyboard_proc`, `xwl_touch_proc`, `xwl_tablet_proc`, `xwl_tablet_pad_proc`), batched pointer state in `pending_pointer_event`, fake-grab toggles (`host_grab`, `has_grab`, shortcuts inhibit), and warp/confinement (`xwl_pointer_warp_emulator`, `xwl_seat_confine_pointer`).
- **Dependencies:** Heavy on Xorg DIX/XI/XKB APIs and Wayland core + unstable protocols (relative pointer, pointer constraints, pointer gestures, tablet-v2, keyboard grab, shortcuts inhibit, system bell). Cross-calls into `xwayland-screen/window/cursor/selection`.
- **Integration role:** This file is the input event pump and registration point (`InitInput`, registry listeners), plus policy layer for rootful/rootless differences, keyboard grab interop, cursor visibility behavior, and hidden-cursor relative-motion workflows.
- **Risks:** Complex state machines with many async callbacks; potential list-manipulation bugs in `remove_sync_pending`/`xwl_seat_destroy` (`xorg_list_del(&xwl_seat->sync_pending)` instead of node link) look error-prone; warp-hint bounds check in `xwl_pointer_warp_emulator_set_fake_pos` uses permissive `||` logic that may be unintended; multiple intentionally empty handlers mean protocol fields are ignored.
- **Study notes:** Trace pointer path as: Wayland callbacks -> `pending_pointer_event` accumulation -> frame dispatch (`pointer_handle_frame`) -> `QueuePointerEvents`. For keyboard, follow keymap mmap/compile/apply and repeat throttling via `wl_display_sync`.

## `sources/graphics/xserver/hw/xwayland/xwayland-input.h`
- **Purpose:** Public/internal data model for Xwayland input subsystem.
- **Important symbols/configuration:** Defines `xwl_seat`, `xwl_touch`, cursor helper structs, pointer warp emulator, tablet/tool/pad/ring/strip/group structs, and per-seat pending pointer-event aggregate fields.
- **Dependencies:** Wayland client types, X server device/window types, tablet/pointer-constraint protocol objects.
- **Integration role:** Shared contract for input-related C units; exposes seat pointer confinement/warp APIs and teardown hooks.
- **Risks:** `xwl_seat` is large and highly stateful; correctness depends on disciplined init/release ordering across many optional protocol objects.
- **Study notes:** Use this header first when mapping callback data ownership and which objects are per-seat vs per-tool vs per-pad.

## `sources/graphics/xserver/hw/xwayland/xwayland-output.c`
- **Purpose:** Output and RandR bridge: maps Wayland outputs/xdg-output into X RandR CRTCs/outputs, tracks logical geometry/rotation/scale, and implements per-client mode emulation for fullscreen resolution changes.
- **Important symbols/configuration:** `xwl_output` state updates (`output_handle_*`, `xdg_output_handle_*`, `apply_output_change`), fake mode table `xwl_output_fake_modes`, per-client emulation (`xwl_output_set_emulated_mode`, `_XWAYLAND_RANDR_EMU_MONITOR_RECTS`), fixed-output path (`xwl_screen_init_randr_fixed`), transform scaling (`xwl_output_set_xscale`).
- **Dependencies:** RandR internals (`randrstr_priv.h`), Wayland `wl_output` + xdg-output protocols, Xwayland CVT mode generation, screen/window integration, DRM lease hooks.
- **Integration role:** Owns screen size updates, mode list publication, output add/remove handling, and RandR callback wiring (`rrCrtcSet`, `rrOutputSetProperty`, lease callbacks).
- **Risks:** `output_get_rr_modes` calls `FatalError` on allocation failure (server-terminating); emulated-mode storage is fixed-size per client; ordering of `wl_output.done` vs `xdg_output.done` is subtle and easy to regress; rootful/fixed-output paths diverge significantly.
- **Study notes:** Understand three geometries separately: native mode (`mode_width/height`), logical compositor geometry (`logical_*`), and per-client emulated mode. Most behavioral quirks come from mixing these domains.

## `sources/graphics/xserver/hw/xwayland/xwayland-output.h`
- **Purpose:** Output subsystem declarations and shared structs.
- **Important symbols/configuration:** `xwl_output` (Wayland object + RandR objects + transform + lease fields), `xwl_emulated_mode` (per-client per-output mode override), constants `ALL_ROTATIONS`, `MAX_OUTPUT_NAME`.
- **Dependencies:** RandR types, Wayland types, Xwayland DRM lease types.
- **Integration role:** API surface for output creation/removal, mode lookup/set, emulation property updates, and xdg-output init.
- **Risks:** Consumers must handle nullable members correctly (`randr_output` absent in some paths, `output` absent for lease-only objects).
- **Study notes:** Keep in mind `xscale` is fractional/effective scale independent from integer Wayland `scale`.

## `sources/graphics/xserver/hw/xwayland/xwayland-pixmap.c`
- **Purpose:** Pixmap-to-Wayland-buffer glue and per-pixmap private data/callback management.
- **Important symbols/configuration:** Private keys `xwl_pixmap_private_key`/`xwl_pixmap_cb_private_key`, backend switch `xwl_pixmap_get_wl_buffer` (glamor vs shm), buffer release callback registration/dispatch helpers.
- **Dependencies:** Xorg privates/pixmap core, optional glamor backend, shm backend, window-buffer integration.
- **Integration role:** Shared utility used by present/flip code and buffer submission paths to resolve wl_buffer and get release notifications.
- **Risks:** Callback ownership is manual; callers must delete callback or ensure lifecycle correctness to avoid stale callback data assumptions.
- **Study notes:** Minimal but central abstraction point: if wl_buffer mapping/release behavior is wrong, present/flip behavior degrades broadly.

## `sources/graphics/xserver/hw/xwayland/xwayland-pixmap.h`
- **Purpose:** Public header for pixmap bridge API.
- **Important symbols/configuration:** Opaque `struct xwl_pixmap`, `xwl_buffer_release_cb`, get/set private APIs, wl_buffer access, callback lifecycle APIs, `xwl_is_client_pixmap` helper.
- **Dependencies:** `pixmapstr.h`, Wayland client types.
- **Integration role:** Stable narrow interface between backend implementations (glamor/shm) and higher-level users (present/window code).
- **Risks:** `xwl_is_client_pixmap` relies on client table indexing assumptions; misuse outside expected ID space would be unsafe.
- **Study notes:** Treat this as interface-only; actual memory/buffer semantics live in backend-specific files.

## `sources/graphics/xserver/hw/xwayland/xwayland-present.c`
- **Purpose:** X Present extension backend for Xwayland: schedules copy/flip presentation, maps Wayland frame/sync callbacks to MSC/UST, and integrates explicit sync + tearing hints when available.
- **Important symbols/configuration:** `xwl_present_window` private state (queues: `wait_list`, `flip_queue`, `idle_queue`, `blocked_queue`; `flip_active`; timers), `xwl_present_event` wrapper around `present_vblank`, execution core (`xwl_present_execute`, `xwl_present_flip`, `xwl_present_queue_vblank`), flip eligibility (`xwl_present_check_flip`), capabilities (`PresentCapabilityAsync`, `PresentCapabilityAsyncMayTear`, optional `PresentCapabilitySyncobj`).
- **Dependencies:** Present internals, Composite redirect/unredirect, optional glamor+DRI3 syncobj/fence handling, Wayland sync callbacks, tearing-control and linux-drm-syncobj protocols, Xwayland window/pixmap/buffer helpers.
- **Integration role:** Registers all Present hooks in `xwl_present_init`; drives compositor commits for flips; manages fallback timer when frame callbacks stall; coordinates blocked execution on fences.
- **Risks:** Queue/timer/fence state machine is intricate; incorrect unblock logic can starve later presents; mixed implicit/explicit sync paths are backend-sensitive; fallback timer trades correctness for liveness when compositor callbacks are missing.
- **Study notes:** Follow lifecycle per event: `present_pixmap` -> queued/wait -> execute -> flip or copy -> post notify -> idle/release. Distinguish synchronous flip completion (frame callback) vs `wl_display_sync` path for async/tear mode.

## `sources/graphics/xserver/hw/xwayland/xwayland-present.h`
- **Purpose:** Present subsystem structs + API declarations.
- **Important symbols/configuration:** Defines `xwl_present_window` runtime queues/timers/flags and `xwl_present_event` metadata around `present_vblank_rec`.
- **Dependencies:** Present private headers and Xwayland core types.
- **Integration role:** Shared contract used by window lifecycle and present frame-callback plumbing.
- **Risks:** Any caller manipulating lists/timers must maintain invariants expected by `xwayland-present.c`.
- **Study notes:** Read alongside `xwayland-present.c`; this header mirrors the internal state machine data layout.

