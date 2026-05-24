# Research: sources/desktop/plasma-workspace/wallpapers/image/plasma-apply-wallpaperimage.cpp

Source group: `group-013170-d9499277cd2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/wallpapers/image/CMakeLists.txt`
- **Purpose:** Build/install the wallpaper image tooling and package assets for Plasma (`org.kde.image` and slideshow wallpaper packages).
- **Important symbols/configuration:**
  - `TRANSLATION_DOMAIN="plasma_wallpaper_org.kde.image"` for i18n extraction/runtime domain alignment.
  - Builds `plasma-apply-wallpaperimage` from `plasma-apply-wallpaperimage.cpp`.
  - Installs `wallpaper.knsrc` and `wallpaper-mobile.knsrc` to `${KDE_INSTALL_KNSRCDIR}`.
  - `plasma_install_package(...)` installs `imagepackage` and `slideshowpackage`.
  - Additional install copies `imagepackage/contents/ui` into slideshow package data path.
- **Dependencies:** `Qt::Core`, `Qt::DBus`, `KF6::I18n`; CMake/KDE install macros and Plasma packaging macros.
- **Integration role:** Central build/integration entry for wallpaper image feature set plus subcomponents (`plugin`, `wallpaperfileitemactionplugin`).
- **Risks:** Dual install paths and manual directory copy can drift from package layout assumptions; typo/mismatch in translation domain naming between build/runtime tools can fragment localization.
- **Study notes:** Verify how `imagepackage` UI copied into slideshow package is consumed at runtime and whether this is transitional coupling or required architecture.

### `sources/desktop/plasma-workspace/wallpapers/image/Messages.sh`
- **Purpose:** Generate translation template (`.pot`) from JS/QML/CPP sources.
- **Important symbols/configuration:** Runs `$XGETTEXT` over `find` results and writes `plasma_wallpaper_org.kde.image.pot`.
- **Dependencies:** Translation tooling environment (`XGETTEXT`, `podir`) and shell utilities.
- **Integration role:** i18n extraction step used by KDE localization workflow.
- **Risks:** Backtick/word-splitting approach is fragile for paths with spaces; `find` expression has no grouping, which is common but easy to misread/modify incorrectly.
- **Study notes:** Compare with other KDE `Messages.sh` scripts for current best-practice quoting/`find` grouping style.

### `sources/desktop/plasma-workspace/wallpapers/image/plasma-apply-wallpaperimage.cpp`
- **Purpose:** CLI utility to set Plasma wallpaper (image file or wallpaper KPackage) across desktops via DBus script evaluation.
- **Important symbols/configuration:**
  - App metadata via `QCoreApplication`; i18n domain via `KLocalizedString`.
  - CLI argument: positional `imagefile`; option `--fill-mode/-f`.
  - Fill-mode map: `stretch=0`, `preserveAspectFit=1`, `preserveAspectCrop=2`, `pad=6`.
  - DBus target: `org.kde.plasmashell` `/PlasmaShell` `org.kde.PlasmaShell.evaluateScript`.
  - Generated JS sets `d.wallpaperPlugin='org.kde.image'` and writes `Image`/optional `FillMode` config.
- **Dependencies:** Qt Core/DBus/CLI classes, KF6 i18n, PlasmaShell DBus interface.
- **Integration role:** Execution endpoint used directly by user/scripts and indirectly by KNewStuff adoption commands in `.knsrc`.
- **Risks:**
  - Script-string construction is only partially sanitized (explicit single-quote check); still relies on manual JS string concatenation.
  - Accepts any existing file as “wallpaper” without image validation.
  - Applies globally to all desktops; no per-screen/per-activity targeting.
  - Depends on running Plasma session DBus availability.
- **Study notes:** Check Plasma-side expected `FillMode` enum source for long-term stability; consider safer escaping/URL handling (e.g., `QUrl::fromLocalFile`) if modifying.

### `sources/desktop/plasma-workspace/wallpapers/image/wallpaper-mobile.knsrc`
- **Purpose:** KNewStuff provider config for wallpaper downloads in mobile-oriented channel.
- **Important symbols/configuration:**
  - Localized `Name=*` entries for UI display.
  - `Categories=Plamo Wallpapers`.
  - `TargetDir=wallpapers`, `Uncompress=subdir-archive`.
  - `AdoptionCommand=plasma-apply-wallpaperimage %f`.
- **Dependencies:** KNewStuff engine and installed `plasma-apply-wallpaperimage` binary.
- **Integration role:** Connects downloadable wallpaper content to local install dir and post-install application command.
- **Risks:** Category string appears unusual (`Plamo Wallpapers`) and may affect content matching; adoption command assumes `%f` path is safe/compatible with CLI parser.
- **Study notes:** Cross-check category taxonomy against server-side KNS categories used for mobile wallpaper feeds.

### `sources/desktop/plasma-workspace/wallpapers/image/wallpaper.knsrc`
- **Purpose:** Main desktop KNewStuff provider config for wallpapers.
- **Important symbols/configuration:**
  - Same localized naming structure as mobile config.
  - Legacy resolution-based categories plus “other”.
  - Same target/uncompress settings and adoption command.
- **Dependencies:** KNewStuff backend metadata categories and `plasma-apply-wallpaperimage`.
- **Integration role:** Defines discoverability/filtering for wallpaper content and automates apply-on-adopt behavior.
- **Risks:** Resolution-specific category scheme may be legacy and could mismatch modern content tagging; behavior tied to CLI global-apply semantics.
- **Study notes:** Compare with current KDE Store category conventions and whether modern aspect-ratio/device tags supersede these categories.

