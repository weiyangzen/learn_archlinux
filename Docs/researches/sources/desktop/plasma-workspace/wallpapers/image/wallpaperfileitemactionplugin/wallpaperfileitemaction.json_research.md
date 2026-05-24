# Research: sources/desktop/plasma-workspace/wallpapers/image/wallpaperfileitemactionplugin/wallpaperfileitemaction.json

Source group: `group-013205-177f2ae7943b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/wallpapers/image/wallpaperfileitemactionplugin/CMakeLists.txt`
- **Purpose:** Builds and installs a KDE file-item-action plugin named `wallpaperfileitemaction` for KF6 file managers (e.g., Dolphin context menu path).
- **Important symbols/config:**
  - `kcoreaddons_add_plugin(...)` with `INSTALL_NAMESPACE "kf6/kfileitemaction"` registers it in KDE’s file item action plugin namespace.
  - `SOURCES wallpaperfileitemaction.cpp wallpaperfileitemaction.h` defines the implementation unit.
  - `target_link_libraries(... KF6::KIOWidgets KF6::I18n)` wires runtime APIs for file item action integration + i18n.
- **Dependencies:** KF6 CoreAddons plugin machinery, KIO widgets/plugin API, KDE I18n.
- **Integration role:** Entry point in build graph; if namespace/link deps are wrong, plugin won’t load/discover.
- **Risks:** ABI/API mismatch across KF6 versions; wrong install namespace silently breaks action visibility.
- **Study notes:** Verify plugin discovery paths in runtime environment and ensure JSON metadata is installed alongside the plugin target.

## `sources/desktop/plasma-workspace/wallpapers/image/wallpaperfileitemactionplugin/wallpaperfileitemaction.cpp`
- **Purpose:** Implements context-menu action “Set as Wallpaper” for a single selected image, with sub-actions for Desktop, Lockscreen, and Both.
- **Important symbols/config:**
  - `K_PLUGIN_CLASS_WITH_JSON(WallpaperFileItemAction, "wallpaperfileitemaction.json")` binds C++ plugin class to metadata.
  - `actions(...)` returns a `QMenu` action only when exactly one URL is selected.
  - `setAsDesktopBackground(const QString &file)` sends JS via DBus call `org.kde.PlasmaShell.evaluateScript`.
  - Desktop script sets:
    - `wallpaperPlugin = "org.kde.image"`
    - config group `["Wallpaper","org.kde.image","General"]`
    - key `Image = <file>`
  - `setAsLockscreenBackground(...)` writes `kscreenlockerrc` group path `Greeter/Wallpaper/org.kde.image/General`, keys `Image` and `PreviewImage`.
  - DBus async error path uses `QDBusPendingCallWatcher` and emits plugin `error(...)`.
- **Dependencies:** Qt Widgets/DBus classes, KDE plugin factory/i18n, KConfig (`KSharedConfig`, `KConfigGroup`), KIO file-item-action base class.
- **Integration role:** Runtime behavior layer connecting file manager context menu to PlasmaShell DBus scripting and lockscreen config persistence.
- **Risks:**
  - JS string interpolation with raw path may break on characters needing escaping in script context.
  - Desktop+lockscreen “Both” is non-transactional; one may succeed while the other fails.
  - Lockscreen config write checks `accessMode`, but `sync()` result is not validated.
  - Assumes PlasmaShell DBus interface availability; non-Plasma session or service failure yields runtime error.
- **Study notes:** Trace how `KAbstractFileItemActionPlugin::error()` is surfaced in host UI; confirm expected file URI format for `Image` in both Plasma desktop and lockscreen configs.

## `sources/desktop/plasma-workspace/wallpapers/image/wallpaperfileitemactionplugin/wallpaperfileitemaction.h`
- **Purpose:** Declares plugin class interface for KDE file item actions.
- **Important symbols/config:**
  - `class WallpaperFileItemAction : public KAbstractFileItemActionPlugin`
  - Override: `QList<QAction *> actions(...)`
  - Private slots: `setAsDesktopBackground`, `setAsLockscreenBackground`
  - `Q_OBJECT` required for signal/slot and plugin metaobject support.
- **Dependencies:** `KAbstractFileItemActionPlugin`, `KFileItemListProperties`, Qt QObject meta system.
- **Integration role:** Contract boundary between KDE plugin loader and implementation; defines callable action generation and slot handlers.
- **Risks:** Signature/API drift against base class would break override/dispatch at compile or runtime plugin load.
- **Study notes:** Confirm host calls `actions(...)` per selection update and ownership semantics of returned `QAction*`/menu action.

## `sources/desktop/plasma-workspace/wallpapers/image/wallpaperfileitemactionplugin/wallpaperfileitemaction.json`
- **Purpose:** Plugin metadata for discovery, localization, categorization, and MIME filtering of context action availability.
- **Important symbols/config:**
  - `KPlugin` block includes `Name`, `Description`, `Authors`, `Category`, `License`.
  - `MimeTypes` restrict actions to supported image formats (`avif`, `gif`, `heif`, `jpeg`, `png`, `svg`, `bmp`, `webp`, `tiff`, etc.).
  - Localized strings across many locales for user-facing menu text.
- **Dependencies:** KDE plugin metadata parser; host file manager uses MIME list for action applicability.
- **Integration role:** Discovery and UX-facing descriptor paired with `K_PLUGIN_CLASS_WITH_JSON` in C++; controls when/where menu appears.
- **Risks:**
  - Metadata license (`GPL`) differs from C++ source SPDX (`LGPL` variants), which may require project-level clarification.
  - MIME coverage determines user visibility; missing formats or incorrect MIME IDs cause action absence.
- **Study notes:** Validate metadata keys against current KF6 schema expectations and ensure translation catalog domain used in C++ matches deployment catalogs.

