# Research: sources/desktop/mutter/mdk/mdk-launcher-action-item.c

Source group: `group-011573-8df5a5f29968`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/mdk/mdk-content-provider.c`
- **Purpose:** Adapts an `MdkContentWriter` to GTK clipboard/content APIs via a `GdkContentProvider` subclass.
- **Important symbols/config:**  
  - `MdkContentWriter` interface (`write_async`, `write_finish`)  
  - `MdkContentProvider` fields: interned `mime_type`, `writer` object  
  - `mdk_content_provider_write_mime_type_async/finish` task-based async bridge.
- **Dependencies:** GObject/GIO async (`GTask`, `GOutputStream`), GDK content formats/provider.
- **Integration role:** Used by session clipboard sync to expose compositor MIME types to local GTK clipboard reads.
- **Risks:** MIME check uses pointer inequality (`mime_type != content->mime_type`), relying on interned/equal pointer identity rather than string compare.
- **Study notes:** Follow call path into `mdk-session.c` (`on_selection_owner_changed`) where providers are created per MIME type.

## `sources/desktop/mutter/mdk/mdk-content-provider.h`
- **Purpose:** Public API for clipboard content bridge types.
- **Important symbols/config:**  
  - `G_DECLARE_INTERFACE (MdkContentWriter, ...)`  
  - `G_DECLARE_FINAL_TYPE (MdkContentProvider, ...)`  
  - constructor `mdk_content_provider_new(mime_type, writer)`.
- **Dependencies:** GDK/GIO types (`GOutputStream`, `GAsyncResult`).
- **Integration role:** Contract implemented by `MdkSession` for remote clipboard reads.
- **Risks:** Interface methods are mandatory but not guarded against `NULL` vfuncs.
- **Study notes:** Cross-check with `content_writer_iface_init` in `mdk-session.c`.

## `sources/desktop/mutter/mdk/mdk-context.c`
- **Purpose:** Central runtime context: owns session/pipewire, launcher settings/state, env bootstrap, input mode toggles.
- **Important symbols/config:**  
  - Properties: `emulate-touch`, `inhibit-system-shortcuts`, `emulate-monitor-modes`, `use-host-keymap`  
  - Signals: `ready`, `error`, `closed`, `launchers-changed`  
  - GSettings schema key `org.gnome.mutter.devkit` / `launchers` (`a(sss)` tuple list).
- **Dependencies:** `MdkSession`, `MdkPipewire`, `MdkSeat`, launcher module, generated D-Bus proxy `MdkDBusDevkit`.
- **Integration role:** App-wide orchestrator used by UI, monitor/input routing, launcher editing, and lifecycle handling.
- **Risks:**  
  - `pipewire` not explicitly cleared in finalize (lifecycle relies on process teardown).  
  - `setsid()` in activation may affect process/session behavior unexpectedly.  
  - `set_launch_env` declares unused `strv_builder`.
- **Study notes:** Launcher persistence logic is entirely settings-driven; UI just mutates settings and refreshes via `changed`.

## `sources/desktop/mutter/mdk/mdk-context.h`
- **Purpose:** Public API for `MdkContext`.
- **Important symbols/config:** Constructor, activation, getters, launcher CRUD/action APIs, launch env getter.
- **Dependencies:** `mdk-types.h` for forward declarations/enums.
- **Integration role:** Primary object passed into windows/dialogs and lower subsystems.
- **Risks:** Returns internal pointers (`GPtrArray*`, `GStrv`) without transfer/const safeguards.
- **Study notes:** Signal API is implicit (declared in `.c`); consumers bind by signal names.

## `sources/desktop/mutter/mdk/mdk-device.c`
- **Purpose:** Abstract base for libei-backed input devices (pointer/keyboard/touch).
- **Important symbols/config:** Construct-only properties `seat` and raw `ei-device`; event hook `mdk_device_process_event`.
- **Dependencies:** libei (`ei_device_ref/unref`, event types), `MdkSeat`.
- **Integration role:** Shared ownership/event handling for concrete device classes.
- **Risks:** `seat` kept as non-owning raw object pointer (no ref), so lifetime coupling is implicit.
- **Study notes:** Resume event increments per-device sequence and calls `ei_device_start_emulating`.

## `sources/desktop/mutter/mdk/mdk-device.h`
- **Purpose:** Base class declaration for device subclasses.
- **Important symbols/config:** `G_DECLARE_DERIVABLE_TYPE`, seat/ei_device getters, `mdk_device_process_event`.
- **Dependencies:** `libei.h`, `mdk-types.h`.
- **Integration role:** Common API consumed by seat/event dispatch.
- **Risks:** No virtual methods in class struct yet; extensibility may require ABI changes.
- **Study notes:** Concrete behavior sits in subclasses, not in class vfuncs.

## `sources/desktop/mutter/mdk/mdk-devkit.css`
- **Purpose:** GTK CSS tweak for monitor picture.
- **Important symbols/config:** `picture.monitor { opacity: 1.0; }`
- **Dependencies:** Loaded at app startup (`mdk-main.c`).
- **Integration role:** Minimal style override for monitor widget visuals.
- **Risks:** Very limited; could conflict if broader theme expects opacity transitions.
- **Study notes:** Check other CSS resources for potential style layering.

## `sources/desktop/mutter/mdk/mdk-ei.c`
- **Purpose:** Manages libei sender connection, event source integration, seat tracking.
- **Important symbols/config:**  
  - Custom `GSource` over `ei_get_fd`  
  - Seat map `ei_seat* -> MdkSeat*`, `default_seat` selection.
- **Dependencies:** libei core/event APIs, GLib main loop, `MdkSeat`.
- **Integration role:** Bridges low-level EI events into seat/device objects used by monitor input injection.
- **Risks:** `mdk_ei_new` returns `FALSE` on setup error in pointer-returning function (type mismatch style issue, though effectively `NULL`).
- **Study notes:** Startup blocks until first seat appears; this can stall initialization if backend is slow/broken.

## `sources/desktop/mutter/mdk/mdk-ei.h`
- **Purpose:** Public API for EI subsystem.
- **Important symbols/config:** constructor with backend FD, manual dispatch, default seat getter.
- **Dependencies:** `mdk-types.h`.
- **Integration role:** Owned by `MdkSession`.
- **Risks:** No explicit seat-added/removed signal API; callers poll via getter/state.
- **Study notes:** Event flow is usually driven by attached source, not `mdk_ei_dispatch` direct calls.

## `sources/desktop/mutter/mdk/mdk-input-regions.c`
- **Purpose:** Builds mapping-id keyed EI region table and transforms stream-local coordinates to global EI coordinates.
- **Important symbols/config:**  
  - `mdk_process_regions(ei_device)`  
  - `mdk_transform_stream_position(stream, regions, x, y)` using stream/ei physical scales.
- **Dependencies:** libei regions, `MdkStream`.
- **Integration role:** Used by pointer motion path for correct absolute mapping across virtual monitor regions.
- **Risks:** Regions lacking `mapping_id` are skipped silently; missing mapping drops input events.
- **Study notes:** Important for multi-monitor correctness; mapping ID originates from stream tags.

## `sources/desktop/mutter/mdk/mdk-input-regions.h`
- **Purpose:** Declares region extraction/coordinate transform helpers.
- **Important symbols/config:** hash table API shape and transform function contract.
- **Dependencies:** GLib hash tables, libei, stream type.
- **Integration role:** Shared utility for pointer/touch mapping.
- **Risks:** Caller must manage returned hash table lifecycle.
- **Study notes:** Verify all input device types needing mapping use this helper consistently.

## `sources/desktop/mutter/mdk/mdk-keyboard.c`
- **Purpose:** Keyboard input injector on top of `MdkDevice`.
- **Important symbols/config:** key state bitmap `key_pressed[KEY_CNT]`, `mdk_keyboard_notify_key`, `release_all`.
- **Dependencies:** evdev key codes, libei key/frame send APIs.
- **Integration role:** Receives GTK key events from monitor widget; emits EI keyboard events.
- **Risks:** Hard fail (`g_return_if_fail`) on duplicate press can hide upstream state bugs.
- **Study notes:** Keycode conversion occurs in `mdk-monitor.c` (`gtk keycode - 8`), not here.

## `sources/desktop/mutter/mdk/mdk-keyboard.h`
- **Purpose:** Keyboard class API.
- **Important symbols/config:** constructor with seat + ei_device, notify/release methods.
- **Dependencies:** `MdkDevice`.
- **Integration role:** Accessed via `MdkSeat`.
- **Risks:** No explicit synchronization primitives; assumes main-thread/event-loop use.
- **Study notes:** Useful to trace stuck-key recovery via `release_all`.

## `sources/desktop/mutter/mdk/mdk-launcher-action-item.c`
- **Purpose:** Small GObject wrapper for launcher action entries (name + pointer).
- **Important symbols/config:** construct-only properties `name`, `action`.
- **Dependencies:** GLib object system, `MdkLauncherAction` opaque pointer.
- **Integration role:** Model row type for `AdwComboRow` action selection.
- **Risks:** Stores raw `MdkLauncherAction*` without ownership; validity depends on parent launcher lifetime.
- **Study notes:** UI-only helper; no business logic.

## `sources/desktop/mutter/mdk/mdk-launcher-action-item.h`
- **Purpose:** Public declaration/getters for action item object.
- **Important symbols/config:** new/getters.
- **Dependencies:** `mdk-types.h`.
- **Integration role:** Consumed by launcher entry UI.
- **Risks:** Pointer-returning getter exposes non-owned internal.
- **Study notes:** Property expression binds `"name"` for combo labels.

## `sources/desktop/mutter/mdk/mdk-launcher-adder.c`
- **Purpose:** Dialog to add desktop-app or exec launchers, with app autocomplete/filtering.
- **Important symbols/config:**  
  - Property `context`  
  - Type switching via `AdwComboRow`  
  - Duplicate checks (`has_desktop_launcher`, `has_executable_launcher`)  
  - Validation `resolves_to_executable`.
- **Dependencies:** GTK4/Adwaita widgets, `MdkContext`, `MdkLauncher`, `GAppInfo`.
- **Integration role:** Writes launcher entries to GSettings through `MdkContext`.
- **Risks:**  
  - `has_executable_launcher` assumes argv parse succeeds.  
  - Autocomplete scans all apps; no debounce beyond idle callback.
- **Study notes:** Selection stores `GAppInfo` then persists app-id and first action id.

## `sources/desktop/mutter/mdk/mdk-launcher-adder.h`
- **Purpose:** Type declaration for add-launcher dialog.
- **Important symbols/config:** `MdkLauncherAdder` final type on `AdwDialog`.
- **Dependencies:** Adwaita.
- **Integration role:** Instantiated by launchers editor.
- **Risks:** No direct API beyond construction properties.
- **Study notes:** Behavior mostly template-driven + signal wiring in `.c`.

## `sources/desktop/mutter/mdk/mdk-launcher-adder.ui`
- **Purpose:** UI template for add launcher dialog.
- **Important symbols/config:** type combo (`Application`/`Executable`), entry row, suggested-action add button.
- **Dependencies:** Adw/GTK template system.
- **Integration role:** Declares widget IDs bound in class init.
- **Risks:** No placeholder/help text; UX ambiguity on executable syntax possible.
- **Study notes:** Content width fixed to 320.

## `sources/desktop/mutter/mdk/mdk-launcher-entry.c`
- **Purpose:** Row widget for one launcher with action selector + delete button.
- **Important symbols/config:** property `launcher` (pointer), action combo model (`GListStore` of `MdkLauncherActionItem`).
- **Dependencies:** `MdkLauncher`, `MdkContext`, Adwaita row widgets.
- **Integration role:** Used in launchers editor to modify launcher action or remove launcher.
- **Risks:** `launcher` property uses raw pointer type; no ownership/ref semantics.
- **Study notes:** For launchers without actions, inserts synthetic “Run” item with `NULL` action.

## `sources/desktop/mutter/mdk/mdk-launcher-entry.h`
- **Purpose:** Type declaration for launcher row widget.
- **Important symbols/config:** final type deriving `AdwExpanderRow`.
- **Dependencies:** Adwaita.
- **Integration role:** UI component in editor list.
- **Risks:** None notable in header.
- **Study notes:** Public API is construction-time property only.

## `sources/desktop/mutter/mdk/mdk-launcher-entry.ui`
- **Purpose:** Template for launcher row (icon prefix, delete suffix, action combo child).
- **Important symbols/config:** `actions_list` `GListStore`, expression lookup of `name`.
- **Dependencies:** GTK/Adwaita declarative UI.
- **Integration role:** Backed by `mdk-launcher-entry.c` bindings.
- **Risks:** Expression duplicates code-side expression setup; potential maintenance drift.
- **Study notes:** Delete button is flat symbolic button with tooltip.

## `sources/desktop/mutter/mdk/mdk-launcher.c`
- **Purpose:** Core launcher model and activation logic for desktop apps and raw executable commands.
- **Important symbols/config:**  
  - `MdkLauncherType` union-backed payload  
  - action discovery via `g_desktop_app_info_list_actions`  
  - activation paths: `g_app_info_launch`/`g_desktop_app_info_launch_action` and `g_spawn_async`.
- **Dependencies:** GIO app info/launch context, `MdkContext` for launch env.
- **Integration role:** Source of launcher names/actions/icons/menu action strings and runtime launching.
- **Risks:**  
  - `override_environ` assumes each env entry contains `'='`.  
  - Manual struct (non-GObject) uses raw pointers heavily; lifetime discipline required.
- **Study notes:** `mdk_launcher_get_action` maps launcher id to app action string `app.launch(%d)` consumed by menu.

## `sources/desktop/mutter/mdk/mdk-launcher.h`
- **Purpose:** Public launcher API and enum.
- **Important symbols/config:** constructors, activation/getter APIs, action helpers.
- **Dependencies:** GIO desktop app APIs, `mdk-types.h`.
- **Integration role:** Used by context, menu/window, and editor UI.
- **Risks:** Many getters return internal non-owned pointers (`GStrv`, `GAppInfo*`, arrays).
- **Study notes:** `MdkLauncher` intentionally opaque but not refcounted.

## `sources/desktop/mutter/mdk/mdk-launchers-editor.c`
- **Purpose:** Dialog for listing/editing launchers and opening add-launcher flow.
- **Important symbols/config:** property `context`, `update_launchers` rebuild on `launchers-changed`.
- **Dependencies:** Adwaita dialog, launcher entry/adder widgets, context launcher list.
- **Integration role:** Main UI for persistent launcher config.
- **Risks:** Rebuild strategy destroys/recreates all rows on any change (simple but not incremental).
- **Study notes:** Stores row widgets in `entries` list for removal bookkeeping.

## `sources/desktop/mutter/mdk/mdk-launchers-editor.h`
- **Purpose:** Type declaration for launchers editor dialog.
- **Important symbols/config:** final type on `AdwDialog`.
- **Dependencies:** Adwaita.
- **Integration role:** Created from main app action `edit_launchers`.
- **Risks:** None notable.
- **Study notes:** Behavior fully in `.c` + `.ui`.

## `sources/desktop/mutter/mdk/mdk-launchers-editor.ui`
- **Purpose:** Template for launchers editor window.
- **Important symbols/config:** `launchers_group` with header-suffix add button.
- **Dependencies:** GTK/Adwaita UI resources.
- **Integration role:** Container for dynamic `MdkLauncherEntry` rows.
- **Risks:** No empty-state hint if list is empty.
- **Study notes:** Fixed `content-width/height` 480.

## `sources/desktop/mutter/mdk/mdk-main-window.c`
- **Purpose:** Main app window specialization adding dynamic launchers submenu.
- **Important symbols/config:** `GMenu *launchers`, `update_launchers_menu()`.
- **Dependencies:** `MdkWindow` base class, context launcher list, launcher action strings.
- **Integration role:** Keeps menu in sync with launcher settings via `launchers-changed` signal.
- **Risks:** Assumes launcher IDs/indexes are stable between menu rebuild and action activation.
- **Study notes:** Menu actions call application action `app.launch`.

## `sources/desktop/mutter/mdk/mdk-main-window.h`
- **Purpose:** Type declaration for main window.
- **Important symbols/config:** final type deriving `MdkWindow`.
- **Dependencies:** local window base.
- **Integration role:** Root UI surface created at activation.
- **Risks:** None in header.
- **Study notes:** Template resource defines menu model and titlebar.

## `sources/desktop/mutter/mdk/mdk-main-window.ui`
- **Purpose:** Declarative main menu and window shell.
- **Important symbols/config:** submenu groups for input, monitors, launchers; actions like `app.toggle_emulate_touch`, `app.edit_launchers`.
- **Dependencies:** app action map entries from `mdk-main.c`.
- **Integration role:** Connects UI controls to context-backed actions.
- **Risks:** Action IDs must stay synchronized with code; no compile-time check.
- **Study notes:** `launchers` section ID is populated dynamically.

## `sources/desktop/mutter/mdk/mdk-main.c`
- **Purpose:** Application entrypoint and action wiring.
- **Important symbols/config:**  
  - `MdkApplication` with `context`  
  - action table (`about`, toggles, `launch`, `edit_launchers`, `add_monitor`)  
  - state-property binding (`bind_menu_action_to_property`) to context properties.
- **Dependencies:** Adwaita app runtime, context, monitor/window/editor components.
- **Integration role:** Bootstraps CSS, creates main window, activates context/session, routes app-level actions.
- **Risks:** `on_context_error` exits process immediately; no recovery UI path.
- **Study notes:** Initial main window hidden until context emits `ready`, then monitor is attached.

## `sources/desktop/mutter/mdk/mdk-monitor-info.c`
- **Purpose:** Utility allocation/copy/free for monitor mode metadata structures.
- **Important symbols/config:** `MdkMonitorMode` and `MdkMonitorInfo` constructors/dup/free.
- **Dependencies:** GLib alloc/list copy helpers.
- **Integration role:** Passed into session monitor creation for advertised mode lists.
- **Risks:** `mdk_monitor_info_free` does not `g_free(monitor_info)` after clearing list (leak).
- **Study notes:** Mode list is deep-copied at construction.

## `sources/desktop/mutter/mdk/mdk-monitor-info.h`
- **Purpose:** Struct and API declarations for monitor mode info.
- **Important symbols/config:** plain structs (`width/height/preferred_scale`, `modes` list), autoptr cleanup macros.
- **Dependencies:** GLib.
- **Integration role:** Shared by stream/session monitor creation pipeline.
- **Risks:** Caller owns list node/data conventions; no immutability.
- **Study notes:** Lightweight value-type style, not GObject.

## `sources/desktop/mutter/mdk/mdk-monitor.c`
- **Purpose:** Core monitor widget: displays remote stream and translates local GTK input events into EI pointer/keyboard/touch injection.
- **Important symbols/config:**  
  - Property `is-resizable` bound (inverted) to context `emulate-monitor-modes`  
  - Event controllers: motion, scroll, key, legacy (touch/button)  
  - Stream lifecycle: `init_stream`, size/scale handlers, resize renegotiation.
- **Dependencies:** `MdkContext`, `MdkSession`, `MdkSeat`, `MdkPointer`, `MdkKeyboard`, `MdkTouch`, `MdkStream`.
- **Integration role:** Primary interaction surface for remote desktop emulation/testing.
- **Risks:**  
  - Slot derivation for touch uses pointer-to-int sequence arithmetic; portability assumptions.  
  - Coordinate conversion across widget/native surfaces is complex and fragile to toolkit behavior changes.
- **Study notes:** Includes robust “release all keys/buttons/touches” safeguard on focus/window deactivation.

## `sources/desktop/mutter/mdk/mdk-monitor.h`
- **Purpose:** Public monitor widget API.
- **Important symbols/config:** constructor with context, stream getter.
- **Dependencies:** GTK + local types.
- **Integration role:** Used by main/additional windows.
- **Risks:** Stream getter may return `NULL` before first measure/init.
- **Study notes:** Monitor stream is lazily initialized during size measurement.

## `sources/desktop/mutter/mdk/mdk-monitor.ui`
- **Purpose:** Minimal template for monitor widget container.
- **Important symbols/config:** focusable root widget with expanding vertical box child.
- **Dependencies:** GTK template engine.
- **Integration role:** Host for picture/fallback label injected in C code.
- **Risks:** Layout is simple; scaling behavior depends fully on custom measure/allocate code.
- **Study notes:** Most visual behavior is procedural, not UI-file driven.

## `sources/desktop/mutter/mdk/mdk-pipewire.c`
- **Purpose:** Owns PipeWire loop/core and integrates it into GLib main contexts.
- **Important symbols/config:**  
  - Custom `GSource` dispatching `pw_loop_iterate`  
  - Core error listener emitting `error` signal  
  - Stack-like `push_main_context/pop_main_context` with source reattachment.
- **Dependencies:** PipeWire C API, SPA utils, GLib/GIO.
- **Integration role:** Shared backend used by stream subsystem and context activation.
- **Risks:** Main-context list ownership/order assumptions are strict (`pop` must match head).
- **Study notes:** `pw_init` is global one-time guarded by static flag.

## `sources/desktop/mutter/mdk/mdk-pipewire.h`
- **Purpose:** PipeWire wrapper API declaration.
- **Important symbols/config:** constructor, getters for `pw_core`/`pw_loop`, context push/pop APIs.
- **Dependencies:** local type declarations + GLib.
- **Integration role:** Access point for stream setup and renegotiation event signaling.
- **Risks:** Push/pop misuse can detach source from expected context.
- **Study notes:** No explicit thread-safety guarantees.

## `sources/desktop/mutter/mdk/mdk-pointer.c`
- **Purpose:** Pointer device injector with absolute motion, buttons, and scroll.
- **Important symbols/config:**  
  - Button state tracking `button_pressed[KEY_CNT]`  
  - Region map built at construction  
  - discrete scroll unit `120`.
- **Dependencies:** libei pointer/button/scroll APIs, input-region helper, `MdkStream`.
- **Integration role:** Receives monitor event translations and emits EI pointer events.
- **Risks:** Region mapping miss drops motion with warning; can cause apparent “dead pointer.”
- **Study notes:** Uses `ei_device_frame` after each event, preserving event framing semantics.

## `sources/desktop/mutter/mdk/mdk-pointer.h`
- **Purpose:** Pointer class API.
- **Important symbols/config:** constructor; notify methods for motion/button/scroll; release-all.
- **Dependencies:** GDK scroll enum, libei, `MdkDevice`.
- **Integration role:** Accessed via seat in monitor event handling.
- **Risks:** API expects caller to pass evdev button codes already normalized.
- **Study notes:** `notify_scroll_discrete` explicitly excludes smooth path.

## `sources/desktop/mutter/mdk/mdk-seat.c`
- **Purpose:** Represents a libei seat, manages pointer/keyboard/touch devices and capability binding.
- **Important symbols/config:** device hash table keyed by `ei_device*`, convenience fields for current pointer/keyboard/touch.
- **Dependencies:** `MdkEi`, libei seat/device capabilities, device subclasses.
- **Integration role:** Input device hub for session and monitor input dispatch.
- **Risks:** Assumes at most one device per capability (`g_warn_if_fail(!seat->pointer)` etc.).
- **Study notes:** Capability bind/unbind controls which virtual devices are active (used by emulate-touch toggle).

## `sources/desktop/mutter/mdk/mdk-seat.h`
- **Purpose:** Seat API declaration.
- **Important symbols/config:** create/process-event, bind/unbind/get for pointer/keyboard/touch.
- **Dependencies:** libei + local forward types.
- **Integration role:** Used by context/session/monitor layers.
- **Risks:** Callers must sequence bind/unbind with device availability.
- **Study notes:** No signals; state transitions happen via direct calls/events.

## `sources/desktop/mutter/mdk/mdk-session.c`
- **Purpose:** Core RemoteDesktop/ScreenCast D-Bus session manager; clipboard sync; keymap sync; EI connection; implements `MdkContentWriter`.
- **Important symbols/config:**  
  - `GInitable` initialization path  
  - D-Bus proxies: remote desktop, screencast, session proxies  
  - clipboard callbacks (`selection-owner-changed`, `selection-transfer`)  
  - host keymap sync via xkb memfd transfer  
  - content writer async path for clipboard reads.
- **Dependencies:** GDK Wayland/X11 APIs, generated D-Bus bindings, libei, xkbcommon, GIO streams/fd passing.
- **Integration role:** Central backend bridging compositor services with local app input/video/clipboard operations.
- **Risks:**  
  - Complex async clipboard flow has multiple error branches; easy to regress.  
  - Keymap sync is Wayland-specific and warns on X11.  
  - Raw pointer caching for `xkb_keymap` (lifetime assumptions).
- **Study notes:** This file is the key integration nexus; trace monitor/stream creation via `mdk_session_create_monitor`.

## `sources/desktop/mutter/mdk/mdk-session.h`
- **Purpose:** Public session API.
- **Important symbols/config:** monitor creation call, context/default-seat getters.
- **Dependencies:** monitor-info struct types, GIO/GLib.
- **Integration role:** Used by monitor/stream setup and context seat access.
- **Risks:** API is small but hides substantial init side effects (D-Bus calls/session start).
- **Study notes:** Object is constructed via `g_initable_new` in context, not plain `g_object_new`.

## `sources/desktop/mutter/mdk/mdk-stream.c`
- **Purpose:** Screencast stream implementation as `GtkMediaStream` + `GdkPaintable`; negotiates PipeWire formats/modifiers; renders frames/cursor; handles resize/scale renegotiation.
- **Important symbols/config:**  
  - Properties: `session`, `scale`, `is-resizable`, `default-width/height`  
  - Supported formats table (SPA/DRM mapping)  
  - PipeWire callbacks (`state_changed`, `param_changed`, `process`, `command`)  
  - Metadata parsing: cursor and damage regions  
  - Mapping tag `"org.gnome.mapping-id"` used for input region transform.
- **Dependencies:** PipeWire/SPA, DRM fourcc, GDK dmabuf/memory textures, D-Bus screencast stream proxy, `MdkPipewire`/`MdkSession`.
- **Integration role:** Video frame acquisition and presentation layer powering monitor widget; also publishes mapping IDs consumed by pointer mapping.
- **Risks:**  
  - High complexity around buffer types/modifiers/renegotiation; likely hotspot for portability bugs.  
  - Blocking loops waiting for state/size (`g_main_context_iteration`) can stall if backend misbehaves.  
  - Explicit mmap/unmap path for memfd buffers must stay correct for security/stability.
- **Study notes:** Separate behaviors for driving/non-driving streams and resizable vs mode-based streams are critical to understand before changing rendering logic.

## `sources/desktop/mutter/mdk/mdk-stream.h`
- **Purpose:** Stream type declaration and public control/getter API.
- **Important symbols/config:** default monitor dimensions; constructors (`new_resizable`, `new_with_modes`); scale/resize/get path/mapping-id.
- **Dependencies:** GTK media stream type, local forward declarations.
- **Integration role:** Consumed by monitor and input mapping modules.
- **Risks:** Resize API only valid for resizable streams; enforced at runtime.
- **Study notes:** `mapping_id` getter is central for input region lookup path.

