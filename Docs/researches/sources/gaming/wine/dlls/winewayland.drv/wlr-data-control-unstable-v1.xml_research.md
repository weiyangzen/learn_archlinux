# Research: sources/gaming/wine/dlls/winewayland.drv/wlr-data-control-unstable-v1.xml

Source group: `group-019763-697983d64742`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winewayland.drv/wayland_surface.c`
- Purpose: Core Wayland surface lifecycle and state machine for Wine windows (create/destroy, role assignment, configure/ack handling, SHM attach, title/icon, client subsurface support).
- Important symbols/configuration: `wayland_surface_*` APIs; `xdg_surface_listener`/`xdg_toplevel_listener`; config phases `pending/requested/processing/current`; role enum handling (`TOPLEVEL`/`SUBSURFACE`); `wayland_shm_buffer_*`; coordinate conversion helpers.
- Dependencies: Wayland core + `xdg-shell`, `viewporter`, `subcompositor`, optional `xdg_toplevel_icon_v1`; Wine `NtUser*`/`NtGdi*`/`wine_server_handle_to_fd`; global `process_wayland`; `wayland_win_data` locking APIs.
- Integration role: Called by window management (`window.c`) and buffer presentation (`window_surface.c`) to enforce protocol-correct configure/commit behavior and content sizing.
- Risks: Configure serial coalescing is subtle; incorrect ack ordering can violate protocol; lock sequencing across global state is fragile; icon path has scale FIXME; geometry clamping in fullscreen/maximized paths can produce edge-case mismatches.
- Study notes: Trace `WM_WAYLAND_CONFIGURE -> wayland_configure_window -> wayland_surface_reconfigure_xdg -> xdg_surface_ack_configure`; also trace initial configure gating and `wayland_surface_ensure_contents()` dummy-buffer path.

## `sources/gaming/wine/dlls/winewayland.drv/wayland_text_input.c`
- Purpose: Bridges Wayland `zwp_text_input_v3` IME/preedit/commit events to Wine IME updates.
- Important symbols/configuration: `post_ime_update()`, UTF-8→UTF-16 conversion helper `strdupUtoW()`, pending/current preedit state, `text_input_*` listener callbacks, `WAYLAND_SetIMECompositionRect()`.
- Dependencies: `zwp_text_input_manager_v3` protocol, `process_wayland.text_input` mutexed state, `wayland_win_data` + `wayland_surface_coords_from_window`, Wine IME driver calls.
- Integration role: Focus enter/leave enables/disables compositor text input; done events trigger Win32 IME update messages.
- Risks: `text_input_delete_surrounding_text()` is stubbed (feature gap); cursor byte-offset conversion assumptions depend on valid UTF-8 indices from compositor; state churn during rapid focus changes must stay lock-safe.
- Study notes: The `done` handler intentionally filters redundant/off-focus events; this is key for compositor compatibility.

## `sources/gaming/wine/dlls/winewayland.drv/waylanddrv.h`
- Purpose: Central public/internal contract for the Wayland driver (globals, structs, enums, helper inlines, cross-module function declarations).
- Important symbols/configuration: `process_wayland` global struct; enums for driver messages/surface states/roles; `wayland_surface`, `wayland_shm_buffer`, `wayland_win_data`; USER driver entrypoints (`WAYLAND_*`).
- Dependencies: Generated protocol headers (`xdg-shell`, text-input, constraints, icon, etc.), Wayland client libs, Wine NT/GDI/User headers.
- Integration role: Defines shared ABI between initialization, window management, rendering, input, clipboard, and output modules.
- Risks: Heavy mutable global state with multiple mutex domains; incorrect cross-module assumptions on struct fields can break protocol or threading invariants.
- Study notes: Use as map of ownership and lock domains before reading implementation files.

## `sources/gaming/wine/dlls/winewayland.drv/waylanddrv_dll.h`
- Purpose: Minimal DLL-side macro wrapper for unixlib call dispatch.
- Important symbols/configuration: `WAYLANDDRV_UNIX_CALL(func, params)` macro expands to `WINE_UNIX_CALL(...)`.
- Dependencies: `unixlib.h` and generated unix-call enum names.
- Integration role: Glue between PE side and Unix side entrypoints.
- Risks: Mostly mechanical; mismatch with unix function table names would fail at compile/runtime binding.
- Study notes: Pair with `waylanddrv_main.c` unix entry table.

## `sources/gaming/wine/dlls/winewayland.drv/waylanddrv_main.c`
- Purpose: Driver bootstrap: install USER driver vtable, derive process app-id, init Wayland process state, expose unixlib entrypoints.
- Important symbols/configuration: `waylanddrv_funcs` dispatch table; `wayland_init_process_name()` lowercases executable basename and stores UTF-8 `process_name`; unix entrypoints `waylanddrv_unix_init/read_events/init_clipboard`.
- Dependencies: `wayland_process_init()`, Wayland dispatch (`wl_display_dispatch_queue`), Wine driver registration.
- Integration role: Entry boundary where Wine switches to Wayland backend and starts event pump.
- Risks: Fatal read-event loop exit means lost Wayland connection; clipboard behavior branches on `zwlr_data_control_manager_v1` availability.
- Study notes: Initialization error path explicitly unsets user driver functions; useful for failure diagnostics.

## `sources/gaming/wine/dlls/winewayland.drv/window.c`
- Purpose: Window object tracking and policy layer: map Win32 window changes to Wayland surface creation, role/state transitions, and configure handling.
- Important symbols/configuration: RB-tree window registry (`wayland_win_data_*`), management heuristic `is_window_managed()`, `WAYLAND_WindowPosChanging/Changed`, `wayland_configure_window()`, `WAYLAND_SysCommand()` move/resize forwarding.
- Dependencies: `wayland_surface.c` APIs, pointer/seat global state, many `NtUser*` window/style APIs.
- Integration role: Main orchestration between Wine window manager semantics and Wayland compositor protocol expectations.
- Risks: Locking is nontrivial (global window mutex + other subsystem mutexes); restore-from-minimize sentinel logic is heuristic; role reassignment requires destroy/recreate to satisfy protocol constraints.
- Study notes: Message-driven configure path (`WM_WAYLAND_CONFIGURE`) is central; read alongside `wayland_surface_reconfigure_*`.

## `sources/gaming/wine/dlls/winewayland.drv/window_surface.c`
- Purpose: Implements `window_surface` backend using Wayland SHM buffers, damage tracking, and queueing.
- Important symbols/configuration: `wayland_buffer_queue` (up to 3 buffers), `buffer_release` listener, `wayland_window_surface_flush()`, region-based copy helpers (`copy_pixel_region`, shape handling), format switching ARGB/XRGB.
- Dependencies: Wayland SHM APIs, GDI region APIs, `set_window_surface_contents()`/`get_window_surface_contents()`.
- Integration role: Converts Wine-rendered bits into compositor-visible wl_buffers with incremental damage reuse.
- Risks: Can block waiting for buffer release; `set_clip` is TODO (possible behavior gap); damage bookkeeping complexity can cause stale or over-copied regions if invariants break.
- Study notes: “latest buffer + incremental copy” strategy is key performance design; inspect with shape/layered windows specifically.

## `sources/gaming/wine/dlls/winewayland.drv/wlr-data-control-unstable-v1.xml`
- Purpose: Protocol definition for privileged clipboard/selection control (`zwlr_data_control_*`).
- Important symbols/configuration: Manager/device/source/offer interfaces; versioning (manager/device v2, source/offer v1); events `selection`, `primary_selection`, `data_offer`.
- Dependencies: Wayland compositor support for unstable wlroots extension.
- Integration role: Enables alternate clipboard path; when available Wine can avoid per-process clipboard window handling.
- Risks: Unstable protocol with potential incompatibilities; one-shot source usage rules (`used_source` error) must be respected.
- Study notes: Compare lifecycle and semantics against core `wl_data_device` fallback behavior.

## `sources/gaming/wine/dlls/winewayland.drv/xdg-output-unstable-v1.xml`
- Purpose: Protocol definition for logical output metadata (position/size/name/description).
- Important symbols/configuration: `zxdg_output_manager_v1`/`zxdg_output_v1`, version 3 behavior (`wl_output.done` preferred over deprecated `zxdg_output_v1.done`).
- Dependencies: Compositor support for unstable xdg-output extension.
- Integration role: Feeds display topology/geometry used by output management and display-device updates.
- Risks: Unstable extension semantics; atomic update expectations rely on correct done sequencing.
- Study notes: Logical size is compositor-space and may diverge from physical mode due to scaling/transform.

## `sources/gaming/wine/dlls/winewayland.drv/xdg-shell.xml`
- Purpose: Canonical protocol spec for desktop window roles (`xdg_wm_base`, `xdg_surface`, `xdg_toplevel`, `xdg_popup`).
- Important symbols/configuration: Configure/ack contract; role assignment rules; toplevel states (maximized/fullscreen/resizing/tiled); interactive move/resize serial requirements.
- Dependencies: Core Wayland windowing behavior.
- Integration role: Directly underpins `wayland_surface.c` and `window.c` state/ack logic.
- Risks: Protocol violations are fatal (invalid serial, unconfigured buffer, role misuse); strict construction/mapping sequencing.
- Study notes: Keep ack semantics and “initial commit without buffer” sequence in mind when debugging map/configure issues.

## `sources/gaming/wine/dlls/winewayland.drv/xdg-toplevel-icon-v1.xml`
- Purpose: Protocol spec for per-toplevel icon assignment via icon name and/or shm buffers.
- Important symbols/configuration: `xdg_toplevel_icon_manager_v1`, `xdg_toplevel_icon_v1`; `set_icon`, `set_name`, `add_buffer`; errors `invalid_buffer`, `immutable`, `no_buffer`.
- Dependencies: Optional compositor extension support.
- Integration role: Used by `wayland_surface_set_icon_buffer()` / `wayland_surface_assign_icon()` for runtime window icon updates.
- Risks: Buffers must be square shm and kept alive while icon exists; icon becomes immutable after assignment; compositor size preferences may be ignored if client only supplies limited scales.
- Study notes: Current implementation pads non-square bitmaps to square before submission, aligning with protocol requirements.

