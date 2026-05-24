# Research: sources/desktop/gnome-control-center/panels/background/gnome-background-panel.desktop.in

Source group: `group-010021-03af8389f611`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/background/background.gresource.xml`
- **Purpose:** Declares compiled GResource bundles for the background panel UI and symbolic icons.
- **Important config:** Two prefixes:
  - `/org/gnome/control-center/background` for `cc-background-chooser.ui`, `cc-background-panel.ui`, `cc-background-preview.ui`.
  - `/org/gnome/Settings` for `background-selected-symbolic.svg`, `slideshow-symbolic.svg`.
- **Dependencies/role:** Used by GTK template loading (`gtk_widget_class_set_template_from_resource`) and icon lookup.
- **Risks/study notes:** Resource path mismatch would break template/icon loading at runtime.

## `sources/desktop/gnome-control-center/panels/background/bg-recent-source.c`
- **Purpose:** Implements `BgRecentSource` (a `BgSource`) that tracks user-imported recent backgrounds in `~/.local/share/backgrounds`.
- **Important symbols/config:** `ATTRIBUTES`, `load_backgrounds()`, file monitor callback `on_file_changed_cb()`, async enumerate/query callbacks, public APIs `bg_recent_source_add_file()` and `bg_recent_source_remove_item()`.
- **Dependencies:** GIO async file APIs (`GFile`, `GFileMonitor`, enumerators), `CcBackgroundItem`, `GListStore`.
- **Integration role:** Feeds recent items list for chooser; handles import copy and delete flows.
- **Risks/study notes:**
  - `sort_func`/`file_sort_func` return `modified_b - modified_a` as `int` from `guint64` (overflow/ordering risk).
  - Delete event path does `g_hash_table_lookup()` then `remove_item()`; if lookup fails, `remove_item()` precondition may warn.
  - `source_uri` is set on item but never initialized (always `NULL`).

## `sources/desktop/gnome-control-center/panels/background/bg-recent-source.h`
- **Purpose:** Public type/API declaration for `BgRecentSource`.
- **Important symbols:** `BG_TYPE_RECENT_SOURCE`, constructor, add/remove APIs.
- **Dependencies:** `BgSource`, `CcBackgroundItem`.
- **Integration role:** Consumed by chooser for recent backgrounds and removal actions.
- **Risks/study notes:** Thin header; behavior entirely in `.c`.

## `sources/desktop/gnome-control-center/panels/background/bg-source.c`
- **Purpose:** Abstract base source object providing a `GListStore` of `CcBackgroundItem`.
- **Important symbols:** `BgSourcePrivate`, readable `liststore` property, `bg_source_get_liststore()`.
- **Dependencies:** GLib object system, `GListStore`, `CcBackgroundItem`.
- **Integration role:** Common model layer used by both recent and wallpapers sources.
- **Risks/study notes:** Minimal; lifecycle handled via `dispose`.

## `sources/desktop/gnome-control-center/panels/background/bg-source.h`
- **Purpose:** Declares derivable `BgSource` base class and liststore getter.
- **Important symbols:** `G_DECLARE_DERIVABLE_TYPE`, `bg_source_get_liststore`.
- **Dependencies:** GTK/GLib, gnome-desktop thumbnail header included (likely broader panel include habit).
- **Integration role:** Base type contract for chooser model bindings.
- **Risks/study notes:** No virtual methods yet; extension point is mostly data container.

## `sources/desktop/gnome-control-center/panels/background/bg-wallpapers-source.c`
- **Purpose:** Implements `BgWallpapersSource` that loads system/user wallpaper definitions from XML via `CcBackgroundXml`.
- **Important symbols:** `self->xml`, `load_default_bg()`, async list load callback, `"added"` signal handler `item_added()`.
- **Dependencies:** `CcBackgroundXml`, `CcBackgroundItem`, `GListStore`.
- **Integration role:** Supplies curated wallpaper catalog to chooser; prioritizes “Default Background”.
- **Risks/study notes:** Name-based special case `"Default Background"` is string-literal fragile/localization-sensitive.

## `sources/desktop/gnome-control-center/panels/background/bg-wallpapers-source.h`
- **Purpose:** Public type/API for wallpapers source.
- **Important symbols:** `BG_TYPE_WALLPAPERS_SOURCE`, constructor.
- **Dependencies:** `BgSource`.
- **Integration role:** Instantiated by chooser.
- **Risks/study notes:** No extra API beyond creation.

## `sources/desktop/gnome-control-center/panels/background/cc-background-chooser.blp`
- **Purpose:** Blueprint template for chooser UI with two flowboxes: recent and main wallpapers.
- **Important config:** `recent_box` + `recent_flowbox`, `flowbox`, single-selection, `child-activated` callback binding.
- **Dependencies:** GTK 4 Blueprint.
- **Integration role:** Compiles to `.ui` consumed by `CcBackgroundChooser`.
- **Risks/study notes:** Layout caps `max-children-per-line: 8`; behavior depends on CSS classes (`background-flowbox`).

## `sources/desktop/gnome-control-center/panels/background/cc-background-chooser.c`
- **Purpose:** Main selection widget handling wallpaper grids, thumbnail rendering, add-picture dialog, recent deletion with undo toast.
- **Important symbols/config:** `BACKGROUND_CHOSEN` signal, `toast-overlay` property, `create_widget_func()`, `on_delete_background_clicked_cb()`, `cc_background_chooser_select_file()`, active-item syncing.
- **Dependencies:** GTK4/Adwaita, `BgRecentSource`, `BgWallpapersSource`, `CcBackgroundPaintable`, `GnomeDesktopThumbnailFactory`.
- **Integration role:** Central UI component embedded in panel; emits selected `CcBackgroundItem` for settings application.
- **Risks/study notes:**
  - Undo model hides widgets first, defers actual filesystem delete via toast dismissal; state consistency depends on toast lifecycle.
  - Uses object data (`"item"`, `"background-chooser"`) heavily; fragile if reused incorrectly.
  - Assumes exactly one selected child on activation (`g_assert`).

## `sources/desktop/gnome-control-center/panels/background/cc-background-chooser.h`
- **Purpose:** Public API for chooser widget.
- **Important symbols:** constructor type macro, `select_file`, `set_active_item`.
- **Dependencies:** GTK, `CcBackgroundItem`.
- **Integration role:** Called by panel callbacks.
- **Risks/study notes:** Signal definition (`background-chosen`) is only in `.c`.

## `sources/desktop/gnome-control-center/panels/background/cc-background-item.c`
- **Purpose:** Core background model object (URI(s), colors, style/shading, metadata, thumbnail generation/cache, equality logic).
- **Important symbols/config:** many GObject properties (`uri`, `uri-dark`, `placement`, `shading`, `modified`, etc.), async thumbnail APIs, custom single-worker queue (`run_in_thread`), `cc_background_item_compare`.
- **Dependencies:** GIO/GTK/GdkPixbuf, `gnome-bg`, gsettings enums.
- **Integration role:** Shared data model across XML loader, sources, chooser, preview, panel settings write-back.
- **Risks/study notes:**
  - Global worker thread/queue is custom; no explicit thread join path shown.
  - `cc_background_item_copy()` does not copy some fields (`uri_dark`, `modified`, cached thumbnails).
  - URI validation only checks presence of `"://"`; permissive.
  - MIME handling accepts `application/xml` but comment says XML not fully handled.

## `sources/desktop/gnome-control-center/panels/background/cc-background-item.h`
- **Purpose:** Public type, flags enum, getters, async thumbnail API, compare/dump helpers.
- **Important symbols:** `CcBackgroundItemFlags`, `CC_BACKGROUND_ITEM_HAS_ALL`, public API surface.
- **Dependencies:** gdesktop enums, gnome-bg, gnome-desktop thumbnails.
- **Integration role:** Primary contract for background item operations.
- **Risks/study notes:** `CC_BACKGROUND_ITEM_HAS_ALL` macro appears incorrect (`&` instead of `|`, and references `CC_BACKGROUND_ITEM_HAS_FNAME` which is not defined here).

## `sources/desktop/gnome-control-center/panels/background/cc-background-paintable.c`
- **Purpose:** `GdkPaintable` implementation that asynchronously loads background thumbnails (light/dark) and paints split preview when both exist.
- **Important symbols:** properties (`thumbnail-factory`, `item`, size, `paint-flags`, `text-direction`), `update_cache()`, `snapshot()` split logic.
- **Dependencies:** GTK/GDK paintable interfaces, `CcBackgroundItem` async thumbnail API.
- **Integration role:** Rendering bridge for chooser tiles and preview widget.
- **Risks/study notes:**
  - Correctness depends on root availability for scale factor; handled via `notify::root` workaround.
  - Cancellable replaced on cache update; prior requests cancelled aggressively (expected).

## `sources/desktop/gnome-control-center/panels/background/cc-background-paintable.h`
- **Purpose:** Declares paintable type and paint flags (light/dark).
- **Important symbols:** `CcBackgroundPaintFlags`, `CC_BACKGROUND_PAINT_LIGHT_DARK`, constructor.
- **Dependencies:** GTK, gnome-desktop thumbnail factory, item/source headers.
- **Integration role:** Used by chooser/preview to render background thumbnails.
- **Risks/study notes:** API is constructor-only; no incremental update API beyond properties.

## `sources/desktop/gnome-control-center/panels/background/cc-background-panel.blp`
- **Purpose:** Blueprint template for full Appearance panel UI (style toggles, accent colors, background chooser, toast overlay).
- **Important config:** color scheme toggle buttons, `accent_box`, add-picture button, `CcBackgroundChooser` with `toast-overlay` and `background-chosen` callback binding.
- **Dependencies:** GTK4 + libadwaita Blueprint.
- **Integration role:** Defines panel structure bound by `CcBackgroundPanel`.
- **Risks/study notes:** Accessibility roles set for groups/buttons; behavior relies on callback wiring in `.c`.

## `sources/desktop/gnome-control-center/panels/background/cc-background-panel.c`
- **Purpose:** Panel controller applying wallpaper/style/accent settings via GSettings and coordinating previews/chooser.
- **Important symbols/config:** GSettings schemas/keys (`org.gnome.desktop.background`, `org.gnome.desktop.interface`, etc.), `set_background()`, `reload_current_bg()`, color/accent toggle handlers, optional Shell `ScreenTransition` D-Bus call.
- **Dependencies:** GSettings, GDBus proxy to `org.gnome.Shell`, chooser/preview/item/resources.
- **Integration role:** Top-level logic for user-visible appearance changes and persistence.
- **Risks/study notes:**
  - Uses delayed settings then explicit `g_settings_apply`; race sensitivity if external writers change keys simultaneously.
  - `reset_settings_if_defaults()` has distro-default workaround logic; subtle behavior around default URI is intentional but non-obvious.
  - Screen transition is best-effort; proxy failures logged but non-fatal.

## `sources/desktop/gnome-control-center/panels/background/cc-background-panel.h`
- **Purpose:** Public panel type declaration.
- **Important symbols:** `CC_TYPE_BACKGROUND_PANEL`.
- **Dependencies:** `CcPanel` base.
- **Integration role:** Panel registration glue.
- **Risks/study notes:** No extra API.

## `sources/desktop/gnome-control-center/panels/background/cc-background-preview.blp`
- **Purpose:** Blueprint for compact preview widget showing wallpaper plus layered “window” mock overlays.
- **Important config:** `Picture` child + `dark_window` and `light_dark_window` bins with style classes.
- **Dependencies:** GTK/Adwaita Blueprint.
- **Integration role:** Used twice in panel (default + dark style toggle previews).
- **Risks/study notes:** Visual fidelity depends on CSS classes (`window`, `background`, `front/back`, `light/dark`).

## `sources/desktop/gnome-control-center/panels/background/cc-background-preview.c`
- **Purpose:** Preview widget implementation: size/allocate custom layout, dark/light styling, binds item to paintable thumbnail.
- **Important symbols:** properties `is-dark` and `item`, `cc_background_preview_set_item()`, custom `measure/size_allocate`.
- **Dependencies:** GTK widget subclassing, `CcBackgroundPaintable`, thumbnail factory.
- **Integration role:** Reflects current selected/configured background in panel style row.
- **Risks/study notes:** Requires non-null `CcBackgroundItem` in setter; callers must provide valid item before render.

## `sources/desktop/gnome-control-center/panels/background/cc-background-preview.h`
- **Purpose:** Public preview type and item accessor/mutator.
- **Important symbols:** `cc_background_preview_get_item`, `cc_background_preview_set_item`.
- **Dependencies:** GTK, `CcBackgroundItem`.
- **Integration role:** Consumed by panel controller.
- **Risks/study notes:** Minimal.

## `sources/desktop/gnome-control-center/panels/background/cc-background-xml.c`
- **Purpose:** Parses/saves GNOME wallpaper XML definitions; loads lists from user/system directories; emits items incrementally via `"added"`.
- **Important symbols/config:** `cc_background_xml_load_xml_internal()`, async loader (`cc_background_xml_load_list_async`), directory monitors, dedupe hash `wp_hash`, save API `cc_background_xml_save()`.
- **Dependencies:** libxml2, GIO file APIs/monitors, `CcBackgroundItem`, gdesktop enum helpers.
- **Integration role:** Backend for `BgWallpapersSource`; also utility for single XML item load/save.
- **Risks/study notes:**
  - Legacy parsing style; unknown tags only logged.
  - Dedupe key is composite string (`xml-uri#name#uri`), could collide on unusual input.
  - XML parsing uses `xmlParseFile` without explicit hardened parser flags in this file.

## `sources/desktop/gnome-control-center/panels/background/cc-background-xml.h`
- **Purpose:** Public XML loader/saver API.
- **Important symbols:** new/load/load-list-async/get-item/save functions.
- **Dependencies:** GIO/GTK; relies on `CcBackgroundItem` type in signatures.
- **Integration role:** Imported by wallpapers source and any XML utility paths.
- **Risks/study notes:** Header uses `CcBackgroundItem*` but does not include its header directly (depends on include order elsewhere).

## `sources/desktop/gnome-control-center/panels/background/gnome-background-panel.desktop.in`
- **Purpose:** Desktop entry metadata for launching this panel (`gnome-control-center background`) under “Appearance”.
- **Important config:** Name/Comment/Icon/Keywords, `OnlyShowIn=GNOME`, `NoDisplay=true`.
- **Dependencies:** i18n merge in build.
- **Integration role:** Search/indexability and shell integration for Settings panel entry.
- **Risks/study notes:** Keyword quality directly impacts discoverability.

## `sources/desktop/gnome-control-center/panels/background/meson.build`
- **Purpose:** Build recipe for the background panel module.
- **Important config:** desktop file i18n merge, installs `noise-texture-light.png`, generates enums (`cc-background-enum-types`, `gdesktop-enums-types`), compiles blueprint UI and GResources, static library target, dependencies list, `-DGNOME_DESKTOP_USE_UNSTABLE_API`.
- **Dependencies:** GTK/Adwaita stack, gdk-pixbuf, gnome-bg, libxml2, cairo-gobject, blueprint-compiler.
- **Integration role:** Wires source files/assets into control-center panel build and installation.
- **Risks/study notes:** Relies on external header path from `gsettings_desktop_dep`; toolchain/path drift could break enum generation.

## `sources/desktop/gnome-control-center/panels/background/noise-texture-light.png`
- **Purpose:** Binary PNG asset (light noise texture), installed to `pixmaps`.
- **Important config:** Referenced as packaged data, not code.
- **Dependencies/integration role:** Visual asset for panel theming/background styling.
- **Risks/study notes:** No source metadata beyond embedded PNG chunks; edits should preserve format/compression expectations.

