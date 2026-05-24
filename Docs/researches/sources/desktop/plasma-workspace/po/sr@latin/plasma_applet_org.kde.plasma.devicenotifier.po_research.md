# Research: sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-013026-b0539040e5e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/sr@latin/freespacenotifier.po`
- **Purpose:** Serbian (Latin) localization for low-disk-space notifier UI and warnings.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` in `freespacenotifier.kcfg`; actions like “Open in Filelight/File Manager”, “Configure Warning…”.
- **Dependencies:** Strings map to `freespacenotifier.cpp`, `module.cpp`, prefs `.ui`, and `.kcfg`.
- **Integration role:** Localizes runtime notifications for root/home/partition free-space thresholds in Plasma workspace.
- **Risks:** Multiple `fuzzy`/empty `msgstr`; changed wording (MiB + percentage logic) can drift from current behavior.
- **Study notes:** Validate placeholder ordering `%1/%2/%3` and punctuation updates (ellipsis).

### `sources/desktop/plasma-workspace/po/sr@latin/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd unit control).
- **Important symbols/config:** Path/URL validation errors; unit state labels (`Running`, `Starting`, `Failed`); add flows for app/login/logout scripts.
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`.
- **Integration role:** Drives translated UI for creating/managing session autostart entries and viewing logs.
- **Risks:** Many untranslated/new strings; fuzzy legacy translations may mismatch “url” vs “path” semantics.
- **Study notes:** Check accessibility context strings and systemd status terminology consistency.

### `sources/desktop/plasma-workspace/po/sr@latin/kcm_colors.po`
- **Purpose:** Localization for Color Scheme KCM, color editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`; install/download/import messages; extensive preview labels/tooltips.
- **Dependencies:** `colors.cpp`, `colorssettings.kcfg`, editor C++/UI files, QML, CLI tool source.
- **Integration role:** Covers both GUI theme editing and command-line application of schemes/accent colors.
- **Risks:** Very large surface with many fuzzy/untranslated entries; high chance of placeholder/terminology inconsistencies.
- **Study notes:** Prioritize critical user paths: install/remove/edit/apply + accent-color modes.

### `sources/desktop/plasma-workspace/po/sr@latin/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser across categories (browser, mail, PDF, terminal, etc.).
- **Important symbols/config:** Per-component prompts (“Select default …”), MIME support warnings, override actions (“Open All in %1”, “Force All…”).
- **Dependencies:** component chooser C++ files + QML (`main.qml`, `ComponentOverlay.qml`).
- **Integration role:** Translates settings UX for system-wide preferred apps and MIME compatibility prompts.
- **Risks:** Newly added categories and overlay messaging mostly untranslated.
- **Study notes:** Verify MIME-related phrasing clarity and category naming consistency.

### `sources/desktop/plasma-workspace/po/sr@latin/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme management + launch-feedback dialog + apply CLI.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeout; install/overwrite/remove theme flows.
- **Dependencies:** `kcmcursortheme.cpp`, `cursorthemesettings.kcfg`, `launchfeedbacksettings.kcfg`, QML, `plasma-apply-cursortheme.cpp`.
- **Integration role:** Localizes both KCM and session-level CLI pointer theme changes.
- **Risks:** Some strings still mention “icon theme archive”; untranslated runtime notices.
- **Study notes:** Audit technical wording around restart requirement and size fallback.

### `sources/desktop/plasma-workspace/po/sr@latin/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM + apply CLI.
- **Important symbols/config:** Current theme name setting; install/remove error reporting; filters (`All/Light/Dark/Color scheme compatible`).
- **Dependencies:** `desktopthemesettings.kcfg`, `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, QML.
- **Integration role:** Translates theme lifecycle: browse/install/edit/remove/apply.
- **Risks:** Fuzzy strings around “theme” vs “style”; old translation revision vs new POT content.
- **Study notes:** Confirm tooltip constraints for deleting active/system-installed themes.

### `sources/desktop/plasma-workspace/po/sr@latin/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font families, AA, hinting, subpixel, DPI).
- **Important symbols/config:** `forceFontDPI` (X11), font role keys (`General`, `Fixed`, `Menu`, `Window title`), rendering modes (`RGB/BGR`, hinting levels).
- **Dependencies:** `fontssettings.kcfg`, `fontsaasettingsbase.kcfg`, `kxftconfig.cpp`, QML.
- **Integration role:** User-facing controls for text rendering quality and typography defaults.
- **Risks:** Technical warnings/tooltips long and mostly untranslated; high usability impact if unclear.
- **Study notes:** Recheck small-font and display-font warnings for correctness and tone.

### `sources/desktop/plasma-workspace/po/sr@latin/kcm_icons.po`
- **Purpose:** Localization for Icon Theme KCM and theme installation flow.
- **Important symbols/config:** current icon theme key; download/archive validation/install statuses; remove restrictions.
- **Dependencies:** `iconssettingsbase.kcfg`, `main.cpp`, `ui/main.qml`.
- **Integration role:** Translates icon theme selection, acquisition (“Get New…”), and file import UX.
- **Risks:** Some core success/error strings untranslated; fuzzy strings in installation progress.
- **Study notes:** Verify consistent ellipsis and action naming across KCMs.

### `sources/desktop/plasma-workspace/po/sr@latin/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool` CLI.
- **Important symbols/config:** `lookAndFeelPackage`, dark/light alternates, automatic switching by time/idle; snapshot/save-current-theme UI.
- **Dependencies:** `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, multiple QML components.
- **Integration role:** Central orchestrator for applying bundled appearance/layout settings.
- **Risks:** Many new strings untranslated; high-impact warnings about desktop layout replacement.
- **Study notes:** Ensure destructive-action confirmations are explicit and consistent.

### `sources/desktop/plasma-workspace/po/sr@latin/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue light filter) settings.
- **Important symbols/config:** mode selector (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders, transition timing text.
- **Dependencies:** `ui/main.qml`, `ui/DayNightView.qml`.
- **Integration role:** Provides translated controls for circadian color temperature behavior.
- **Risks:** Limited coverage and older revision; key guidance strings currently empty.
- **Study notes:** Validate Kelvin formatting and day/night phrasing semantics.

### `sources/desktop/plasma-workspace/po/sr@latin/kcm_style.po`
- **Purpose:** Localization for application widget style KCM (Qt style, GTK style bridge, toolbar/icon display options).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes; GTK theme install/preview.
- **Dependencies:** `kcmstyle.cpp`, `stylesettings.kcfg`, `GtkStylePage.qml`, `EffectSettingsPopup.qml`.
- **Integration role:** Translates visual-style controls shared across KDE/GTK app appearance.
- **Risks:** Several newer labels untranslated; fuzzy old wording in style previews.
- **Study notes:** Check consistency between popup options and underlying config key names.

### `sources/desktop/plasma-workspace/po/sr@latin/kcminit.po`
- **Purpose:** Localization for `kcminit` startup-initialization utility.
- **Important symbols/config:** startup module listing and module-run arguments.
- **Dependencies:** `main.cpp`.
- **Integration role:** Minimal CLI/service translation for startup control-module initialization.
- **Risks:** Very old revision date; low volume but stale wording likely.
- **Study notes:** Confirm command descriptions still match current runtime behavior.

### `sources/desktop/plasma-workspace/po/sr@latin/kfontinst.po`
- **Purpose:** Large localization catalog for font installer/manager/viewer/printer stack.
- **Important symbols/config:** install scope (personal/system), duplicate scan, enable/disable/move/delete workflows, filtering criteria, KIO error mapping.
- **Dependencies:** `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/Fc*`, `viewpart/*`.
- **Integration role:** End-to-end translation for font lifecycle management and preview tooling.
- **Risks:** Huge surface area, mixed legacy/new style, many ellipsis/format updates; placeholder and plural correctness critical.
- **Study notes:** Focus regression checks on destructive dialogs and backend error-to-message mapping.

### `sources/desktop/plasma-workspace/po/sr@latin/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO backend labels/errors.
- **Important symbols/config:** top-level names (“Applications”, “Programs”), unknown folder error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Affects file manager virtual location display and error text.
- **Risks:** Small catalog but old revision; terminology consistency with modern Plasma menus.
- **Study notes:** Confirm dual naming intent (“Applications” vs “Programs”) remains valid.

### `sources/desktop/plasma-workspace/po/sr@latin/kio_desktop.po`
- **Purpose:** Localization for desktop-folder KIO backend label.
- **Important symbols/config:** “Desktop Folder”.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Name shown for desktop virtual folder mapping.
- **Risks:** Minimal but old; ensure noun form matches current UI style.
- **Study notes:** Low-priority file unless terminology audit is underway.

### `sources/desktop/plasma-workspace/po/sr@latin/klipper.po`
- **Purpose:** Comprehensive localization for Klipper clipboard manager (config, actions, history UI, QML popup).
- **Important symbols/config:** history size, selection/clipboard sync policies, action regex rules, command output modes, starred items, QR code flows.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, QML files.
- **Integration role:** Translates both settings dialog and runtime clipboard interaction surfaces.
- **Risks:** Many fuzzy/untranslated strings in newly expanded UX; semantic mistakes can confuse safety/destructive actions.
- **Study notes:** Validate regex/help/tooltips and confirmation dialogs first.

### `sources/desktop/plasma-workspace/po/sr@latin/krdb.po`
- **Purpose:** Localization for `krdb` resource database writer header.
- **Important symbols/config:** generated-comment prefix string.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Minor text emitted when generating X resource data.
- **Risks:** Tiny file; mostly low-risk unless encoding/comment format changed.
- **Study notes:** Ensure generated header remains localized/ASCII-safe as intended.

### `sources/desktop/plasma-workspace/po/sr@latin/krunner.po`
- **Purpose:** Localization for KRunner app and command-line options.
- **Important symbols/config:** startup flags (`-c` clipboard query behavior, background mode, replace instance, plugin filter/list), QML search/config/pin labels.
- **Dependencies:** `main.cpp`, `qml/RunCommand.qml`, `view.cpp`.
- **Integration role:** Translates launcher/search entrypoint and inline UI actions.
- **Risks:** Newer CLI/help strings mostly untranslated; plugin listing output clarity matters.
- **Study notes:** Verify command-line help wording and placeholder `%1` plugin names.

### `sources/desktop/plasma-workspace/po/sr@latin/ksmserver.po`
- **Purpose:** Localization for Plasma session manager startup/logout/session-restore notifications.
- **Important symbols/config:** installation access errors, session exiting status, XSMP description, resource-exhaustion warnings.
- **Dependencies:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Integration role:** Critical session lifecycle/user-notification text.
- **Risks:** Some translator meta strings empty; high-impact failure messages need precise phrasing.
- **Study notes:** Review notifications about broken apps exhausting restoration resources.

### `sources/desktop/plasma-workspace/po/sr@latin/libkicker.po`
- **Purpose:** Localization for application launcher backend models/actions (Kickoff/Kicker shared logic).
- **Important symbols/config:** favorites/recent files/places/apps, system actions (lock/logout/sleep/restart), context actions (pin, add to desktop/panel, edit app).
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`.
- **Integration role:** Drives localized labels in launcher menus and right-click actions.
- **Risks:** Mix of old “documents” vs newer files/places taxonomy; fuzzy entries around renamed sections.
- **Study notes:** Ensure power/session verbs align with current system action terminology.

### `sources/desktop/plasma-workspace/po/sr@latin/libkworkspace.po`
- **Purpose:** Localization for display manager/session listing text.
- **Important symbols/config:** session labels like `%1: TTY login`, remote X login, “Unused”.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Used in user/session switching and display-manager metadata presentation.
- **Risks:** Fuzzy contexts with ellipsis-style comments; minor but visible in login/session tools.
- **Study notes:** Check formatting in composite labels `user: session type` and `%1 (%2)`.

### `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock applet config and tooltip.
- **Important symbols/config:** show seconds hand, show time zone, tooltip with current time/date.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Translates panel clock options.
- **Risks:** Very old revision; new tooltip string untranslated.
- **Study notes:** Confirm concise wording for small configuration UI.

### `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global application menu applet.
- **Important symbols/config:** menu search labels, single-button mode, full menu mode, multi-screen behavior.
- **Dependencies:** `appmenumodel.cpp`, `qml/configGeneral.qml`, `qml/MenuDelegate.qml`.
- **Integration role:** Affects top-panel app menu navigation and discoverability.
- **Risks:** Several core strings untranslated; behavior toggles need clear distinctions.
- **Study notes:** Validate “Search”/placeholder variants and accessibility hints.

### `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for calendar applet settings.
- **Important symbols/config:** calendar version mode, week numbers, compact icon content (day-of-month or week number).
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`.
- **Integration role:** Controls calendar icon behavior and month-view metadata.
- **Risks:** New option strings mostly untranslated/fuzzy.
- **Study notes:** Check terminology for “compact version” and week-number display contexts.

### `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for clipboard plasmoid wrapper UI.
- **Important symbols/config:** clipboard empty state, clear history, open Klipper configuration.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Lightweight front-end over clipboard history interactions.
- **Risks:** Small catalog but contains fuzzy entries and punctuation modernization gaps.
- **Study notes:** Align labels with Klipper main catalog to avoid divergent wording.

### `sources/desktop/plasma-workspace/po/sr@latin/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for device notifier applet (mount/eject/safely remove/check/repair flows).
- **Important symbols/config:** action labels (`Mount and Open`, `Try to Fix`, `Remove All`), status texts (checking/repairing/transferring), authorization/error messages.
- **Dependencies:** `actions/*.cpp`, `messageinfo.cpp`, QML (`DeviceItem`, `FullRepresentation`, `main.qml`).
- **Integration role:** User-facing storage lifecycle and safety messaging in Plasma panel.
- **Risks:** Many new operational/error strings untranslated; safety-critical wording must be unambiguous.
- **Study notes:** Prioritize translation QA for authorization failures, busy-device diagnostics, and pluralized app lists blocking unmount.

