# Research: sources/desktop/plasma-workspace/po/eo/kded_devicenotifications.po

Source group: `group-012773-171ba204e837`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/eo/freespacenotifier.po`
- **Purpose:** Esperanto localization for Plasma free-space warning module (`kded_susefreespacenotifier`).
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; actions like “Open in Filelight/File Manager”, “Configure Warning…”.
- **Dependencies:** Strings reference `freespacenotifier.cpp`, `.kcfg`, prefs `.ui`, and `module.cpp` notification text templates with `%1/%2/%3`.
- **Integration role:** Supplies runtime UI + notification text for low-disk alerts and settings page.
- **Risks:** Multiple `#, fuzzy` entries and some empty `msgstr` values indicate potentially stale or incomplete translation for newer strings.

## `sources/desktop/plasma-workspace/po/eo/kcm_autostart.po`
- **Purpose:** Esperanto localization for Autostart KCM (apps/scripts/systemd units at login/logout).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (path/url checks), unit states (`Running/Failed/...`), QML labels/actions for add/remove/start/stop.
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`; integrates with systemd unit info and logs.
- **Integration role:** User-facing control plane for autostart entries and their status/log visibility.
- **Risks:** Several fuzzy or untranslated accessibility/context strings; can degrade UX consistency and a11y wording.

## `sources/desktop/plasma-workspace/po/eo/kcm_colors.po`
- **Purpose:** Esperanto localization for color-scheme KCM + color scheme editor/CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; many editor UI labels for sets/effects/contrast.
- **Dependencies:** `colors.cpp`, `colorssettings.kcfg`, editor C++/UI/QML files, `plasma-apply-colorscheme.cpp`.
- **Integration role:** Covers install/remove/apply flows, preview terminology, and editing dialogs across the color pipeline.
- **Risks:** Large surface with mixed completion (`fuzzy`, empty strings, old removed entries). High regression risk when upstream adds new options.

## `sources/desktop/plasma-workspace/po/eo/kcm_componentchooser.po`
- **Purpose:** Localization for default-app chooser KCM (browser, mail, map, pdf, etc.).
- **Important symbols/config:** Component chooser prompts per app type; MIME capability warnings in overlay (`Open All in %1`, force-open options).
- **Dependencies:** `components/componentchooser*.cpp`, `applicationmodel.cpp`, QML overlay/main pages.
- **Integration role:** Text layer for assigning default handlers and resolving MIME support mismatches.
- **Risks:** Some fuzzy/empty strings (e.g., Calendar label area), which can leave mixed-language UI.

## `sources/desktop/plasma-workspace/po/eo/kcm_cursortheme.po`
- **Purpose:** Localization for pointer-theme KCM and pointer-theme apply CLI.
- **Important symbols/config:** `cursorTheme`/`cursorSize` keys (renamed to pointer wording), launch feedback timeout settings, install/remove prompts.
- **Dependencies:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, `cursorthemesettings.kcfg`, `launchfeedbacksettings.kcfg`, QML dialogs.
- **Integration role:** Handles pointer theme lifecycle, launch-feedback UI text, and session restart messaging.
- **Risks:** Terminology migration (cursor→pointer) is partial and fuzzy in places; may produce inconsistent phrasing.

## `sources/desktop/plasma-workspace/po/eo/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` current style name; install/get-new/remove restrictions; CLI list/apply messages.
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`.
- **Integration role:** User-visible messages for theme install, switch, filtering (light/dark/compatible), and deletion safeguards.
- **Risks:** Some new tooltip strings still empty/fuzzy; old PO revision vs newer POT may hide untranslated additions.

## `sources/desktop/plasma-workspace/po/eo/kcm_feedback.po`
- **Purpose:** Localization for Plasma User Feedback settings page.
- **Important symbols/config:** Central-disable warning, privacy explainer text, sent-data view labels.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Trust/consent communication for telemetry level and privacy policy navigation.
- **Risks:** Fuzzy long privacy text and missing “Read more” translation reduce clarity in a sensitive area.

## `sources/desktop/plasma-workspace/po/eo/kcm_fonts.po`
- **Purpose:** Localization for font KCM (font roles, anti-aliasing, hinting, DPI).
- **Important symbols/config:** `fontssettings.kcfg` roles (`font`, `fixed`, `smallestReadableFont`, etc.), `fontsaasettingsbase.kcfg` DPI; subpixel/hinting option names.
- **Dependencies:** `kxftconfig.cpp`, QML UI for warnings and scaling guidance.
- **Integration role:** Provides all user-facing text for typography tuning and rendering behavior.
- **Risks:** New warnings/placeholders include empty/fuzzy entries; mislocalized guidance could cause poor readability settings.

## `sources/desktop/plasma-workspace/po/eo/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM.
- **Important symbols/config:** `iconssettingsbase.kcfg` theme name; install/archive validation and deletion constraints.
- **Dependencies:** `main.cpp`, `ui/main.qml`.
- **Integration role:** Text for icon theme management workflows.
- **Risks:** Some deletion-tooltip strings empty/fuzzy; old removed strings indicate historical UI drift.

## `sources/desktop/plasma-workspace/po/eo/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookandfeelsettings.kcfg` current package, light/dark alternates, automatic switching/idle interval.
- **Dependencies:** `tool/lnftool.cpp`, multiple QML pages (`DayNightLookAndFeel`, selectors, snapshot/save UI).
- **Integration role:** Cross-cutting theme orchestration text (appearance + layout + day/night cycle).
- **Risks:** Many newly added strings are untranslated/fuzzy; high impact because this KCM is a top-level personalization entry.

## `sources/desktop/plasma-workspace/po/eo/kcm_nightlight.po`
- **Purpose:** Localization for Night Light KCM.
- **Important symbols/config:** Switching mode labels (`Always off/on`, sunrise/sunset), day/night temperature sliders in Kelvin.
- **Dependencies:** `ui/main.qml`, `ui/DayNightView.qml`.
- **Integration role:** User guidance for color temperature transitions and schedule model.
- **Risks:** Several fuzzy/empty strings around new mode labels and buttons can create confusing control labels.

## `sources/desktop/plasma-workspace/po/eo/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (global + app-specific behavior).
- **Important symbols/config:** Do Not Disturb auto-enable conditions, popup placement/timing, badges/history settings, per-app event controls.
- **Dependencies:** `kcm.cpp`, `sourcesmodel.cpp`, multiple QML pages (`main`, `ApplicationConfiguration`, `SourcesPage`).
- **Integration role:** Core notification policy UI text and app-level override semantics.
- **Risks:** Some fuzzy/new strings (buttons/tooltips) may weaken discoverability and policy comprehension.

## `sources/desktop/plasma-workspace/po/eo/kcm_regionandlang.po`
- **Purpose:** Localization for Region & Language KCM.
- **Important symbols/config:** Locale categories (language/time/currency/measurements/etc.), binary dialect modes (IEC/JEDEC/SI), locale generation/install errors.
- **Dependencies:** Models/utilities in C++ (`optionsmodel`, `localelistmodel`, generators/helpers) and QML pages.
- **Integration role:** Textual backbone for locale preference editing and package-generation status.
- **Risks:** Critical operational messages are present, but some fuzzy/new placeholders remain; localization errors here can mislead setup steps.

## `sources/desktop/plasma-workspace/po/eo/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM.
- **Important symbols/config:** install-from-file flow, fallback `FreeDesktop` theme description, preview controls.
- **Dependencies:** `kcm_soundtheme.cpp`, `ui/main.qml`.
- **Integration role:** Manages theme selection, preview, and notification sound enablement text.
- **Risks:** Multiple empty status strings (install/open/archive validation) reduce actionable feedback on failures.

## `sources/desktop/plasma-workspace/po/eo/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt + GTK page integration).
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icons on buttons/menus, toolbar label modes), GTK theme import/preview.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, style preview UI and QML popups/pages.
- **Integration role:** Text for style selection and companion icon/toolbar behavior settings.
- **Risks:** Mostly complete; focus risk is consistency between Qt/GTK terminology and imported archive errors.

## `sources/desktop/plasma-workspace/po/eo/kcm_users.po`
- **Purpose:** Localization for user account KCM (profile, password, avatar, fingerprint).
- **Important symbols/config:** fingerprint enrollment state/error messages, user creation/deletion flows, account type constraints, wallet password prompt.
- **Dependencies:** `src/user*.cpp`, `fingerprintmodel.cpp`, extensive QML dialogs/pages.
- **Integration role:** Security-sensitive and account-management wording across interactive workflows.
- **Risks:** Many high-impact strings; partial fuzzy/new strings in deletion/tooltips could affect safety comprehension.

## `sources/desktop/plasma-workspace/po/eo/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup-initialization utility.
- **Important symbols/config:** CLI descriptions for listing/running startup modules.
- **Dependencies:** `main.cpp`.
- **Integration role:** Minimal but important startup diagnostics/help text.
- **Risks:** Very old PO revision (2009) versus newer POT timestamp; likely outdated coverage despite small scope.

## `sources/desktop/plasma-workspace/po/eo/kded_devicenotifications.po`
- **Purpose:** Localization for device connect/disconnect notifications (display + USB).
- **Important symbols/config:** titles (`Display Detected/Removed`, `USB Device Detected/Removed`) and generic/per-device body templates.
- **Dependencies:** `devicenotifications.cpp`.
- **Integration role:** Real-time hardware event user messaging.
- **Risks:** Recent wording changes handled with fuzzy tags; stale terms can invert semantics (connected vs unplugged) if not reviewed carefully.

## `sources/desktop/plasma-workspace/po/eo/kfontinst.po`
- **Purpose:** Large localization catalog for font installer/viewer/manager stack (`kfontinst`).
- **Important symbols/config:** install scope (personal/system), duplicate scanning, enable/disable/move/delete flows, print/preview modes, KIO backend errors.
- **Dependencies:** Many C++ modules (`apps/*`, `kcmfontinst/*`, `kio/*`, `lib/*`, `viewpart/*`) and Unicode block/script labels.
- **Integration role:** End-to-end user and admin text for font lifecycle operations.
- **Risks:** Very broad surface area increases mismatch risk; operational errors and permission/auth messages must stay precise.

## `sources/desktop/plasma-workspace/po/eo/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO worker labels.
- **Important symbols/config:** top-level names (“Applications”, “Programs”), unknown folder error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Virtual filesystem naming for app launcher hierarchy.
- **Risks:** Old PO revision (2012) may miss newer keys if any were added.

## `sources/desktop/plasma-workspace/po/eo/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO worker.
- **Important symbols/config:** “Desktop Folder” label.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Virtual desktop path naming.
- **Risks:** Tiny scope; low risk except version drift.

## `sources/desktop/plasma-workspace/po/eo/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager and its configuration/UI.
- **Important symbols/config:** history behavior settings (`SyncClipboards`, ignore selection/images), action regex/command system, QR/barcode page, starred-history behaviors.
- **Dependencies:** `configdialog.cpp`, QML UI pages, action edit dialogs, core `klipper.cpp`, `historymodel.cpp`, `klipper.kcfg`.
- **Integration role:** Controls clipboard UX, automation actions, and history persistence/safety prompts.
- **Risks:** High complexity + mixed fuzzy/new entries; mistranslations in command/output semantics can cause unsafe automation behavior.

## `sources/desktop/plasma-workspace/po/eo/krdb.po`
- **Purpose:** Localization for `krdb` generated-header text.
- **Important symbols/config:** Created-by comment template with `%1`.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Minor textual metadata in generated resource/database output.
- **Risks:** Minimal functional risk.

## `sources/desktop/plasma-workspace/po/eo/krunner.po`
- **Purpose:** Localization for KRunner command interface and QML shell.
- **Important symbols/config:** CLI flags (`-c` clipboard query, plugin filtering/listing), search placeholders, recent queries, configure/pin actions.
- **Dependencies:** `main.cpp`, `qml/RunCommand.qml`, `view.cpp`.
- **Integration role:** Search/launcher UX text and CLI discoverability.
- **Risks:** Mostly complete; watch plugin-related strings for consistency with runtime IDs.

## `sources/desktop/plasma-workspace/po/eo/ksmserver.po`
- **Purpose:** Localization for session manager (`ksmserver`) startup/logout/error notifications.
- **Important symbols/config:** session exit/cancel notices, access checks (`No write/read access`), resource exhaustion notifications.
- **Dependencies:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Integration role:** Critical session lifecycle diagnostics and user notifications.
- **Risks:** High user-impact if error strings are unclear; includes newer resource-exhaustion messages that should be validated for translation quality.



