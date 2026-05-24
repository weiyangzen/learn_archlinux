# Research: sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.analogclock.po

Source group: `group-013018-6212d1be7516`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/sr/freespacenotifier.po`
- **Purpose:** Serbian localization for Plasma low-disk-space notifier UI, settings labels, and warning notifications.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `freespacenotifier.kcfg`); actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** Tied to `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and `.ui` forms.
- **Integration role:** Provides translated runtime strings for warning logic and settings module.
- **Risks:** Many `fuzzy`/empty translations and old `PO-Revision-Date` (2014) vs recent POT date indicate drift and possible mixed-language UI.

## `sources/desktop/plasma-workspace/po/sr/kcm_autostart.po`
- **Purpose:** Serbian translations for Autostart KCM (apps/scripts/systemd unit status and controls).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; unit states in `unit.cpp` (`Running`, `Starting`, `Failed`); UI flows in `ui/main.qml` and `ui/entry.qml` for add/remove/start/stop/logs.
- **Dependencies:** QML frontend + backend model/unit handling + systemd/journal interactions (implied by status/log strings).
- **Integration role:** Localizes autostart management UX across applications/login/logout scripts.
- **Risks:** Significant untranslated/fuzzy content; terminology changed (“path”→“url”); old revision (2017) suggests stale localization.

## `sources/desktop/plasma-workspace/po/sr/kcm_colors.po`
- **Purpose:** Localization for color-scheme KCM, color-scheme editor, and CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; editor sections (Options/Colors/Disabled); `plasma-apply-colorscheme` messages.
- **Dependencies:** C++ KCM/editor code, many `.ui` preview widgets, QML pages, and KConfig entries.
- **Integration role:** User-facing translation for scheme install/edit/apply workflow and accent-color behavior.
- **Risks:** Very large surface area with many new untranslated strings; old Serbian revision date vs 2026 POT increases mismatch risk.

## `sources/desktop/plasma-workspace/po/sr/kcm_componentchooser.po`
- **Purpose:** Serbian strings for default-application chooser (browser, mail, calendar, file manager, etc.).
- **Important symbols/config:** Component selectors (`componentchooser*.cpp`), MIME compatibility warnings/details in `ui/ComponentOverlay.qml`, category UI in `ui/main.qml`.
- **Dependencies:** MIME association model + QML chooser UI.
- **Integration role:** Localizes system default-app selection and forced MIME reassignment prompts.
- **Risks:** Many empty translations; nuanced MIME warnings may be unclear if untranslated.

## `sources/desktop/plasma-workspace/po/sr/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and cursor-theme CLI apply tool.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeout settings (`launchfeedbacksettings.kcfg`); install/remove constraints; restart-required notices.
- **Dependencies:** Theme archive install logic, QML management UI, `plasma-apply-cursortheme`.
- **Integration role:** Translates pointer theme management plus launch-feedback subdialog labels.
- **Risks:** Terminology inconsistency (“icon theme archive” text inside cursor module), fuzzy entries, and aging translation base.

## `sources/desktop/plasma-workspace/po/sr/kcm_desktoptheme.po`
- **Purpose:** Serbian localization for Plasma Style (desktop theme) KCM and apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name`; filters (all/light/dark/color-scheme-compatible); install/get/edit/remove flows.
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, QML listing and file picker.
- **Integration role:** Localized theme installation, selection, deletion restrictions, and command-line feedback.
- **Risks:** Partial translation coverage and fuzzy entries can leave mixed Serbian/English in critical theme-management dialogs.

## `sources/desktop/plasma-workspace/po/sr/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font families, AA, hinting, subpixel rendering, DPI).
- **Important symbols/config:** `forceFontDPI` (explicitly “on X11”), font role keys in `fontssettings.kcfg`, AA range exclusion, hinting/subpixel option labels.
- **Dependencies:** `kxftconfig.cpp` option enums + QML UI logic/tooltips.
- **Integration role:** Translates advanced rendering guidance and user warnings around scaling/DPI/display fonts.
- **Risks:** Technical tooltip text is extensive; untranslated content may reduce usability for non-English users.

## `sources/desktop/plasma-workspace/po/sr/kcm_icons.po`
- **Purpose:** Serbian translations for icon-theme KCM.
- **Important symbols/config:** `Theme` config key (`iconssettingsbase.kcfg`), archive install messages, delete constraints, file picker filters.
- **Dependencies:** `main.cpp` install workflow + QML theme management page.
- **Integration role:** Localized icon-theme install/get/remove operations.
- **Risks:** Some strings translated, many newer ones not; potential inconsistency in critical error/success flows.

## `sources/desktop/plasma-workspace/po/sr/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic day/night switching, idle interval settings.
- **Dependencies:** KConfig entries, `tool/lnftool.cpp`, QML pages for theme selection, deletion, snapshot/save-current-theme, day/night cycle.
- **Integration role:** Translates high-level workspace appearance orchestration and selective apply options (layout vs appearance pieces).
- **Risks:** Many newly added settings (auto mode, snapshot flow) are untranslated; increased chance of user confusion in complex apply options.

## `sources/desktop/plasma-workspace/po/sr/kcm_nightlight.po`
- **Purpose:** Serbian localization for Night Light KCM.
- **Important symbols/config:** Switching modes (always off/on/sunrise-sunset), day/night temperature sliders (`%1 K`), transition status texts.
- **Dependencies:** QML (`DayNightView.qml`, `main.qml`) tied to night color backend.
- **Integration role:** Localizes blue-light filter behavior controls and explanatory status text.
- **Risks:** Newer strings appear untranslated while old deprecated strings remain commented, suggesting migration lag.

## `sources/desktop/plasma-workspace/po/sr/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt/KDE style + GTK style bridge + toolbar/icon behavior).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label style keys in `stylesettings.kcfg`.
- **Dependencies:** C++ style apply/config dialogs + QML pages (`GtkStylePage.qml`, `EffectSettingsPopup.qml`).
- **Integration role:** Translates style selection, style-specific config, and GTK theme import/install.
- **Risks:** Mixed modernization state (ellipsis updates, renamed labels); some key new labels untranslated/fuzzy.

## `sources/desktop/plasma-workspace/po/sr/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initialization utility.
- **Important symbols/config:** CLI/help strings: list startup modules, run specific module.
- **Dependencies:** `main.cpp` CLI interface.
- **Integration role:** Minimal runtime translation for startup initialization tooling.
- **Risks:** Very old revision (2007); low string volume but likely unattended.

## `sources/desktop/plasma-workspace/po/sr/kfontinst.po`
- **Purpose:** Large Serbian localization for font installer/manager/viewer/printer and KIO font backend.
- **Important symbols/config:** Personal vs system install choice; duplicate scan; enable/disable/move/delete workflows; backend error mapping; Unicode block/script naming.
- **Dependencies:** Multiple apps (`Installer`, `Printer`, `Viewer`), KCM (`KCmFontInst`), KIO slave (`KioFonts`), shared libs (`FcEngine`, `KfiConstants`), viewpart UI.
- **Integration role:** Full translation layer for font lifecycle management and diagnostic messaging.
- **Risks:** Huge domain surface increases terminology drift risk; some modernized strings untranslated/fuzzy despite strong legacy coverage.

## `sources/desktop/plasma-workspace/po/sr/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual directory.
- **Important symbols/config:** Labels “Applications/Programs” and unknown folder error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Presents localized names/errors in file managers/browsers using this KIO protocol.
- **Risks:** Old (2009) and tiny catalog; likely stable but may miss newer strings.

## `sources/desktop/plasma-workspace/po/sr/kio_desktop.po`
- **Purpose:** Localization for desktop-folder KIO handler.
- **Important symbols/config:** “Desktop Folder” label.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Provides localized virtual-folder naming.
- **Risks:** Minimal surface; low functional risk.

## `sources/desktop/plasma-workspace/po/sr/klipper.po`
- **Purpose:** Serbian localization for Klipper clipboard manager (history, actions, QR, editing, config).
- **Important symbols/config:** `klipper.kcfg` options for history size, sync selection/clipboard, image/text history policy, action popup timing, MIME actions.
- **Dependencies:** C++ config/action editors + QML applet pages (`ClipboardMenu`, `BarcodePage`, delegates, edit page).
- **Integration role:** Localizes both desktop applet UX and advanced rule-based action system.
- **Risks:** Many new explanatory/tooltips untranslated; this module is behavior-heavy, so incomplete localization impacts feature discoverability.

## `sources/desktop/plasma-workspace/po/sr/krdb.po`
- **Purpose:** Localization for `krdb` generated-resource header string.
- **Important symbols/config:** Template header line indicating KDE Plasma-generated file.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Minor localized metadata in generated config/resources.
- **Risks:** Extremely small catalog; negligible.

## `sources/desktop/plasma-workspace/po/sr/krunner.po`
- **Purpose:** Serbian localization for KRunner interface and CLI flags.
- **Important symbols/config:** CLI switches (`--clipboard`, background start, replace instance, plugin filtering/listing); QML actions (configure, pin/keep open, recent queries).
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** Localizes command runner UX and command-line discoverability.
- **Risks:** Many modern strings empty; degraded non-English usability for newer KRunner features.

## `sources/desktop/plasma-workspace/po/sr/ksmserver.po`
- **Purpose:** Localization for Plasma session manager startup/logout/resource warnings.
- **Important symbols/config:** Install/access error messages, session exit status, XSMP description, resource exhaustion notifications.
- **Dependencies:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Integration role:** User-facing diagnostics for session startup, logout, and session restore limits.
- **Risks:** Some translator metadata empty; partial modern strings may leave critical error notifications untranslated.

## `sources/desktop/plasma-workspace/po/sr/libkicker.po`
- **Purpose:** Serbian strings for launcher/menu backend models (favorites, recent files/apps, system actions).
- **Important symbols/config:** Action list entries (pin/add/edit/uninstall), root categories (`Favorites`, `Recent Files`, `Power / Session`), system actions (`Lock`, `Restart`, `Shut Down`).
- **Dependencies:** `actionlist.cpp`, models (`rootmodel.cpp`, `recentusagemodel.cpp`, `appsmodel.cpp`, etc.).
- **Integration role:** Localizes Kickoff/Kicker navigation and context actions.
- **Risks:** Mixed translation freshness; terminology changes from “documents” to “files/places” can produce inconsistent UX.

## `sources/desktop/plasma-workspace/po/sr/libkworkspace.po`
- **Purpose:** Localization for display/session description formatting in workspace library.
- **Important symbols/config:** Session location/status patterns (`TTY login`, `Unused`, `X login on %1`, `%1 (%2)`).
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Human-readable session listings for display/session management consumers.
- **Risks:** Small catalog; minor risk aside from fuzzy markers.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Serbian localization for analog clock applet config/tooltips.
- **Important symbols/config:** Appearance page, toggles for seconds hand and time zone, tooltip with current time/date.
- **Dependencies:** QML config and main files.
- **Integration role:** Localizes applet settings and live tooltip text.
- **Risks:** Limited but old translation base; some new labels empty.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for appmenu applet (global menu/search behavior).
- **Important symbols/config:** Search labels, single-button mode, full menu mode, cross-screen menu visibility option.
- **Dependencies:** `appmenumodel.cpp` + QML config/delegate.
- **Integration role:** Translates menu applet behavior settings and interaction prompts.
- **Risks:** Partial untranslated strings may impact discoverability of search and multi-screen behavior.

## `sources/desktop/plasma-workspace/po/sr/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Serbian localization for calendar applet configuration.
- **Important symbols/config:** Calendar version mode, week numbers, compact icon content (day-of-month vs week number).
- **Dependencies:** QML config pages.
- **Integration role:** Localizes calendar display preferences in panel/widget.
- **Risks:** Sparse but partially fuzzy translations; potential inconsistency in option naming.

