# Research: sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-013024-925742f2f987`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/freespacenotifier.po`
- **Purpose:** Serbian (ijekavian latin) localization for low-disk-space notifier UI and warnings.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` in `freespacenotifier.kcfg`; actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** Plasma notifier module (`module.cpp`), KConfigXT, QML/UI `.ui` settings form, Filelight/file manager integration.
- **Integration role:** User-facing strings for threshold configuration and runtime partition warnings (root/home/custom partition messaging).
- **Risks/study notes:** Many entries are `fuzzy` or empty (`msgstr ""`), plus old `PO-Revision-Date` vs new POT date; high risk of mixed old/new phrasing and untranslated UI.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units at login/logout).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL/file/readability), unit states in `unit.cpp` (`Running`, `Starting`, `Failed`), QML actions (`Add New`, `Login Script…`, `Logout Script…`).
- **Dependencies:** Systemd unit status/log retrieval, QML UI pages (`ui/main.qml`, `ui/entry.qml`), file permission checks.
- **Integration role:** Presents autostart inventory, allows adding/removing entries, controlling running systemd units, and showing logs.
- **Risks/study notes:** Significant untranslated/new strings; terminology drift from older autostart model to systemd-based model is visible.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM + color scheme editor/CLI tooling.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper` in `colorssettings.kcfg`; `plasma-apply-colorscheme` CLI options/messages; many editor UI labels for sets/effects/preview.
- **Dependencies:** KColorScheme editor components, QML KCM UI, KConfigXT, wallpaper-accent integration, file import/install workflow.
- **Integration role:** Controls scheme selection, accent behavior, import/install/remove, and editing advanced color/effect matrices.
- **Risks/study notes:** Very large surface area with many newer untranslated strings; potential inconsistency between KCM and editor terminology.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser KCM.
- **Important symbols/config:** Component chooser classes per app type (browser, email, terminal, pdf, archive, map, etc.); overlay actions like “Open All in %1”, “Force All to Open in %1”.
- **Dependencies:** MIME association logic, QML forms (`ui/main.qml`, `ComponentOverlay.qml`), application model.
- **Integration role:** Maps categories (Internet/Multimedia/Documents/Utilities/Map) to preferred handlers and MIME compatibility warnings.
- **Risks/study notes:** Mostly new untranslated strings; warnings about unsupported mimetypes need precise wording to avoid user confusion.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and cursor-theme apply tool.
- **Important symbols/config:** `cursorTheme`, `cursorSize` in `cursorthemesettings.kcfg`; launch feedback settings in `launchfeedbacksettings.kcfg`; CLI `plasma-apply-cursortheme`.
- **Dependencies:** Icon/cursor archive install path (`icons`), QML delegate + launch feedback dialog, theme size availability checks.
- **Integration role:** Theme install/remove/apply workflows and pointer launch animation preferences.
- **Risks/study notes:** Some text still references “icon theme archive” in cursor context; this can indicate upstream string reuse/confusion.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and CLI apply tool.
- **Important symbols/config:** `name` in `desktopthemesettings.kcfg`; theme install/remove/apply messages; filtering (`All/Light/Dark/Color scheme compatible`).
- **Dependencies:** Theme archive download/install pipeline, QML main page, `plasma-apply-desktoptheme`.
- **Integration role:** Manages Plasma style packages and session-time style switching.
- **Risks/study notes:** Mixed translation freshness; key operational errors (“installation failed”, remove failures) should be validated for clarity.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcm_fonts.po`
- **Purpose:** Localization for font settings KCM (font families + rendering).
- **Important symbols/config:** font roles in `fontssettings.kcfg` (general/fixed/small/toolbar/menu/title), `forceFontDPI` in `fontsaasettingsbase.kcfg`; subpixel/hinting enums in `kxftconfig.cpp`.
- **Dependencies:** X11-specific DPI forcing, QML-based guidance tooltips, anti-aliasing/subpixel/hinting stack.
- **Integration role:** Core typography configuration and rendering behavior hints/warnings.
- **Risks/study notes:** Large amount of new explanatory text untranslated; UX guidance around “Display” fonts and DPI conflict is important and currently weak in locale.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcm_icons.po`
- **Purpose:** Localization for icon-theme KCM.
- **Important symbols/config:** `Theme` key in `iconssettingsbase.kcfg`; install workflow messages (`Installing %1 theme…`, archive validation).
- **Dependencies:** Theme archive handling, QML main page actions (install/get new/remove), KNewStuff integration.
- **Integration role:** Select/install/remove icon themes with progress and error reporting.
- **Risks/study notes:** Modern strings partially untranslated; old toolbar-size related strings are obsolete and kept as historical entries.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, `defaultLightLookAndFeel`, `defaultDarkLookAndFeel`, `automaticLookAndFeel`, idle interval settings in `lookandfeelsettings.kcfg`.
- **Dependencies:** QML flows for static/day-night modes, theme snapshot creation, deletion dialog, selective apply options (layout/appearance components).
- **Integration role:** Orchestrates cross-KCM theming (colors, style, icons, cursors, fonts, splash, layout).
- **Risks/study notes:** Broad functional scope means translation quality directly affects high-impact destructive actions (layout reset warning).

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcm_nightlight.po`
- **Purpose:** Localization for Night Light / blue-light filter KCM.
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders (`%1 K`), transition status messages.
- **Dependencies:** QML UI (`DayNightView.qml`, `main.qml`) and time-cycle configuration.
- **Integration role:** User controls for circadian color temperature transitions.
- **Risks/study notes:** Many entries untranslated; old removed latitude/longitude strings suggest UI simplification from previous versions.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt style + GTK style bridge + icon/toolbar behavior).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label settings in `stylesettings.kcfg`; GTK page install/preview actions.
- **Dependencies:** Qt style plugin config dialogs, GTK theme archive validation/install, QML effect settings popup.
- **Integration role:** Central styling bridge across Qt widgets and GTK apps.
- **Risks/study notes:** New GNOME/GTK wording and action labels largely untranslated; could degrade cross-toolkit usability.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup helper CLI.
- **Important symbols/config:** App description and options to list startup modules / run specific module.
- **Dependencies:** Control module startup initialization pipeline.
- **Integration role:** Boot/session init component, mostly diagnostic/CLI-facing.
- **Risks/study notes:** Small file, old translation; low complexity but should still align terminology with current Plasma naming.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kfontinst.po`
- **Purpose:** Localization for full font-management stack (installer, viewer, printer, KCM, KIO slave, font backend).
- **Important symbols/config:** Install scope choice (personal/system), duplicate scan/remove flow, enable/disable/move/export groups, preview modes, backend error mapping.
- **Dependencies:** Multiple binaries (`Installer`, `Printer`, `Viewer`), `KCmFontInst`, `KioFonts`, Fontconfig wrappers, Unicode block/script metadata.
- **Integration role:** End-to-end font lifecycle management including privileged system operations.
- **Risks/study notes:** Very large and operationally sensitive; many modern punctuation/UI tweaks and some fuzzy entries. Error messages are critical and should be audited carefully.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO worker labels/errors.
- **Important symbols/config:** Root labels “Applications/Programs”; error “Unknown application folder”.
- **Dependencies:** KIO virtual filesystem integration.
- **Integration role:** Exposes app-menu hierarchy as browsable resource.
- **Risks/study notes:** Minimal file, old revision date; low maintenance cost.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO worker.
- **Important symbols/config:** “Desktop Folder” label.
- **Dependencies:** KIO virtual desktop-path exposure.
- **Integration role:** Provides canonical localized naming of desktop folder in virtual FS contexts.
- **Risks/study notes:** Tiny file; likely stable.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager core + QML applet pages + action editor dialogs.
- **Important symbols/config:** History behavior settings (`KeepClipboardContents`, sync/ignore selection, image handling), action popup behavior, command substitution placeholders (`%s`, `%0..%9`), QR code features.
- **Dependencies:** C++ config/dialog code, QML menu/editor/delegate pages, regex-based action engine.
- **Integration role:** Clipboard history UX, command-action automation, applet interactions.
- **Risks/study notes:** High churn (many new UX strings); mistranslation risk is high around selection-vs-clipboard semantics and destructive “clear history” actions.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/krdb.po`
- **Purpose:** Localization for `krdb` generated header text.
- **Important symbols/config:** File header template `# created by KDE Plasma, %1`.
- **Dependencies:** Color/systemsettings resource export paths (via associated UI catalogs).
- **Integration role:** Metadata text in generated resource database output.
- **Risks/study notes:** Very small; mostly static.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/krunner.po`
- **Purpose:** Localization for KRunner executable and QML command interface.
- **Important symbols/config:** CLI flags (clipboard query, background start, replace instance, plugin filtering/listing), UI texts for search/pin/configure/recent queries.
- **Dependencies:** KRunner plugin system, QML `RunCommand.qml`, CLI parser in `main.cpp`.
- **Integration role:** Launcher/search shell entry point and configurable results UI.
- **Risks/study notes:** Many newer entries untranslated; plugin-focused CLI help should remain precise for scripting users.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/ksmserver.po`
- **Purpose:** Localization for Plasma session manager startup/logout/runtime notifications.
- **Important symbols/config:** Startup error diagnostics (read/write access), logout cancellation, resource exhaustion notifications, session restore failure notices.
- **Dependencies:** XSMP session management, server resource tracking, notification subsystem.
- **Integration role:** Core session lifecycle and reliability messaging.
- **Risks/study notes:** Critical-path messages; some translator metadata fields empty and many new strings untranslated.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/libkicker.po`
- **Purpose:** Localization for launcher menu backend (`libkicker`) models/actions.
- **Important symbols/config:** Actions (“Add to Desktop”, “Pin to Task Manager”, “Edit Application…”), model categories (Favorites, Recent Files/Places/Apps, System actions), system entries (lock/logout/sleep/restart/shutdown).
- **Dependencies:** App model tree, recent usage model, runner model integration, task manager/system session hooks.
- **Integration role:** Text layer for Kickoff/Kicker-style launchers and context menus.
- **Risks/study notes:** Terminology around “Recent/Often Used” and system actions should be consistency-checked across plasmoids.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/libkworkspace.po`
- **Purpose:** Localization for workspace library session display strings (display manager/session listings).
- **Important symbols/config:** Formatting contexts for TTY/X login states and session/location tuples.
- **Dependencies:** `kdisplaymanager.cpp` session enumeration.
- **Integration role:** User/session labeling in login/session-switch contexts.
- **Risks/study notes:** Compact but context-sensitive; correctness depends on placeholder ordering and context comments.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock plasmoid settings and tooltip.
- **Important symbols/config:** Appearance config, toggles for seconds hand and time zone, tooltip format with time/date placeholders.
- **Dependencies:** QML config pages and main tooltip in clock applet.
- **Integration role:** User-visible clock customization text.
- **Risks/study notes:** Small file; one newer “General:” string untranslated.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global/app menu plasmoid.
- **Important symbols/config:** Search field strings, single-button/full-menu toggles, multi-screen menu behavior option.
- **Dependencies:** App menu model + QML config/delegate.
- **Integration role:** Controls display behavior of exported application menubars.
- **Risks/study notes:** Several core strings untranslated, including search affordances.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for calendar plasmoid settings.
- **Important symbols/config:** Calendar version mode, week number display, compact icon content mode (day-of-month vs week number).
- **Dependencies:** QML config pages.
- **Integration role:** Controls calendar widget visual/metadata behavior.
- **Risks/study notes:** Mostly legacy translations with some newer untranslated labels.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for clipboard plasmoid wrapper UI.
- **Important symbols/config:** Empty-state text, “Clear History”, “Configure Clipboard…”.
- **Dependencies:** QML main page; functionally tied to Klipper backend.
- **Integration role:** Lightweight panel applet surface for clipboard history operations.
- **Risks/study notes:** Small file; punctuation/style modernization (ellipsis) partly updated.

### FILE: `sources/desktop/plasma-workspace/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for device notifier plasmoid (mount/eject/remove/repair/check).
- **Important symbols/config:** Actions (`Mount`, `Mount and Open`, `Eject`, `Safely remove`, `Check for Errors`, `Try to Fix`), status/error messages (authorization, busy device, open files, filesystem repair).
- **Dependencies:** Storage access backend, permission/auth layers, QML device item and full representation pages.
- **Integration role:** Primary UX for removable media lifecycle and safety notifications.
- **Risks/study notes:** High operational impact; many new strings untranslated and context-heavy (“remove” vs “unmount”) requiring careful localization consistency.

