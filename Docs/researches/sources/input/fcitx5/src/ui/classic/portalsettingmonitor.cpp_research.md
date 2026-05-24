# Research: sources/input/fcitx5/src/ui/classic/portalsettingmonitor.cpp

Source group: `group-022630-f1207de87217`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: group-022630-f1207de87217

### FILE: `sources/input/fcitx5/src/ui/classic/CMakeLists.txt`
- **Purpose:** Build wiring for the `classicui` addon, conditionally enabling X11/Wayland/DBus backends and installing addon metadata.
- **Important symbols/config:** `ENABLE_X11`, `WAYLAND_FOUND`, `ENABLE_DBUS`; `CLASSICUI_SRCS` / `CLASSICUI_LIBS`; `add_fcitx5_addon(classicui ...)`; `fcitx5_export_module(ClassicUI ...)`.
- **Dependencies:** Core (`Fcitx5::Core`), Cairo/Pango/GdkPixbuf/GioUnix, NotificationItem, Yoga, plus backend-specific XCB/Wayland/DBus modules.
- **Integration role:** Defines compile-time feature matrix and links all runtime backend pieces into one addon library.
- **Risks/study notes:** Feature drift risk if optional libs differ by distro; `fcitx5_export_module(... TARGET classicui ...)` appears outside the top-level `if`, so verify behavior when neither X11 nor Wayland is enabled.

---

### FILE: `sources/input/fcitx5/src/ui/classic/buffer.cpp`
- **Purpose:** Wayland SHM buffer implementation for software-rendered surfaces (cairo-backed).
- **Important symbols/config:** `openShm()` fallback chain (`memfd_create` -> BSD `shm_open(SHM_ANON)` -> `O_TMPFILE` -> `mkstemp`); `Buffer::attachToSurface`; `busy_` and `rendered_` signaling.
- **Dependencies:** Wayland SHM wrappers (`WlShm`, `WlShmPool`, `WlBuffer`, `WlSurface`, `WlCallback`), POSIX mmap/fallocate/fcntl, cairo image surfaces.
- **Integration role:** Supplies reusable double-buffer-compatible memory blocks used by Wayland window rendering path.
- **Risks/study notes:** Silent early-return failures (invalid buffer state) can make rendering no-op; watch lifetime order of callback/surface/pool/mmap on teardown.

### FILE: `sources/input/fcitx5/src/ui/classic/buffer.h`
- **Purpose:** Public class interface/state for Wayland SHM buffer object.
- **Important symbols/config:** `cairoSurface()`, `attachToSurface()`, `rendered()` signal, `busy_`, `width_/height_`.
- **Dependencies:** cairo, wayland client format type (`wl_shm_format`), fcitx signal/misc wrappers.
- **Integration role:** Contract consumed by `WaylandShmWindow` for frame acquisition/attachment.
- **Risks/study notes:** No explicit “valid” method; callers infer validity via null cairo surface / attach failure.

---

### FILE: `sources/input/fcitx5/src/ui/classic/classicui.conf.in.in`
- **Purpose:** Addon manifest template for the Classic UI module.
- **Important symbols/config:** `[Addon]` fields (`OnDemand=True`, `Configurable=True`), optional deps (`xcb`, `wayland`, `notificationitem`, `dbus`, `waylandim`).
- **Dependencies:** Expanded by CMake `configure_file` + desktop translation step.
- **Integration role:** Declares addon identity/capabilities to fcitx addon system.
- **Risks/study notes:** Optional dependency list drives dynamic behavior; mismatches with build-time toggles can confuse deployment diagnostics.

---

### FILE: `sources/input/fcitx5/src/ui/classic/classicui.cpp`
- **Purpose:** Main addon runtime coordinator for classic UI across backends and theme/config/event lifecycle.
- **Important symbols/config:** `ClassicUI` ctor wires X11/Wayland connection callbacks; `reloadTheme()` handles portal dark/accent color and Plasma watchdog; `suspend()/resume()` event handler registration; `update()` routes per-display with XWayland fallback.
- **Dependencies:** Fcitx core events/input contexts/addon APIs; XCB and Wayland module interfaces; DBus portal setting monitor; theme subsystem; notification item module.
- **Integration role:** Central orchestrator between fcitx instance events and concrete backend UI objects (`XCBUI`, `WaylandUI`).
- **Risks/study notes:** Many asynchronous sources (display add/remove, DBus signals, deferred events) can race; exception swallowing in Wayland UI creation hides root causes.

### FILE: `sources/input/fcitx5/src/ui/classic/classicui.h`
- **Purpose:** Core type/config declarations for Classic UI addon.
- **Important symbols/config:** `UIInterface` abstraction; `ClassicUIConfig` options (fonts, theme, dark/accent handling, DPI, fractional scale, tray behavior); addon dependency loaders and exported addon functions.
- **Dependencies:** fcitx configuration framework, event system, addon manager, theme/watchdog/portal headers.
- **Integration role:** Defines all user-facing tunables and backend-agnostic UI contract.
- **Risks/study notes:** Large option surface; compatibility between X11-only and Wayland-only options should be validated in UI tooling.

### FILE: `sources/input/fcitx5/src/ui/classic/classicui_public.h`
- **Purpose:** Public addon function declarations exposed to other modules.
- **Important symbols/config:** `FCITX_ADDON_DECLARE_FUNCTION` for `labelIcon`, `preferTextIcon`, `showLayoutNameInIcon`.
- **Dependencies:** fcitx addon function macro system.
- **Integration role:** Enables external addons/components to query icon rendering behavior.
- **Risks/study notes:** ABI/API stability matters; signatures must match `FCITX_ADDON_EXPORT_FUNCTION` in `classicui.h`.

---

### FILE: `sources/input/fcitx5/src/ui/classic/colorhelper.cpp`
- **Purpose:** Accent-color contrast helper.
- **Important symbols/config:** `luma` via gamma-corrected luminance; `accentForeground()` returns foreground/secondary foreground pair.
- **Dependencies:** `fcitx::Color`, `<cmath>`.
- **Integration role:** Used by theme color population when desktop accent color is active.
- **Risks/study notes:** Threshold `luma > 0.5` is heuristic; accessibility contrast may vary by theme/background composition.

### FILE: `sources/input/fcitx5/src/ui/classic/colorhelper.h`
- **Purpose:** Declaration for accent foreground derivation helper.
- **Important symbols/config:** `std::pair<Color, Color> accentForeground(const Color&)`.
- **Dependencies:** color type header.
- **Integration role:** Shared utility for theme engine.
- **Risks/study notes:** Minimal; no state.

---

### FILE: `sources/input/fcitx5/src/ui/classic/common.h`
- **Purpose:** Common utility aliases and logging macros for classic UI sources.
- **Important symbols/config:** `GObjectUniquePtr`, `CLASSICUI_DEBUG/ERROR/INFO`, declared log category.
- **Dependencies:** glib object API, fcitx logging/misc.
- **Integration role:** Standardizes ownership/logging patterns across files.
- **Risks/study notes:** Logging category must be defined once (`classicui.cpp`).

---

### FILE: `sources/input/fcitx5/src/ui/classic/inputwindow.cpp`
- **Purpose:** Core input-panel layout/render/interaction engine (shared logic for XCB + Wayland windows).
- **Important symbols/config:** Pango text shaping + attributes (`insertAttr`, `setTextToLayout`), candidate processing (`resizeCandidates`, placeholder skipping), Yoga-based layout (`updateYogaLayout`), rendering (`paint`), interactions (`click`, `wheel`, `hover`), DPI override (`setFontDPI`).
- **Dependencies:** cairo, pango, Yoga, fcitx input panel/candidate APIs, theme/colors.
- **Integration role:** Backend-neutral presentation logic reused by `XCBInputWindow` and `WaylandInputWindow`.
- **Risks/study notes:** Complex state sync between text/candidate layouts and Yoga nodes; performance and correctness sensitive under frequent updates and long candidate lists.

### FILE: `sources/input/fcitx5/src/ui/classic/inputwindow.h`
- **Purpose:** Declaration of shared input-panel renderer/model.
- **Important symbols/config:** `MultilineLayout`, candidate region tracking, Yoga node ownership, protected helper methods for derived windows.
- **Dependencies:** pango/yoga/cairo/fcitx data types.
- **Integration role:** Base class for backend-specific input windows.
- **Risks/study notes:** Protected mutable state is broad; subclass misuse could break invariants (`visible_`, hover regions, scale).

---

### FILE: `sources/input/fcitx5/src/ui/classic/plasmathemewatchdog.cpp`
- **Purpose:** Watches Plasma theme generator process and triggers theme reload callbacks.
- **Important symbols/config:** Spawns `fcitx5-plasma-theme-generator --fd <pipefd>`; PDEATHSIG handling (`procctl`/`prctl`); IO-driven debounce timer before callback.
- **Dependencies:** event loop IO/time events, process APIs (`fork/execvp/kill/waitpid`), `StandardPaths`.
- **Integration role:** Bridges external Plasma theme generation to runtime theme refresh.
- **Risks/study notes:** Process management edge cases (missing runtime deps, abrupt child exit) are handled by cleanup callback, but can still cause repeated reload churn.

### FILE: `sources/input/fcitx5/src/ui/classic/plasmathemewatchdog.h`
- **Purpose:** Watchdog class interface/state for Plasma theme monitor.
- **Important symbols/config:** `isAvailable()`, `isRunning()`, `cleanup()`, `generator_`, `ioEvent_`, `timerEvent_`.
- **Dependencies:** event loop + UnixFD wrappers.
- **Integration role:** Owned by `ClassicUI` when Plasma theming is active.
- **Risks/study notes:** Lifecycle correctness depends on destructor calling `cleanup()` (implemented).

---

### FILE: `sources/input/fcitx5/src/ui/classic/portalsettingmonitor.cpp`
- **Purpose:** Generic monitor for XDG portal `org.freedesktop.portal.Settings` keys via DBus.
- **Important symbols/config:** `watch(interface,name,callback)`, service owner tracking, `SettingChanged` match rules, async `Read` query with `NoReply` retry limit (`PORTAL_RETRY_LIMIT=3`).
- **Dependencies:** fcitx DBus bus/match/service watcher APIs, handler tables.
- **Integration role:** Shared settings bridge used by classic theme and Wayland cursor theme for dynamic system settings.
- **Risks/study notes:** Variant unwrapping handles nested `v`; stale watcher/query slot coordination is subtle under service restarts.

### FILE: `sources/input/fcitx5/src/ui/classic/portalsettingmonitor.h`
- **Purpose:** Key/data structures and monitor interface for portal setting subscriptions.
- **Important symbols/config:** `PortalSettingKey` + hash specialization; `PortalSettingData` with `matchSlot/querySlot/retry`; `MultiHandlerTable`.
- **Dependencies:** std hash extension, dbus service watcher, handler table internals.
- **Integration role:** Type-safe backbone for multi-subscriber key watching.
- **Risks/study notes:** Custom hash/equals contract must remain aligned.

---

### FILE: `sources/input/fcitx5/src/ui/classic/theme.cpp`
- **Purpose:** Theme asset loading, caching, drawing, masking, icon/text-icon generation, and accent color application.
- **Important symbols/config:** `ThemeImage` constructors for tray icons/background/action; `paintTile` 9-slice scaling; `Theme::load(...)` system/user theme layering; `mask()` region extraction from alpha bitmap; `populateColor()` accent overrides using `ColorField`.
- **Dependencies:** cairo, gdk-pixbuf/gio/glib, pango, fcitx config/paths/icon theme, color helpers.
- **Integration role:** Visual engine consumed by input window/menu/tray rendering and blur mask generation.
- **Risks/study notes:** Large surface area with mixed image formats and fallback drawing; mask extraction and per-frame paint cost are hotspots for correctness/perf.

### FILE: `sources/input/fcitx5/src/ui/classic/theme.h`
- **Purpose:** Theme schema/config enums/classes and rendering API.
- **Important symbols/config:** `ThemeConfig` hierarchy (`InputPanelThemeConfig`, `MenuThemeConfig`, `BackgroundImageConfig`, etc.); enums (`Gravity`, `PageButtonAlignment`, `ColorField`); `Theme` API and cached computed colors.
- **Dependencies:** fcitx config framework, cairo, icon theme, color/rect.
- **Integration role:** Single source of truth for classic UI visuals and theme customization.
- **Risks/study notes:** Many config combinations; needs robust defaults and validation in editors.

---

### FILE: `sources/input/fcitx5/src/ui/classic/waylandcursor.cpp`
- **Purpose:** Manages Wayland pointer cursor surface/animation and cursor-shape protocol fallback.
- **Important symbols/config:** `setupCursorShape()` for `wp_cursor_shape_v1`; `update()` chooses protocol-shape vs themed cursor buffer; frame+timer synchronization (`maybeUpdate`) for animated cursors; output scale handling.
- **Dependencies:** wayland cursor API, wayland globals (`WlCompositor`, `WlOutput`, cursor-shape manager), event loop timers.
- **Integration role:** Provides pointer cursor behavior for Wayland UI windows.
- **Risks/study notes:** Scale/frame duration logic is delicate; invalid divisibility by scale skips updates to avoid protocol issues.

### FILE: `sources/input/fcitx5/src/ui/classic/waylandcursor.h`
- **Purpose:** Cursor manager class declaration for Wayland pointer.
- **Important symbols/config:** surface/callback/timer state; `outputScale_`; optional cursor-shape device.
- **Dependencies:** wayland cursor and wrapper headers.
- **Integration role:** Owned lazily by `WaylandPointer`.
- **Risks/study notes:** State machine correctness depends on paired timer+frame callbacks.

---

### FILE: `sources/input/fcitx5/src/ui/classic/waylandcursortheme.cpp`
- **Purpose:** Loads and caches Wayland cursor themes by scale; reacts to env and portal settings.
- **Important symbols/config:** Env parsing `XCURSOR_SIZE` / `XCURSOR_THEME`; DBus portal watches for GNOME cursor keys; `loadCursorTheme(scale)` cache map by computed size.
- **Dependencies:** `wl_cursor_theme_load`, wayland shm global, optional DBus portal monitor.
- **Integration role:** Supplies themed cursor assets to `WaylandCursor`.
- **Risks/study notes:** Default fallback size 24; cache invalidated on theme/size changes via `themeChangedSignal_` but consumers must react correctly.

### FILE: `sources/input/fcitx5/src/ui/classic/waylandcursortheme.h`
- **Purpose:** Declaration for cursor theme manager and cached theme info.
- **Important symbols/config:** `WaylandCursorInfo`, `themeChanged()`, `themes_` map, optional portal watchers.
- **Dependencies:** wayland shm wrapper, signals, portal monitor.
- **Integration role:** Wayland cursor configuration abstraction.
- **Risks/study notes:** Header declares unused private methods (`timerCallback`, `frameCallback`) not implemented here; likely leftover and worth cleanup check.

---

### FILE: `sources/input/fcitx5/src/ui/classic/waylandinputwindow.cpp`
- **Purpose:** Wayland-specific input window host: event wiring, panel surface management (v1/v2), blur integration, rendering.
- **Important symbols/config:** Handles pointer/touch/axis callbacks from `WaylandWindow`; `update()` chooses `zwp_input_panel_surface_v1` vs `zwp_input_popup_surface_v2`; `updateBlur()` uses theme blur margin/mask.
- **Dependencies:** `InputWindow` base logic, Wayland IM/panel protocols, KWin blur protocol, cairo, fcitx input context.
- **Integration role:** Concrete Wayland front-end for candidate/preedit panel painting and interactions.
- **Risks/study notes:** Multiple protocol paths and lifecycle transitions (show/hide/destroy/recreate) are race-prone; defensive null checks are present but behavior depends on compositor support.

### FILE: `sources/input/fcitx5/src/ui/classic/waylandinputwindow.h`
- **Purpose:** Declaration of Wayland input window wrapper around shared `InputWindow`.
- **Important symbols/config:** panel surface handles (`ZwpInputPanelSurfaceV1`, `ZwpInputPopupSurfaceV2`), scroll accumulator, blur manager/object, repaint IC tracking.
- **Dependencies:** Wayland protocol wrappers and fcitx trackable refs.
- **Integration role:** Backend-specific state container.
- **Risks/study notes:** Must keep protocol objects synchronized with current focused IC (`v2IC_`).

---

### FILE: `sources/input/fcitx5/src/ui/classic/waylandpointer.cpp`
- **Purpose:** Binds Wayland seat pointer/touch events to `WaylandWindow` interaction signals.
- **Important symbols/config:** Seat capability listener creates/destroys pointer/touch; pointer enter updates cursor and focus window; motion/button/axis forwarding; touch down/up forwarding.
- **Dependencies:** Wayland seat/pointer/touch wrappers, `WaylandCursor`, `WaylandWindow`.
- **Integration role:** Input event bridge for Wayland UI windows.
- **Risks/study notes:** Multi-touch TODO remains; current logic tracks a single touch focus.

### FILE: `sources/input/fcitx5/src/ui/classic/waylandpointer.h`
- **Purpose:** Pointer/touch controller declaration for Wayland UI.
- **Important symbols/config:** lazy `cursor()`, `enterSerial_`, focused window refs and coordinates.
- **Dependencies:** signals, trackable refs, wayland wrappers.
- **Integration role:** Owned by `WaylandUI`; supplies cursor serial for `set_cursor`.
- **Risks/study notes:** Enter serial validity is essential; stale serial means cursor updates are ignored.

---

### FILE: `sources/input/fcitx5/src/ui/classic/waylandshmwindow.cpp`
- **Purpose:** Wayland window implementation using SHM double buffering.
- **Important symbols/config:** `prerender()` chooses free buffer (max 2), resizes/recreates buffer by scaled size, marks `pending_` when all busy; `render()` handles fractional-scale viewport vs integer output-scale path.
- **Dependencies:** `wayland::Buffer`, `WaylandWindow`, `WlShm`, fcitx defer event loop.
- **Integration role:** Rendering substrate used by `WaylandInputWindow`.
- **Risks/study notes:** Busy-buffer starvation leads to deferred repaint reliance; correctness depends on `rendered()` callback firing promptly.

### FILE: `sources/input/fcitx5/src/ui/classic/waylandshmwindow.h`
- **Purpose:** Class declaration for SHM-backed Wayland window.
- **Important symbols/config:** buffer vector, current buffer pointer, pending repaint defer event.
- **Dependencies:** `Buffer` and `WaylandWindow`.
- **Integration role:** Concrete `WaylandWindow` subclass returned by `WaylandUI::newWindow()`.
- **Risks/study notes:** Current buffer is non-owning pointer into `buffers_`; vector mutations must keep pointer usage safe (handled in code path).

---

### FILE: `sources/input/fcitx5/src/ui/classic/waylandui.cpp`
- **Purpose:** Wayland backend coordinator (`UIInterface` impl) for classic UI.
- **Important symbols/config:** Requests key globals; reacts to global create/remove (input panel, compositor/shm, seat, blur manager, fractional scale/viewporter); `setupInputWindow()` gate checks for required globals.
- **Dependencies:** wayland display globals, `WaylandPointer`, `WaylandInputWindow`, `WaylandCursorTheme`.
- **Integration role:** Per-wayland-display UI instance created by `ClassicUI`.
- **Risks/study notes:** Dynamic global availability handling is good, but missing globals means partial functionality until compositor advertises interfaces.

### FILE: `sources/input/fcitx5/src/ui/classic/waylandui.h`
- **Purpose:** Declaration of Wayland UI backend wrapper.
- **Important symbols/config:** holds `display_`, global connections, cursor theme/pointer/input window objects; `newWindow()` factory.
- **Dependencies:** classic UI abstractions + wayland display wrappers.
- **Integration role:** Backend implementation for `UIInterface`.
- **Risks/study notes:** `setEnableTray` is intentionally no-op on Wayland path.

---

### FILE: `sources/input/fcitx5/src/ui/classic/waylandwindow.cpp`
- **Purpose:** Base class for Wayland windows: surface lifecycle, output scale/transform tracking, fractional-scale setup, deferred repaint scheduling.
- **Important symbols/config:** `createWindow()`, `updateScale()`, `bufferScale()` calculation (`ScaleDominator=120`), `setScaleAndTransform`.
- **Dependencies:** wayland compositor/surface/output + fractional-scale/viewporter protocols, event loop.
- **Integration role:** Common foundation for render-capable Wayland window subclasses.
- **Risks/study notes:** Fractional scale path depends on both manager + viewporter; fallback path must preserve visual quality and repaint timing.

### FILE: `sources/input/fcitx5/src/ui/classic/waylandwindow.h`
- **Purpose:** Declaration for Wayland base window API/signals/state.
- **Important symbols/config:** interaction signals (`hover/click/axis/leave/touch*`), scale state (`lastOutputScale_`, `lastFractionalScale_`), fractional protocol objects.
- **Dependencies:** wayland protocol wrappers, `Window` base, trackable/signal/event utilities.
- **Integration role:** Shared abstraction used by input window and pointer dispatch.
- **Risks/study notes:** Comments note anti-repaint-churn strategy; verify repaint throttling under rapid scale changes.

---

### FILE: `sources/input/fcitx5/src/ui/classic/window.cpp`
- **Purpose:** Minimal backend-agnostic base `Window` implementation.
- **Important symbols/config:** `resize()` stores width/height.
- **Dependencies:** none beyond header.
- **Integration role:** Parent for `WaylandWindow`/`XCBWindow` branches.
- **Risks/study notes:** Simple POD-like behavior.

### FILE: `sources/input/fcitx5/src/ui/classic/window.h`
- **Purpose:** Abstract rendering window contract.
- **Important symbols/config:** pure virtual `prerender()` and `render()`, virtual `resize`, width/height getters.
- **Dependencies:** cairo surface type.
- **Integration role:** Unifies rendering pipeline shape across backends.
- **Risks/study notes:** Derived classes must manage actual surface buffers and window-system commits.

---

### FILE: `sources/input/fcitx5/src/ui/classic/xcbinputwindow.cpp`
- **Purpose:** X11/XCB implementation of input panel window behavior.
- **Important symbols/config:** EWMH/ICCCM setup in `postCreateWindow`; screen-aware placement (`calculatePositionX/Y`, `getClosestScreen`); DPI update by position; blur region property `_KDE_NET_WM_BLUR_BEHIND_REGION`; X event handling for click/wheel/hover/expose.
- **Dependencies:** XCB core/aux/EWMH/ICCCM, `InputWindow`, theme masking, xcb addon APIs.
- **Integration role:** Concrete X11 panel renderer and interaction endpoint.
- **Risks/study notes:** Position heuristics (especially Y flip and shadow margins) can misplace on unusual multi-monitor/topology setups.

### FILE: `sources/input/fcitx5/src/ui/classic/xcbinputwindow.h`
- **Purpose:** Declaration for XCB input window class.
- **Important symbols/config:** inherits `XCBWindow` + protected `InputWindow`; blur atom and cached dpi.
- **Dependencies:** XCB + fcitx input context + local headers.
- **Integration role:** Interface used by `XCBUI` to update and filter events.
- **Risks/study notes:** Multiple inheritance requires careful method scope (input base is protected intentionally).

---

### FILE: `sources/input/fcitx5/src/ui/classic/xcbmenu.cpp`
- **Purpose:** Popup menu system for tray/status actions on X11, including submenus and delayed activation.
- **Important symbols/config:** event filter for mouse/focus/key/expose; menu hierarchy controls (`setParent/setChild/hide*`); hover-to-popup timer; size/layout/render with pango + themed assets; `MenuPool` object reuse keyed by `Menu*`.
- **Dependencies:** XCB, pango/cairo, fcitx action/menu/UI manager/event loop, theme.
- **Integration role:** Provides right-click menu UX for tray and nested action menus.
- **Risks/study notes:** Complex focus/mouse state transitions and async timers can create subtle stuck submenu states; relies on up-to-date `menu_->actions()` ordering.

### FILE: `sources/input/fcitx5/src/ui/classic/xcbmenu.h`
- **Purpose:** Type definitions and interfaces for XCB menu rendering/pooling.
- **Important symbols/config:** `MenuItem` layout state, `ConstrainAdjustment`, `XCBMenu`, `MenuPool`.
- **Dependencies:** XCB, pango, fcitx action/menu/signals/event loop.
- **Integration role:** Structural API used by tray window/menu interactions.
- **Risks/study notes:** `MenuPool` keyed by raw `Menu*` with destruction callbacks; lifetime assumptions must hold.

---

### FILE: `sources/input/fcitx5/src/ui/classic/xcbtraywindow.cpp`
- **Purpose:** XEmbed/system-tray window management, tray icon painting, and context menu population.
- **Important symbols/config:** tray protocol atoms (`_NET_SYSTEM_TRAY_*`), dock discovery/refresh, tray orientation/visual handling, menu actions (group/config/restart/exit + status actions), icon paint via `Theme::loadImage`.
- **Dependencies:** XCB/EWMH/ICCCM, fcitx instance/input method/status area/UI manager, menu subsystem.
- **Integration role:** X11 tray presence for classic UI when notification-item/SNI isn’t used.
- **Risks/study notes:** Legacy system tray protocol interoperability varies by desktop/panel; visual/depth mismatches handled but still environment-sensitive.

### FILE: `sources/input/fcitx5/src/ui/classic/xcbtraywindow.h`
- **Purpose:** Declaration for tray window class and related menu/action state.
- **Important symbols/config:** dock callback, tray atoms/visual/depth/orientation hints, `MenuPool`, dynamic action lists.
- **Dependencies:** XCB, fcitx actions/menus, xcb addon APIs.
- **Integration role:** State container and API surface for X11 tray lifecycle.
- **Risks/study notes:** Dynamic action lists (`std::list<SimpleAction>`) must remain registered/valid while menus are shown.

