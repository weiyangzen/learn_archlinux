# Research: sources/desktop/xdg-desktop-portal-gnome/src/xdg-desktop-portal-gnome.gresource.xml

Source group: `group-017664-3a41f9cd4dd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal-gnome/src/screenshotdialog.c`
- **Purpose:** Implements `ScreenshotDialog` (`AdwWindow`) flow for capture options, invoking GNOME Shell screenshot D-Bus methods, and returning user decision via a custom `done(int response, string filename)` signal.
- **Important symbols/config:**  
  - Action group `dialog.*`: `grab` (`screen|window|area`), `pointer` (bool), `border` (bool).  
  - UI state switches through `stack` / `header_stack` (`options` vs `screenshot`).  
  - `skip_dialog` bypasses preview/confirmation and immediately emits success.
- **Dependencies:** GTK4/Libadwaita, `OrgGnomeShellScreenshot` proxy (generated D-Bus API), `GDesktopAppInfo` for requestor app label.
- **Integration role:** Core backend-side UX for screenshot portal consent/share path; called from higher portal implementation (`screenshot_init` path in main daemon).
- **Risks:**  
  - Async finish handlers ignore `success` out-param and only check call-level error.  
  - Error paths mostly `g_print()` and return; no portal response emitted here.  
  - Constructor immediately triggers `do_take_screenshot()`; behavior depends on caller expecting eager capture.
- **Study notes:** `update_border()` is key policy logic for which options are valid per capture mode.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/screenshotdialog.h`
- **Purpose:** Public type/API declaration for screenshot dialog object.
- **Important symbols:** `SCREENSHOT_TYPE_DIALOG`, `screenshot_dialog_new(app_id, permission_store_checked, shell)`.
- **Dependencies:** `shell-dbus.h` for `OrgGnomeShellScreenshot`.
- **Integration role:** Bridge header used by screenshot portal implementation.
- **Risks:** Minimal; thin declaration layer.
- **Study notes:** Constructor requires already-created shell screenshot proxy.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/screenshotdialog.ui`
- **Purpose:** GTK template for screenshot preview/options window.
- **Important symbols/config:**  
  - Action bindings: `dialog.grab`, `dialog.pointer`, `dialog.border`.  
  - Delay control via `delay_adjustment` (`upper=60`, default `1`).  
  - Stack pages `screenshot` and `options`.
- **Dependencies:** GTK4 XML template + i18n strings.
- **Integration role:** Bound in `screenshot_dialog_class_init`, drives callback wiring.
- **Risks:** UI enables option combinations; correctness relies on C-side `update_border()`.
- **Study notes:** Radio behavior for grab mode is done with grouped `GtkCheckButton`s.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/session.c`
- **Purpose:** Base session object around `XdpImplSessionSkeleton`, with global lookup registry.
- **Important symbols/config:**  
  - Global `sessions` hash (`id -> Session*`).  
  - Lifecycle: `session_export`, `session_unexport`, `session_close(notify)`.  
  - Virtual hook `SessionClass->close`.
- **Dependencies:** GObject + GDBus skeleton generated types.
- **Integration role:** Shared infrastructure for portal features with long-lived session objects (e.g., screencast/remote desktop patterns).
- **Risks:** Manual ref/unref sequencing is subtle; misuse can leak or double-unref in subclasses.
- **Study notes:** `handle_close` D-Bus method maps directly to `session_close(..., FALSE)` then completes call.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/session.h`
- **Purpose:** Defines `Session` data layout/API and subclass contract.
- **Important symbols:** `exported`, `closed`, `id`, `peer_name`, `close` vfunc.
- **Dependencies:** `xdg-desktop-portal-dbus.h`.
- **Integration role:** Common header for all session-based portal modules.
- **Risks:** Struct is public; out-of-tree code could depend on internals.
- **Study notes:** Includes `G_DEFINE_AUTOPTR_CLEANUP_FUNC(Session, g_object_unref)` for convenience.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/settings.c`
- **Purpose:** Implements portal `org.freedesktop.impl.portal.Settings` backend with GNOME settings + derived namespaces.
- **Important symbols/config:**  
  - `settings` hash: namespace -> `SettingsBundle(schema, GSettings)`.  
  - Supports `Read` / `ReadAll`; wildcard namespace matching (`*`).  
  - Derived namespaces/keys: `org.freedesktop.appearance` (`color-scheme`, `contrast`, `accent-color`, `reduced-motion`), `org.gnome.fontconfig/serial`.  
  - `enable_animations` synced from `ShellIntrospect` when available.
- **Dependencies:** GSettings schemas, `ShellIntrospect`, `FcMonitor`, generated XDP settings skeleton.
- **Integration role:** Always initialized, even in “settings-only” mode when display server init fails.
- **Risks:**  
  - Assumes some schemas exist; partial schema absence is tolerated but can change output shape.  
  - Mapping enums to portal values must stay aligned with GNOME enum definitions.  
  - Global mutable state (`enable_animations`, `fontconfig_serial`) shared across callbacks.
- **Study notes:** Good example of translating desktop-specific settings into cross-desktop portal contract.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/settings.h`
- **Purpose:** Export-only init entrypoint for settings backend.
- **Important symbols:** `settings_init(GDBusConnection*, GError**)`.
- **Dependencies:** GIO.
- **Integration role:** Called first in daemon startup.
- **Risks:** None in header.
- **Study notes:** Settings backend is foundational; failure still logs warning and continues where possible.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/shellintrospect.c`
- **Purpose:** Tracks GNOME Shell introspection state (window list + animations-enabled) via D-Bus proxy.
- **Important symbols/config:**  
  - Singleton `shell_introspect_get()`.  
  - Types: `ShellIntrospect`, `ShellWindow(id,title,app_id)`.  
  - Signals: `windows-changed`, `animations-enabled-changed`.  
  - Listener refcount gates window syncing work.
- **Dependencies:** `OrgGnomeShellIntrospect` proxy (`shell-dbus.h`), GListStore, GBus name watching.
- **Integration role:** Used by settings backend and window-selection-related UI logic in other modules.
- **Risks:**  
  - No explicit teardown for singleton/watcher (acceptable for daemon lifetime, but not library-friendly).  
  - `shell_introspect_wait_for_windows()` blocks main context until initialized; caller must use carefully.
- **Study notes:** Window titles are escaped with `g_markup_escape_text`, suggesting direct UI rendering safety concerns were considered.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/shellintrospect.h`
- **Purpose:** Public API for shell introspection singleton and window model access.
- **Important symbols:** listener ref/unref, `shell_introspect_get_windows`, `shell_introspect_are_animations_enabled`.
- **Dependencies:** GObject/GIO.
- **Integration role:** Shared contract across modules needing shell state.
- **Risks:** `wait_for_windows` implies sync/blocking semantics; misuse can stall flows.
- **Study notes:** `ShellWindow` is an exposed GObject type with dup/getters.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/testappchooser.c`
- **Purpose:** Standalone test utility for `AppChooserDialog`.
- **Important symbols/config:** CLI options `--default`, `--content-type`, `--location`; prints selected app ID or `canceled`.
- **Dependencies:** GTK + app chooser dialog module.
- **Integration role:** Developer/testing aid, not production daemon path.
- **Risks:** Uses GTK main loop style (`gtk_main`) consistent with older patterns; likely test-only.
- **Study notes:** Useful for reproducing app chooser behavior quickly from terminal.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/usb.c`
- **Purpose:** Implements USB portal `AcquireDevices` request handling and response completion.
- **Important symbols/config:**  
  - `UsbDialogHandle` carries invocation, request, dialog, parent window, results, response code.  
  - Response mapping: `APPLY->SUCCESS`, `CANCEL->CANCELLED`, close/delete->OTHER.  
  - Exports request handle and supports `handle-close`.
- **Dependencies:** `XdpImplUsb` skeleton, `Request` abstraction, `GxdpExternalWindow`, `UsbDialog`.
- **Integration role:** D-Bus entrypoint for USB device access consent flow.
- **Risks:**  
  - If request closes while dialog active, handle is freed immediately; correctness depends on no late callbacks.  
  - Parenting uses fake transient window + external-parent bridging; backend/display edge cases possible.
- **Study notes:** Sanitizes outgoing `devices` result into `a(sa{sv})`, stripping inbound access-options complexity.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/usb.h`
- **Purpose:** USB backend init declaration.
- **Important symbols:** `usb_init(...)`.
- **Dependencies:** GIO.
- **Integration role:** Called in main daemon startup sequence.
- **Risks:** None in header.
- **Study notes:** Simple module boundary.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/usbdialog.c`
- **Purpose:** Consent dialog listing USB devices requested by an app and emitting allow/deny response.
- **Important symbols/config:**  
  - `UsbDialog` template children: `device_list`, `heading`, `stack`.  
  - Parses udev-ish properties for vendor/model/serial fields.  
  - `response` signal with GTK response codes.
- **Dependencies:** Libadwaita UI widgets, `GDesktopAppInfo`, device metadata variant parsing.
- **Integration role:** UI frontend used by `usb.c` request handler.
- **Risks:**  
  - `parse_udev_string()` result for serial is computed then unused in label assignment (serial shown unparsed).  
  - If device property shapes vary, dialog may show many “Unknown …” fallbacks.
- **Study notes:** Icon resource path setup is explicit (`gtk_icon_theme_add_resource_path`) for bundled symbolic icon.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/usbdialog.h`
- **Purpose:** Type declaration/API for USB dialog.
- **Important symbols:** `USB_TYPE_DIALOG`, `usb_dialog_new(app_id, devices)`.
- **Dependencies:** GTK/Adwaita.
- **Integration role:** Consumed by USB backend module.
- **Risks:** None in header.
- **Study notes:** Constructor expects original `devices` variant from portal call.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/usbdialog.ui`
- **Purpose:** UI template for USB allow/deny dialog with device list and empty-state page.
- **Important symbols/config:**  
  - Header buttons `_Deny` / `_Allow` callbacks.  
  - `GtkStack` pages: `usb-devices`, `empty-state`.
- **Dependencies:** Adwaita preferences widgets and status page.
- **Integration role:** Bound directly in `usbdialog.c`.
- **Risks:** C code currently always populates list page; empty-state page visibility logic not shown here.
- **Study notes:** Uses `GtkSizeGroup` to equalize action button sizes.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/utils.c`
- **Purpose:** Shared helpers: error-domain registration and UTF-8 edit distance function.
- **Important symbols/config:**  
  - `xdg_desktop_portal_error_quark()` registers D-Bus error names for portal error enum.  
  - `str_distance(a,b)` implements Levenshtein-like distance.
- **Dependencies:** GIO/GLib.
- **Integration role:** Common utility layer used by multiple portal modules.
- **Risks:** `str_distance` implementation appears fragile (degenerate cases and row-copy sizing deserve close verification before reuse in correctness-critical paths).
- **Study notes:** Error domain mapping is central for consistent D-Bus error replies.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/utils.h`
- **Purpose:** Shared constants/enums/prototypes.
- **Important symbols/config:**  
  - `DESKTOP_PORTAL_OBJECT_PATH`.  
  - Error enum + response enum + `XDG_DESKTOP_PORTAL_ERROR` macro.
- **Dependencies:** GDK include (for broader project convenience).
- **Integration role:** Common include for most backend modules.
- **Risks:** Shared enums must remain aligned with protocol expectations.
- **Study notes:** Response enum values map to portal standard success/cancel/other triad.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/wallpaper.c`
- **Purpose:** Implements wallpaper portal `SetWallpaperURI`, including optional preview dialog and applying settings.
- **Important symbols/config:**  
  - `WallpaperDialogHandle` tracks request lifecycle and pending async copy.  
  - `show-preview` option controls whether UI is shown.  
  - Wallpaper written via `set_gsettings()` to `org.gnome.desktop.background` keys: `picture-uri`, `picture-uri-dark`, `picture-options=ZOOM`.
- **Dependencies:** XDP wallpaper skeleton, `Request`, `WallpaperDialog`, `GxdpExternalWindow`, GSettings.
- **Integration role:** Portal backend handler bridging URI input to GNOME desktop settings.
- **Risks:**  
  - Writes copied file to `${XDG_CONFIG_HOME}/background` URI with no visible directory creation/extension handling.  
  - Async copy/load failures become warning + non-success response; no richer error info returned.
- **Study notes:** Always exports request; direct-apply path (no preview) is fully async.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/wallpaper.h`
- **Purpose:** Wallpaper backend init declaration.
- **Important symbols:** `wallpaper_init(...)`.
- **Dependencies:** GIO.
- **Integration role:** Startup registration in main daemon.
- **Risks:** None in header.
- **Study notes:** Thin module entrypoint.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/wallpaperdialog.c`
- **Purpose:** Preview/confirm dialog for wallpaper setting.
- **Important symbols/config:**  
  - Signal `response(int)` with apply/cancel.  
  - Async image load into temp file, then pass URI to `WallpaperPreview`.
- **Dependencies:** `WallpaperPreview`, GIO async file APIs, Adwaita window template.
- **Integration role:** UI layer used by wallpaper backend when `show-preview=true`.
- **Risks:**  
  - If load/store fails, it logs warning; no explicit stack switch to empty state shown in code.  
  - `app_id` parameter currently unused in constructor.
- **Study notes:** Uses temp file indirection before preview, likely to normalize access and avoid direct remote URI handling issues.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/wallpaperdialog.h`
- **Purpose:** Type/API declaration for wallpaper preview dialog.
- **Important symbols:** `wallpaper_dialog_new`, `wallpaper_dialog_get_uri`.
- **Dependencies:** GTK/Adwaita.
- **Integration role:** Consumed by `wallpaper.c`.
- **Risks:** Getter can return `NULL` before async load completes.
- **Study notes:** Caller must handle async readiness implicitly via user interaction timing.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/wallpaperdialog.ui`
- **Purpose:** Dialog template for wallpaper confirmation.
- **Important symbols/config:**  
  - Header actions `_Cancel` and `_Set`.  
  - Contains `WallpaperPreview` widget plus an `empty-state` stack page.
- **Dependencies:** Custom widget registration needed (`WallpaperPreview` type).
- **Integration role:** Bound in `wallpaperdialog.c`.
- **Risks:** Empty-state visibility control not visible in this file alone.
- **Study notes:** Size group keeps action buttons visually balanced.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/wallpaperpreview.c`
- **Purpose:** Custom widget rendering a desktop wallpaper mock preview (background, panel, clock, window chrome).
- **Important symbols/config:**  
  - Uses `GnomeBG` + `GnomeDesktopThumbnailFactory` for thumbnail rendering.  
  - Tracks clock format from `org.gnome.desktop.interface::clock-format`; updates every second but only re-renders label when minute changes.  
  - Shows slideshow emblem when `gnome_bg_changes_with_time`.
- **Dependencies:** GTK drawing area/cairo, gnome-bg unstable API, gsettings.
- **Integration role:** Visual component embedded in wallpaper dialog.
- **Risks:**  
  - Depends on unstable `gnome-bg` API.  
  - Assumes monitor index 0 exists for geometry in draw path.
- **Study notes:** CSS provider is lazily installed once on first map from bundled resource.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/wallpaperpreview.css`
- **Purpose:** Styling for wallpaper preview overlays (panel, fake windows, shadows).
- **Important symbols/config:** classes `desktop-preview`, `window`, `window.front`, `.header-bar`.
- **Dependencies:** GTK CSS variables like `@window_bg_color`.
- **Integration role:** Loaded at runtime by `wallpaper_preview_map`.
- **Risks:** Uses legacy-like selector names (`widget.window`) that may be theme/GTK-version sensitive.
- **Study notes:** Visual design mimics GNOME shell/workspace layered windows.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/wallpaperpreview.h`
- **Purpose:** Declares `WallpaperPreview` custom widget API.
- **Important symbols:** type macros, `wallpaper_preview_set_image`.
- **Dependencies:** GTK.
- **Integration role:** Used by wallpaper dialog module.
- **Risks:** Manual type macros instead of `G_DECLARE_*` pattern; maintainers must keep declarations consistent.
- **Study notes:** API is intentionally small: set image URI only.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/wallpaperpreview.ui`
- **Purpose:** UI structure for preview widget (drawing area + overlay shell chrome + spinner).
- **Important symbols/config:** stack with spinner/default preview, overlay icons from gresource assets, clock label id.
- **Dependencies:** Adwaita + resource SVG assets.
- **Integration role:** Template for custom widget class.
- **Risks:** Fixed requested size (`384x208`) may limit responsiveness in unusual DPI/layout contexts.
- **Study notes:** Uses composited overlays to avoid real shell dependency for preview framing.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/xdg-desktop-portal-gnome.c`
- **Purpose:** Main daemon entrypoint; acquires D-Bus name and initializes portal backends.
- **Important symbols/config:**  
  - CLI options: `--verbose`, `--replace`, `--version`.  
  - `settings_only` fallback when `gxdp_init_gtk` fails (non-compatible display server).  
  - Registers many backends in `on_bus_acquired`.
- **Dependencies:** GLib main loop/signals, GDBus, gxdp, libadwaita, all module init functions.
- **Integration role:** Orchestrator process for `org.freedesktop.impl.portal.desktop.gnome`.
- **Risks:**  
  - Individual backend init failures are logged and ignored, potentially yielding partial functionality.  
  - `outstanding_handles` allocated but not used in this file segment.
- **Study notes:** Settings backend starts even in headless/incompatible display scenarios, preserving minimal portal service.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/xdg-desktop-portal-gnome.gresource.xml`
- **Purpose:** Declares compiled UI/CSS/assets/icon resources shipped in binary.
- **Important symbols/config:** includes dialog UIs, wallpaper preview CSS/UI, shell icon assets, and aliased symbolic icon.
- **Dependencies:** GLib resource compiler pipeline.
- **Integration role:** Runtime resource lookup paths used by `gtk_widget_class_set_template_from_resource` and CSS/icon loaders.
- **Risks:** Resource path/name mismatches would fail at runtime (template/CSS/icon load errors).
- **Study notes:** Separate gresource blocks share same prefix; alias used to satisfy icon-theme lookup naming.

---

### `sources/desktop/xdg-desktop-portal-gnome/src/xdg-desktop-portal-gnome.gschema.xml`
- **Purpose:** Defines portal-specific GSettings schema (`org.gnome.portal`), currently centered on file chooser state.
- **Important symbols/config:** `org.gnome.portal.filechooser:last-folder-path` default `""`.
- **Dependencies:** GLib schema compilation/install.
- **Integration role:** Persistent backend state for file chooser module.
- **Risks:** Backward compatibility concerns if key paths/types change.
- **Study notes:** Minimal schema footprint; mostly namespace scaffold plus one child schema today.

