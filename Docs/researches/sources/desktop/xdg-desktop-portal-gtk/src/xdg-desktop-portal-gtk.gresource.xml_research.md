# Research: sources/desktop/xdg-desktop-portal-gtk/src/xdg-desktop-portal-gtk.gresource.xml

Source group: `group-017673-07a5b7849c9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-gtk/src/testappchooser.c`
- **Purpose**: Small standalone test harness for `AppChooserDialog`; prints selected app ID or `"canceled"`.
- **Important symbols/config**:
  - `close_cb()` reads selection via `app_chooser_dialog_get_info()` and exits GTK loop.
  - CLI options: `--default`, `--content-type`, `--location` (parsed by `gtk_init_with_args`).
  - Positional args become app ID allowlist (`apps[]`, NULL-terminated).
- **Dependencies**: GTK3, GLib, local `appchooserdialog.h` API.
- **Integration role**: Developer utility, not core portal daemon path.
- **Risks**:
  - No validation for malformed app IDs/args.
  - Uses deprecated-style `gtk_main()` loop pattern (fine for test tool, but not modern GTK4 style).
- **Study notes**: Good entry point for understanding expected `AppChooserDialog` construction contract.

## `sources/desktop/xdg-desktop-portal-gtk/src/utils.c`
- **Purpose**: Registers and exposes the portal-specific `GError` domain/quark for D-Bus error names.
- **Important symbols/config**:
  - `xdg_desktop_portal_error_entries[]` maps enum values to `org.freedesktop.portal.Error.*`.
  - `xdg_desktop_portal_error_quark()` lazily registers domain via `g_dbus_error_register_error_domain`.
- **Dependencies**: GIO D-Bus error APIs, enum definitions from `utils.h`.
- **Integration role**: Shared error typing for portal backends returning standardized D-Bus errors.
- **Risks**:
  - Enum-to-name ordering must stay synchronized with header enum values.
- **Study notes**: This is the canonical bridge between internal numeric errors and external D-Bus error strings.

## `sources/desktop/xdg-desktop-portal-gtk/src/utils.h`
- **Purpose**: Shared constants and error enum declarations for portal backend modules.
- **Important symbols/config**:
  - `DESKTOP_PORTAL_OBJECT_PATH` = `"/org/freedesktop/portal/desktop"`.
  - `XdgDesktopPortalErrorEnum` values.
  - `XDG_DESKTOP_PORTAL_ERROR` macro for quark accessor.
- **Dependencies**: GLib/GDK types (`GQuark`).
- **Integration role**: Common ABI-level header for portal object path and error domain usage.
- **Risks**:
  - Any enum change can silently break D-Bus error mapping if `utils.c` table isn’t updated.
- **Study notes**: Centralizes protocol-level constants; important for cross-module consistency.

## `sources/desktop/xdg-desktop-portal-gtk/src/wallpaper.c`
- **Purpose**: Implements wallpaper portal backend (`SetWallpaperURI`) and optional preview dialog flow.
- **Important symbols/config**:
  - `BACKGROUND_SCHEMA` = `org.gnome.desktop.background`.
  - `WallpaperDialogHandle`: lifecycle bundle for D-Bus invocation, request export, dialog state.
  - `handle_set_wallpaper_uri()` handles method call and `show-preview` option.
  - `set_gsettings()` writes `picture-uri` and `picture-options=ZOOM`.
  - Response codes use numeric values (`0/1/2`) for portal outcome.
- **Dependencies**:
  - D-Bus skeleton: `XdpImplWallpaper` (`xdg-desktop-portal-dbus.h`).
  - Request tracking (`request.h`), external parent window embedding (`externalwindow.h`).
  - Wallpaper preview dialog (`wallpaperdialog.h`), GSettings, GTK3.
- **Integration role**: Registered by daemon init; exports wallpaper interface on `DESKTOP_PORTAL_OBJECT_PATH`.
- **Risks**:
  - `set_wallpaper()` early failure (URI construction error) returns without sending a D-Bus response.
  - `wallpaper_dialog_get_uri()` may be `NULL` if image load hasn’t completed; apply path can pass invalid URI.
  - Full file read into memory before write (`g_file_load_contents*`) can be heavy for large images.
  - Hardcoded destination (`~/.config/background`) and schema assumptions reduce portability.
- **Study notes**: Core async chain is `SetWallpaperURI` -> optional dialog -> async read -> sync replace -> GSettings update -> portal completion.

## `sources/desktop/xdg-desktop-portal-gtk/src/wallpaper.h`
- **Purpose**: Public init declaration for wallpaper backend.
- **Important symbols/config**: `gboolean wallpaper_init (GDBusConnection *bus, GError **error);`
- **Dependencies**: GIO (`GDBusConnection`, `GError`).
- **Integration role**: Called from main daemon during bus acquisition (guarded by `BUILD_WALLPAPER`).
- **Risks**: Minimal; thin interface only.
- **Study notes**: Keep this stable for conditional build wiring.

## `sources/desktop/xdg-desktop-portal-gtk/src/wallpaperdialog.c`
- **Purpose**: Custom GTK window class for wallpaper confirmation preview.
- **Important symbols/config**:
  - GObject type: `WallpaperDialog` (`GtkWindow` subclass).
  - Custom signal `"response"` emitted with GTK-style response IDs.
  - Async loader `on_image_loaded_cb()` copies source image into a temp file and updates preview.
  - `wallpaper_dialog_get_uri()` returns prepared local URI.
- **Dependencies**:
  - Template/UI resource (`wallpaperdialog.ui`), child widget type `WallpaperPreview`.
  - GLib async file APIs.
- **Integration role**: UI component used by `wallpaper.c` when `show-preview=true`.
- **Risks**:
  - `g_file_new_tmp()` result/stream is not validated before `g_object_unref(stream)` and file write path.
  - On load failure, function only logs warning; no state switch to explicit error UI.
  - `app_id` parameter is currently unused.
- **Study notes**: Designed to normalize potentially remote URI into a local temp URI before apply.

## `sources/desktop/xdg-desktop-portal-gtk/src/wallpaperdialog.h`
- **Purpose**: Type/macros and constructor/accessor for `WallpaperDialog`.
- **Important symbols/config**:
  - `WALLPAPER_TYPE_DIALOG`, `WALLPAPER_DIALOG(...)`.
  - `wallpaper_dialog_new(picture_uri, app_id)`.
  - `wallpaper_dialog_get_uri()`.
- **Dependencies**: GTK type system.
- **Integration role**: Consumed by wallpaper portal backend.
- **Risks**: Exposes nullable URI accessor without explicit readiness contract.
- **Study notes**: Caller must treat returned URI as asynchronously populated.

## `sources/desktop/xdg-desktop-portal-gtk/src/wallpaperdialog.ui`
- **Purpose**: GTK Builder template for `WallpaperDialog` layout and actions.
- **Important symbols/config**:
  - Headerbar with `Cancel` and suggested-action `Set`.
  - Main `GtkStack` with `WallpaperPreview` plus `"empty-state"` label page.
  - Template callbacks: `wallpaper_dialog_cancel`, `wallpaper_dialog_apply`.
- **Dependencies**: GTK3 builder, translatable strings domain `xdg-desktop-portal-gtk`.
- **Integration role**: Resource-loaded UI for dialog class.
- **Risks**:
  - `empty-state` page exists but current C flow does not visibly switch to it on image load failure.
- **Study notes**: Stack design implies intended loading/error states; implementation appears partial.

## `sources/desktop/xdg-desktop-portal-gtk/src/wallpaperpreview.c`
- **Purpose**: Custom preview widget rendering wallpaper thumbnail + desktop chrome/clock overlay.
- **Important symbols/config**:
  - GObject type: `WallpaperPreview` (`GtkBox` subclass).
  - Draw callback builds thumbnail via `gnome_bg_create_thumbnail`.
  - Reads `org.gnome.desktop.interface::clock-format` and updates clock every second.
  - `wallpaper_preview_set_image()` sets `GnomeBG` filename and toggles slideshow icon.
- **Dependencies**:
  - GTK3, GDK Pixbuf, `libgnome-desktop` unstable API (`gnome-bg.h`), GSettings.
  - UI/CSS resources (`wallpaperpreview.ui`, `wallpaperpreview.css`).
- **Integration role**: Embedded in wallpaper dialog for pre-apply visual confirmation.
- **Risks**:
  - `self->bg` is allocated but not unref’d in `finalize` (leak).
  - Draw path does not guard null pixbuf.
  - Assumes GNOME settings schema availability.
- **Study notes**: Combines generated wallpaper rendering with lightweight shell-like overlay realism.

## `sources/desktop/xdg-desktop-portal-gtk/src/wallpaperpreview.css`
- **Purpose**: Styling for preview frames/labels/icons.
- **Important symbols/config**:
  - `.desktop-preview`: black top bar look, tiny white text/icons.
  - `.lockscreen-preview` rules present (top border, label shadow) though not clearly used in shown UI.
- **Dependencies**: Loaded as resource by widget map handler.
- **Integration role**: Visual polish layer for preview widget.
- **Risks**:
  - Hardcoded small font sizes may scale poorly on high-DPI/accessibility settings.
- **Study notes**: Contains style hooks beyond current template usage, suggesting planned/legacy lockscreen preview styling.

## `sources/desktop/xdg-desktop-portal-gtk/src/wallpaperpreview.h`
- **Purpose**: Public type and setter declaration for `WallpaperPreview`.
- **Important symbols/config**:
  - `WALLPAPER_TYPE_PREVIEW`, `WALLPAPER_PREVIEW(...)`.
  - `wallpaper_preview_set_image(...)`.
- **Dependencies**: GTK type system.
- **Integration role**: Used by dialog implementation and template type registration.
- **Risks**:
  - `wallpaper_preview_new()` exists in C but is not declared here (API surface mismatch).
- **Study notes**: Minimal API indicates intended usage through GtkBuilder template rather than manual construction.

## `sources/desktop/xdg-desktop-portal-gtk/src/wallpaperpreview.ui`
- **Purpose**: GTK Builder template for live wallpaper preview composition.
- **Important symbols/config**:
  - Root `GtkOverlay` with `GtkDrawingArea` background and overlay `GtkStack`.
  - Stack children: spinner (loading) and `desktop_preview` frame with fake top bar indicators/clock.
  - Extra overlay icon `animated_background_icon` (`slideshow-emblem`).
- **Dependencies**: GTK3 widgets, callback `on_preview_draw_cb`.
- **Integration role**: Defines runtime structure bound by `wallpaperpreview.c`.
- **Risks**:
  - Initial visible spinner requires explicit stack switch to show preview; failures can leave indefinite loading state.
- **Study notes**: UI intentionally mimics GNOME desktop shell context for better user confidence before apply.

## `sources/desktop/xdg-desktop-portal-gtk/src/xdg-desktop-portal-gtk.c`
- **Purpose**: Main daemon entrypoint; owns D-Bus name and initializes portal backend modules.
- **Important symbols/config**:
  - CLI options: `--verbose`, `--replace`, `--version`.
  - Bus name: `org.freedesktop.impl.portal.desktop.gtk`.
  - `on_bus_acquired()` sequentially initializes feature backends (`file_chooser`, `print`, `notification`, `wallpaper`, etc., via build flags).
  - `g_unsetenv("GTK_USE_PORTAL")` prevents backend recursion.
- **Dependencies**:
  - GTK init + GLib main loop.
  - GIO D-Bus ownership APIs.
  - Many internal backend modules.
- **Integration role**: Process coordinator; exports all enabled portal interfaces on session bus.
- **Risks**:
  - Backend init failures are logged but non-fatal, yielding partial functionality.
  - `printerr_handler()` uses `isatty(1)` (stdout) while printing to stderr; color detection may be wrong.
  - `outstanding_handles` hash table is created but not used in shown file.
- **Study notes**: This file is the composition root; build-time flags control exposed portal surface.

## `sources/desktop/xdg-desktop-portal-gtk/src/xdg-desktop-portal-gtk.gresource.xml`
- **Purpose**: Declares compiled GResource bundle for GTK UI/CSS assets.
- **Important symbols/config**:
  - Prefix: `/org/freedesktop/portal/desktop/gtk`.
  - Bundles app chooser, account, wallpaper dialog/preview UI and CSS.
- **Dependencies**: GLib resource compiler/build system.
- **Integration role**: Enables runtime `gtk_widget_class_set_template_from_resource()` and CSS loading by resource path.
- **Risks**:
  - Missing or misnamed entries break UI template loading at runtime.
- **Study notes**: Resource path strings in C code must exactly match this manifest.

