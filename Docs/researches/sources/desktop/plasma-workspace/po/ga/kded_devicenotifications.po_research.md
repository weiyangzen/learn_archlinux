# Research: sources/desktop/plasma-workspace/po/ga/kded_devicenotifications.po

Source group: `group-012810-1fdb0c5f9581`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ga/freespacenotifier.po`
- **Purpose:** Irish localization for low-disk-space notifier UI, warning text, and settings page labels.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; actions like “Open in Filelight/File Manager” and “Configure Warning…”.
- **Dependencies:** `freespacenotifier.cpp`, `.kcfg`, and `.ui` strings tied to Plasma notifications/config UI.
- **Integration role:** User-facing text for disk threshold warnings in Plasma workspace.
- **Risks:** One translated long explanatory sentence appears truncated; minor punctuation mismatch (`…` vs `...`).
- **Study notes:** Verify placeholder ordering `%1/%2/%3` in warning messages and completeness of long msgstr lines.

### `sources/desktop/plasma-workspace/po/ga/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors (`absolute url`, exists/readable checks), unit states (`Running`, `Failed`), QML actions (`Start`, `Stop`, `Add New`).
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, `ui/*.qml`; systemd unit state/journal integration.
- **Integration role:** Text for managing login/logout scripts and service entries.
- **Risks:** Many empty `msgstr` entries (untranslated), especially newer systemd/log messages.
- **Study notes:** Prioritize untranslated operational/error strings to avoid mixed-language admin UI.

### `sources/desktop/plasma-workspace/po/ga/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM, scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, wallpaper-derived accent toggles, install/import/export/edit flows.
- **Dependencies:** `colors.cpp`, `colorssettings.kcfg`, editor UI files, apply tool CLI options.
- **Integration role:** Controls color theming and accent behavior across Plasma.
- **Risks:** Significant untranslated/fuzzy content across new accent features and CLI text.
- **Study notes:** High-value file for consistency; check terminology for “accent”, “scheme”, and preview labels across KCM/editor/CLI.

### `sources/desktop/plasma-workspace/po/ga/kcm_componentchooser.po`
- **Purpose:** Localization for default app chooser (browser, mail, PDF, terminal, etc.).
- **Important symbols/config:** Component selector titles, MIME compatibility warnings, “Open All in %1”/force-open actions.
- **Dependencies:** component chooser C++ modules and QML overlays.
- **Integration role:** User-facing defaults for file/protocol handlers.
- **Risks:** Many untranslated strings in core category labels/details.
- **Study notes:** Ensure MIME warning text is clear and consistent with app-selection actions.

### `sources/desktop/plasma-workspace/po/ga/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM, launch feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, timeout settings, theme install/remove prompts, available-size messaging.
- **Dependencies:** cursor theme archives, icon folder installation, CLI tool and QML.
- **Integration role:** Pointer theme application and launch-animation settings.
- **Risks:** Old PO revision with many `fuzzy` markers; likely stale translations against current source.
- **Study notes:** Reconcile legacy cursor wording with current “pointer theme” terminology.

### `sources/desktop/plasma-workspace/po/ga/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply tool.
- **Important symbols/config:** current style name key, install/remove/apply/list theme flows, filter types (light/dark/compatible).
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`.
- **Integration role:** Plasma style selection and management text.
- **Risks:** Very old revision, many fuzzy/untranslated modern strings.
- **Study notes:** Update delete/install/apply wording and “Plasma style” consistency.

### `sources/desktop/plasma-workspace/po/ga/kcm_feedback.po`
- **Purpose:** Localization for User Feedback consent/settings UI.
- **Important symbols/config:** central-disable notice, privacy-policy link, sent-data viewer labels.
- **Dependencies:** `ui/main.qml` in feedback KCM.
- **Integration role:** Communicates telemetry scope and privacy guarantees.
- **Risks:** Main explanatory paragraph untranslated; some Irish grammar issues.
- **Study notes:** This file is trust-critical; prioritize full, precise privacy text.

### `sources/desktop/plasma-workspace/po/ga/kcm_fonts.po`
- **Purpose:** Localization for font configuration (families, AA, hinting, subpixel, DPI).
- **Important symbols/config:** `forceFontDPI`, font role keys, subpixel/hinting enums, warnings about very small/large/display fonts.
- **Dependencies:** `kxftconfig.cpp`, settings `.kcfg`, QML UI and X11-specific DPI behavior.
- **Integration role:** Global typography rendering controls.
- **Risks:** Mixed translated/untranslated state on newer UX warnings/tooltips.
- **Study notes:** Validate technical terms (hinting/subpixel/DPI) for clarity and consistency.

### `sources/desktop/plasma-workspace/po/ga/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM.
- **Important symbols/config:** current icon theme key, install/download/remove flow, archive validation/install progress.
- **Dependencies:** `main.cpp`, `ui/main.qml`.
- **Integration role:** Theme package management text for icon sets.
- **Risks:** Many empty translations for modern UI/tooltips.
- **Study notes:** Keep “theme” terminology aligned with desktop/style/cursor modules.

### `sources/desktop/plasma-workspace/po/ga/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM (including day/night auto-switch and snapshot).
- **Important symbols/config:** `lookAndFeelPackage`, auto mode keys, idle delay, `lnftool` CLI options.
- **Dependencies:** `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, multiple QML pages.
- **Integration role:** Cross-component theme bundle application (colors, icons, fonts, layout).
- **Risks:** Numerous untranslated strings; translator metadata still placeholders.
- **Study notes:** Important for onboarding flows; ensure apply/overwrite/delete confirmation clarity.

### `sources/desktop/plasma-workspace/po/ga/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue light filter) controls.
- **Important symbols/config:** switching modes (`Always off/on`, sunrise/sunset), day/night color temperatures in Kelvin.
- **Dependencies:** QML UI and shared day/night timing.
- **Integration role:** End-user display comfort scheduling text.
- **Risks:** Some fuzzy/legacy strings and untranslated descriptions.
- **Study notes:** Check “always on” correction and terminology around temperature labels.

### `sources/desktop/plasma-workspace/po/ga/kcm_nighttime.po`
- **Purpose:** Localization for generic day/night cycle source settings.
- **Important symbols/config:** location-based vs custom times, transition duration, GeoClue/privacy messages, manual lat/long.
- **Dependencies:** `ui/main.qml`, `SunPath.qml`, `WorldMap.qml`.
- **Integration role:** Shared scheduler feeding Night Light and dynamic wallpaper features.
- **Risks:** Many untranslated informational/privacy/help strings.
- **Study notes:** High importance for correctness and privacy transparency.

### `sources/desktop/plasma-workspace/po/ga/kcm_notifications.po`
- **Purpose:** Localization for system/app notification policy.
- **Important symbols/config:** Do Not Disturb triggers, popup location/timeout, history, badges, per-app/per-event config.
- **Dependencies:** `kcm.cpp`, `sourcesmodel.cpp`, multiple QML settings pages.
- **Integration role:** Governs notification visibility/behavior across Plasma.
- **Risks:** Incomplete translation on many modern labels/tooltips.
- **Study notes:** Validate phrase consistency for “Do Not Disturb”, “popup”, and “history”.

### `sources/desktop/plasma-workspace/po/ga/kcm_regionandlang.po`
- **Purpose:** Localization for region/language/locale formatting KCM.
- **Important symbols/config:** locale categories (numbers/time/currency/etc.), binary dialects (IEC/JEDEC/SI), language list and generation helpers.
- **Dependencies:** models/helpers (`localectl`, `locale-gen`, Ubuntu package helper), broad QML UI.
- **Integration role:** System locale generation and per-category regional formats.
- **Risks:** Large file with many untranslated strings in critical setup/error paths.
- **Study notes:** Verify technical terms and error messages used during locale generation/auth flows.

### `sources/desktop/plasma-workspace/po/ga/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM and preview/install behavior.
- **Important symbols/config:** fallback “FreeDesktop”, archive install errors, notification sound toggle, inheritance display.
- **Dependencies:** `kcm_soundtheme.cpp`, QML preview UI, archive handling.
- **Integration role:** Controls desktop auditory feedback package and previews.
- **Risks:** Untranslated plurals and preview/error strings.
- **Study notes:** Confirm plural forms for theme-install success are filled correctly.

### `sources/desktop/plasma-workspace/po/ga/kcm_style.po`
- **Purpose:** Localization for application style KCM, icon/toolbar effect settings, and GTK theme integration.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label policy.
- **Dependencies:** style config dialog, GTK theme archive import, QML config pages.
- **Integration role:** Widget style and cross-toolkit appearance integration.
- **Risks:** Old revision; many empty modern strings.
- **Study notes:** Ensure consistency between KDE style and GTK style wording.

### `sources/desktop/plasma-workspace/po/ga/kcm_users.po`
- **Purpose:** Localization for user management KCM (accounts, avatars, passwords, fingerprints).
- **Important symbols/config:** fingerprint enrollment states/errors, account type constraints, deletion safeguards, KWallet sync prompt.
- **Dependencies:** `src/user*.cpp`, fingerprint model, QML dialogs/pages.
- **Integration role:** Core account administration UX.
- **Risks:** Some translations appear incomplete/awkward; several new strings untranslated.
- **Study notes:** Security-critical file; prioritize accuracy for destructive/account-lockout actions.

### `sources/desktop/plasma-workspace/po/ga/kcm_wallpaper.po`
- **Purpose:** Localization template for wallpaper KCM.
- **Important symbols/config:** wallpaper window title, “set for all screens”, wallpaper type, plugin download.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Wallpaper settings UI text.
- **Risks:** Essentially untranslated template metadata (`YEAR`, `FULL NAME`) and empty msgstrs.
- **Study notes:** Needs initial translation pass and metadata cleanup.

### `sources/desktop/plasma-workspace/po/ga/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer CLI/help.
- **Important symbols/config:** list startup modules, run specified module.
- **Dependencies:** `main.cpp`.
- **Integration role:** Startup-time control-module initialization messaging.
- **Risks:** Older translations may be stylistically dated but largely complete.
- **Study notes:** Small file; low maintenance effort.

### `sources/desktop/plasma-workspace/po/ga/kded_devicenotifications.po`
- **Purpose:** Localization for device connection/disconnection notifications daemon.
- **Important symbols/config:** display and USB detected/removed titles and bodies.
- **Dependencies:** `devicenotifications.cpp`.
- **Integration role:** Runtime hardware event notifications.
- **Risks:** Some Irish phrasing appears grammatically off (“Bhí ceangailte ag…”).
- **Study notes:** Short file; easy high-impact grammar polish.

### `sources/desktop/plasma-workspace/po/ga/kded_donationmessage.po`
- **Purpose:** Localization for annual KDE donation notification.
- **Important symbols/config:** notification title/body and short action buttons (`Donate…`, `No Thanks`).
- **Dependencies:** `donationmessage.cpp`.
- **Integration role:** User-facing fundraising prompt.
- **Risks:** Main body text untranslated.
- **Study notes:** Keep action labels short for notification button space.

### `sources/desktop/plasma-workspace/po/ga/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-based timezone update daemon.
- **Important symbols/config:** OSD timezone/clock change notices and refresh/error states.
- **Dependencies:** `geotimezonemodule.cpp`.
- **Integration role:** Automatic timezone/time adjustment messaging.
- **Risks:** Some wording awkward/untranslated.
- **Study notes:** Ensure short OSD lines stay concise and natural.

### `sources/desktop/plasma-workspace/po/ga/kfontinst.po`
- **Purpose:** Large localization set for font installer/viewer/printer/KCM/font KIO backend.
- **Important symbols/config:** install scope (personal/system), duplicate scan, enable/disable/move/delete flows, backend error mapping, Unicode preview tooling.
- **Dependencies:** `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/Fc*`, viewpart components.
- **Integration role:** Complete font lifecycle management UX and diagnostics.
- **Risks:** Mixed quality: many complete legacy translations, plus untranslated newer strings and some awkward phrasing.
- **Study notes:** Critical terminology file; maintain consistent terms for family/style/group/enable/disable across UI and backend errors.

### `sources/desktop/plasma-workspace/po/ga/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual folder.
- **Important symbols/config:** folder names (“Applications/Programs”) and unknown-folder error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** File manager/navigation labels for app menu tree.
- **Risks:** Minimal; mostly complete.
- **Study notes:** Very small, stable surface.

### `sources/desktop/plasma-workspace/po/ga/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO handler label.
- **Important symbols/config:** “Desktop Folder”.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Desktop virtual folder naming in file dialogs/managers.
- **Risks:** Low.
- **Study notes:** Tiny, straightforward.

### `sources/desktop/plasma-workspace/po/ga/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager (history, actions, QR, edit, shortcuts).
- **Important symbols/config:** history behavior keys (`KeepClipboardContents`, `SyncClipboards`, image/text policies), action regex/command framework, popup timing.
- **Dependencies:** `configdialog.cpp`, action/command editors, QML popup pages, `klipper.kcfg`.
- **Integration role:** Clipboard UX and automation rules across session.
- **Risks:** Many new strings untranslated; some plural forms empty; dense settings text requires careful translation quality.
- **Study notes:** High complexity file; test command placeholders (`%s`, `%0..%9`) and security-sensitive explanatory text.

### `sources/desktop/plasma-workspace/po/ga/krdb.po`
- **Purpose:** Localization of generated X resource header comment.
- **Important symbols/config:** static format line in `krdb.cpp`.
- **Dependencies:** krdb export path.
- **Integration role:** Cosmetic annotation in generated resources.
- **Risks:** Minor grammar typo in translated header (“cruthaigh” vs “cruthaithe” likely).
- **Study notes:** Small, low risk.

### `sources/desktop/plasma-workspace/po/ga/krunner.po`
- **Purpose:** Localization for KRunner app, CLI options, and QML UI.
- **Important symbols/config:** plugin filtering/listing, background mode, clipboard query mode, recent queries.
- **Dependencies:** `main.cpp`, `qml/RunCommand.qml`, `view.cpp`.
- **Integration role:** Primary command/search launcher interaction text.
- **Risks:** Several untranslated operational strings.
- **Study notes:** Keep search placeholder and plugin-filter language concise and consistent.

### `sources/desktop/plasma-workspace/po/ga/ksecretprompter.po`
- **Purpose:** Localization for wallet unlock/create password prompt service.
- **Important symbols/config:** unlock/create dialog titles and authentication prompts.
- **Dependencies:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Integration role:** Secret storage prompt UX (KWallet/secret service path).
- **Risks:** Translator metadata placeholders and many untranslated strings.
- **Study notes:** Security/prompt clarity is critical; prioritize action-critical labels.

### `sources/desktop/plasma-workspace/po/ga/ksmserver.po`
- **Purpose:** Localization for Plasma session manager startup/logout/session-restore messages.
- **Important symbols/config:** restore options, lock-mode startup, read/write access failures, resource exhaustion notifications.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** Session lifecycle and failure diagnostics.
- **Risks:** Old revision with many new strings untranslated.
- **Study notes:** Prioritize startup-failure and resource-exhaustion notifications for supportability.

