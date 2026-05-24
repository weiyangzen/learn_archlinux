# Research: sources/desktop/plasma-workspace/kcms/wallpaper/wallpapermodule.cpp

Source group: `group-012614-ad5a986c238e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/wallpaper/CMakeLists.txt`
- Purpose: Builds the Wallpaper KCM (`kcm_wallpaper`) as a QML-based KDE control module plugin.
- Important symbols/configuration: `TRANSLATION_DOMAIN="kcm_wallpaper"`, `kcmutils_add_qml_kcm(...)`, logging category `KCM_WALLPAPER_DEBUG`, generated header dependency `config-workspace.h`.
- Dependencies: Qt6 (`Quick`, `DBus`), KF6 (`I18n`, `KIO*`, `KCMUtilsQuick`, `Config*`, `Package`), Plasma libs (`Plasma`, `PlasmaQuick`, `Activities`), `PW::KWorkspace`.
- Integration role: Declares compile/link contract so the module can load in System Settings and interact with plasmashell over DBus.
- Risks: Build fragility if generated config header path changes; broad link set increases ABI coupling.
- Study notes: This file is the fastest way to see runtime surface area (DBus, activities, package loader, QML KCM).

### `sources/desktop/plasma-workspace/kcms/wallpaper/Messages.sh`
- Purpose: Extracts translatable strings into `kcm_wallpaper.pot`.
- Important symbols/configuration: `$XGETTEXT`, `find . -name "*.cpp" -o -name "*.qml"`, output `$podir/kcm_wallpaper.pot`.
- Dependencies: Translation tooling (`xgettext`) and KDE l10n env variables.
- Integration role: Feeds localization pipeline for both C++ and QML UI text.
- Risks: Shell expression may over/under-match if directory layout changes; depends on external env setup (`$XGETTEXT`, `$podir`).
- Study notes: Useful to confirm localization scope and that QML strings are intended for translation.

### `sources/desktop/plasma-workspace/kcms/wallpaper/kcm_wallpaper.json`
- Purpose: KPlugin metadata for discovery, naming, search keywords, category placement, and docs linkage.
- Important symbols/configuration: `KPlugin` block (`Name`, `Description`, `Icon`, `FormFactors:["desktop"]`), `X-DocPath`, `X-KDE-System-Settings-Parent-Category:"appearance"`, `X-KDE-Weight:10`, extensive localized `X-KDE-Keywords`.
- Dependencies: KDE plugin metadata loader and System Settings indexing/search.
- Integration role: Determines how/where the KCM appears and how users find it across locales.
- Risks: Large localized keyword surface can drift from feature set; metadata inconsistencies can affect discoverability.
- Study notes: Strings like “dynamic/live/animated wallpaper” indicate intended UX/search positioning beyond static images.

### `sources/desktop/plasma-workspace/kcms/wallpaper/wallpapermodule.cpp`
- Purpose: Core runtime logic of the Wallpaper KCM: load current containment wallpaper config, expose it to QML, apply changes via plasmashell DBus, and react to screen/activity/package changes.
- Important symbols/configuration:
  - Plugin entry: `K_PLUGIN_CLASS_WITH_JSON(WallpaperModule, "kcm_wallpaper.json")`.
  - DBus wiring: listens to `org.kde.PlasmaShell.wallpaperChanged`; calls `setWallpaper(...)`.
  - Config source: `plasma-org.kde.plasma.desktop-appletsrc` (`Containments/.../Wallpaper/...`).
  - Screen mapping: `OutputOrderWatcher` + `screenIdFromName`.
  - Dynamic plugin config: loads `Plasma/Wallpaper` package `config/main.xml` into `KConfigLoader` + `KConfigPropertyMap`.
  - Default handling: `DefaultWallpaper::defaultWallpaperPackage()`, special-case default checks for `Image`/`SlidePaths`.
  - Plugin catalog model: `WallpaperConfigModel` from installed wallpaper packages.
- Dependencies: Qt DBus/QML/screen APIs, KConfig stack, KPackage, PlasmaQuick config model, Activities consumer.
- Integration role: Bridge between System Settings UI and plasmashell runtime state; supports per-screen and all-screen apply behavior.
- Risks:
  - `qCFatal` on DBus connect failure can terminate KCM process.
  - Multiple `Q_ASSERT` assumptions (`screenId != -1`, non-empty containment id) may crash in edge/device-config states.
  - Possible lifecycle subtlety with reconnect/disconnect around config updates.
  - Duplicate include style for `defaultwallpaper.h` and BOM at file start suggest minor hygiene issues.
- Study notes: Trace flow from `load()`/`onScreenChanged()` to `setWallpaperPluginConfiguration()` to understand state model; `save()` shows authoritative apply path.

### `sources/desktop/plasma-workspace/kcms/wallpaper/wallpapermodule.h`
- Purpose: Public interface/state declaration for `WallpaperModule` and QML-exposed properties/signals.
- Important symbols/configuration:
  - QML properties: `configuration`, `currentWallpaper`, `allScreens`, `wallpaperPluginSource`, `wallpaperConfigModel`, `selectedScreen`, `screens`.
  - Overrides: `load()`, `save()`, `defaults()`.
  - Key slots: `onScreenChanged`, `onWallpaperChanged`, `setCurrentActivity`.
  - Core state: config loader/map, activity consumer, output watcher, selected screen, containment/activity IDs, all-screens flag.
- Dependencies: `KQuickConfigModule`, `KConfigPropertyMap`, `PlasmaQuick::ConfigModel`, `QScreen`, activities forward decl.
- Integration role: Defines the QML contract consumed by KCM UI and encapsulates persistence/apply workflow.
- Risks: Declares `loadConfiguration()` but implementation is not present in provided chunk (likely stale or elsewhere); raw pointer members (`KConfigLoader*`, model pointers) rely on QObject ownership discipline.
- Study notes: Property list is the best quick map of what the QML layer can read/write and react to.

