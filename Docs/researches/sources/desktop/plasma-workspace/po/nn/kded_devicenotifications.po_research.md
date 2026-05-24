# Research: sources/desktop/plasma-workspace/po/nn/kded_devicenotifications.po

Source group: `group-012930-69dcd3151828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/nn/freespacenotifier.po`
- **Purpose:** Norwegian Nynorsk localization for Plasma low-disk-space notifier (notifications, actions, and settings UI).
- **Important symbols/config:** Strings reference `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier.kcfg`, and prefs UI fields (`minimumSpace`, `minimumSpacePercentage`, `enableNotification`).
- **Dependencies/integration:** Tied to KConfig (`.kcfg`), notification module logic, and UI actions (`Open in Filelight`, file manager, warning config).
- **Risks/study notes:** Multiple `#, fuzzy` entries and at least one empty `msgstr` indicate translation drift vs updated source phrasing (notably partition-specific warning text).

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units at login/logout).
- **Important symbols/config:** Validation/error messages in `autostartmodel.cpp`; systemd runtime status labels in `unit.cpp`; workflow/UI in `ui/main.qml` and `ui/entry.qml`.
- **Dependencies/integration:** Integrates with systemd unit control, journald log viewing, executable permission checks, and KCM add/remove flows for apps/login/logout scripts.
- **Risks/study notes:** Mostly complete; watch wording consistency for status/action pairs (`Start/Stop`, running states) since these map directly to unit lifecycle.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_colors.po`
- **Purpose:** Localization for Plasma color scheme KCM, color scheme editor, and CLI apply tool.
- **Important symbols/config:** Settings keys in `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent flags); install/apply/error messages in `colors.cpp` and `plasma-apply-colorscheme.cpp`.
- **Dependencies/integration:** Connects KCM UI, editor UIs (`editor/*.ui`), accent-color behavior, scheme import/export, and Plasma session theme application.
- **Risks/study notes:** Large surface area across preview/editor labels; at least one untranslated string (`read-only scheme` message) and potential terminology inconsistency (`theme` vs `color scheme`).

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_componentchooser.po`
- **Purpose:** Localization for default application chooser KCM (browser, mail, calendar, file manager, etc.).
- **Important symbols/config:** Category/component strings from `components/componentchooser*.cpp`; detail/override workflow in `ui/ComponentOverlay.qml`; main category layout in `ui/main.qml`.
- **Dependencies/integration:** Relies on MIME associations and per-component defaults; supports “force open in app” behavior for mismatched advertised MIME support.
- **Risks/study notes:** Contains `fuzzy` and empty translations (e.g., calendar label), plus a typo in existing translation (“stanrdard”); likely needs cleanup before release.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and launch-feedback dialog.
- **Important symbols/config:** Pointer theme + size keys in `cursorthemesettings.kcfg`; launch-feedback timeouts in `launchfeedbacksettings.kcfg`; CLI tool text in `plasma-apply-cursortheme.cpp`.
- **Dependencies/integration:** Integrates pointer theme install/remove/apply, size selection, and launch animation feedback settings.
- **Risks/study notes:** Ongoing terminology migration from “cursor” to “pointer” appears incomplete (`fuzzy` markers). Consistency check needed across UI and CLI.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI tool.
- **Important symbols/config:** Current style key `desktopthemesettings.kcfg`; install/remove/apply strings in `kcm.cpp` and `plasma-apply-desktoptheme.cpp`; filter/remove/install UI in `ui/main.qml`.
- **Dependencies/integration:** Works with theme package management and session-level Plasma style switching.
- **Risks/study notes:** Generally complete; check wording consistency between “theme”, “Plasma style”, and “Plasma theme” in user-facing text.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_feedback.po`
- **Purpose:** Localization for telemetry/user-feedback KCM.
- **Important symbols/config:** Privacy explanation and data-preview UI in `ui/main.qml`.
- **Dependencies/integration:** Connects to KDE user feedback framework and central policy disable state.
- **Risks/study notes:** Old `PO-Revision-Date` vs newer POT suggests lag; contains fuzzy/untranslated entries including privacy-policy link label.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font families, anti-aliasing, hinting, DPI).
- **Important symbols/config:** Font category keys in `fontssettings.kcfg`; X11 DPI key in `fontsaasettingsbase.kcfg`; subpixel/hinting enums in `kxftconfig.cpp`.
- **Dependencies/integration:** Ties to font rendering stack (Fontconfig/Xft), Plasma scaling guidance, and UI warnings for extreme sizes/display fonts.
- **Risks/study notes:** Coverage is broad and mostly complete; technical tooltip accuracy matters because users make rendering tradeoff decisions from these strings.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM.
- **Important symbols/config:** Current theme key `iconssettingsbase.kcfg`; install/archive validation in `main.cpp`; add/remove UI in `ui/main.qml`.
- **Dependencies/integration:** Icon theme package installation/removal and theme selection.
- **Risks/study notes:** Appears complete; ensure archive format strings remain aligned with actual supported formats.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM (look-and-feel package selection, day/night switching, snapshot/save current theme).
- **Important symbols/config:** Keys in `lookandfeelsettings.kcfg` for active theme, light/dark alternates, automatic switching, idle delay.
- **Dependencies/integration:** Integrates with global theme packages, optional desktop layout reset, day/night cycle UI, and `lnftool` CLI.
- **Risks/study notes:** Many newly added strings are untranslated/fuzzy (day/night flow, snapshot dialog, idle switching), indicating high localization gap.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_nightlight.po`
- **Purpose:** Localization for Night Light KCM (color temperature and schedule mode).
- **Important symbols/config:** Scheduling/mode labels and day/night temperature sliders in `ui/main.qml` and transition text in `ui/DayNightView.qml`.
- **Dependencies/integration:** Works with day-night timing subsystem and display color-temperature control.
- **Risks/study notes:** One `fuzzy` entry around “Always on”; verify mode labels to avoid inversion errors.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle configuration KCM used by Night Light/dynamic wallpaper features.
- **Important symbols/config:** Source-of-times mode, sunrise/sunset custom times, transition duration, geolocation provider explanations, map controls.
- **Dependencies/integration:** Depends on location services (GeoClue/other provider), geodata-based sunrise/sunset calculation, and UI components (`SunPath`, `WorldMap`).
- **Risks/study notes:** Rich explanatory text includes privacy-sensitive behavior; wording precision is important. Appears mostly translated.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (Do Not Disturb, popup behavior, per-app settings, sounds, badges).
- **Important symbols/config:** Global settings in `ui/main.qml`; per-app/per-event controls in `ui/ApplicationConfiguration.qml` and `ui/SourcesPage.qml`; shortcut action in `kcm.cpp`.
- **Dependencies/integration:** Integrates with Plasma notification daemon/widget presence, task manager badges, and app-specific event config.
- **Risks/study notes:** Large policy surface; mistranslations could change behavior expectations (DND critical/low-priority visibility).

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_regionandlang.po`
- **Purpose:** Localization for Region & Language KCM (locale categories, language list/order, format examples, locale generation/install).
- **Important symbols/config:** Models for dialects/options/languages (`binarydialectmodel.cpp`, `optionsmodel.cpp`, etc.); helper errors (`localegenhelper`, Ubuntu package helper).
- **Dependencies/integration:** Interacts with system locale tools (`localectl`, `locale-gen`), distro language-package tooling, location/region formatting examples.
- **Risks/study notes:** Some new placeholder/help strings are untranslated; this module has high UX risk because users rely on exact locale semantics.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM.
- **Important symbols/config:** Fallback theme metadata in `kcm_soundtheme.cpp`; install/archive status paths and preview UI in `ui/main.qml`.
- **Dependencies/integration:** Integrates sound theme packages, notification-sound enablement, per-theme demo/preview.
- **Risks/study notes:** Multiple empty untranslated status/action strings (install flow, chooser title/filters), so Nynorsk UX is currently incomplete.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt style, icons/toolbars behavior, GTK style bridge).
- **Important symbols/config:** Style options in `stylesettings.kcfg`; GTK archive validation in `gtkpage.cpp`; toolbar/icon options in QML.
- **Dependencies/integration:** Bridges Qt app style with GNOME/GTK theme selection/installation.
- **Risks/study notes:** Mostly translated; one error message punctuation looks off (`Failed to apply...` ending with colon in translation).

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_users.po`
- **Purpose:** Localization for Users KCM (account management, password/avatar, fingerprint enrollment).
- **Important symbols/config:** Fingerprint error/status handling (`fingerprintmodel.cpp`), user save/image processing (`user.cpp`), full UI workflow in `src/ui/*.qml`.
- **Dependencies/integration:** Integrates with account backend, privilege/auth flow, fingerprint hardware/services, and KWallet password-change prompt.
- **Risks/study notes:** Extensive stateful strings; mistranslations can mislead destructive actions (delete user/files) or biometric enrollment guidance.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcm_wallpaper.po`
- **Purpose:** Localization for Wallpaper KCM shell (type selection, apply-to-all-screens, plugin retrieval).
- **Important symbols/config:** Core UI labels in `ui/main.qml`.
- **Dependencies/integration:** Front-end for wallpaper plugin ecosystem and per-screen/all-screen assignment.
- **Risks/study notes:** Small file, low risk, appears complete.

## FILE: `sources/desktop/plasma-workspace/po/nn/kcminit.po`
- **Purpose:** Localization for `kcminit` startup utility CLI/help.
- **Important symbols/config:** Program description and options in `main.cpp` (list startup modules, run specific config module).
- **Dependencies/integration:** Used during Plasma startup to initialize control modules.
- **Risks/study notes:** Very old translation metadata (2008) vs recent POT; likely missing modern strings not visible in this excerpt.

## FILE: `sources/desktop/plasma-workspace/po/nn/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device notification module (display/USB connect/disconnect notices).
- **Important symbols/config:** Notification titles/body in `devicenotifications.cpp` for display and USB events.
- **Dependencies/integration:** Hooks into hardware event detection and Plasma notification service.
- **Risks/study notes:** Contains a probable typo in translated “Display Detected” string; worth QA pass.

## FILE: `sources/desktop/plasma-workspace/po/nn/kded_donationmessage.po`
- **Purpose:** Localization for periodic KDE donation prompt notification.
- **Important symbols/config:** Notification title/body and action buttons in `donationmessage.cpp`.
- **Dependencies/integration:** Uses system notification framework and action links.
- **Risks/study notes:** `Donate…` action is marked fuzzy; short CTA wording should be verified for consistency with upstream UX guidance.

## FILE: `sources/desktop/plasma-workspace/po/nn/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-based timezone daemon messages.
- **Important symbols/config:** OSD texts for timezone/clock changes and refresh/error states in `geotimezonemodule.cpp`.
- **Dependencies/integration:** Integrates geolocation service output with timezone adjustment and user-facing OSD.
- **Risks/study notes:** Compact operational messages; clarity is important because these appear during automatic system changes.

## FILE: `sources/desktop/plasma-workspace/po/nn/kfontinst.po`
- **Purpose:** Localization for KDE font management stack (installer, viewer, printer, KCM, KIO slave, backend jobs).
- **Important symbols/config:** Extensive coverage across `apps/*`, `kcmfontinst/*`, `kio/*`, `lib/*`, and `viewpart/*`; includes font metadata categories and Unicode block/script names.
- **Dependencies/integration:** Deep integration with fontconfig, filesystem/system daemon, privilege flows, printing, and KIO virtual paths.
- **Risks/study notes:** Very large and high-impact; translation precision matters for destructive actions (delete/move/enable/disable), backend error diagnosis, and scripting/Unicode exploration.

## FILE: `sources/desktop/plasma-workspace/po/nn/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO slave.
- **Important symbols/config:** Root labels (“Applications/Programs”) and unknown-folder error in `kio_applications.cpp`.
- **Dependencies/integration:** Used by file dialogs/launchers browsing app entries through KIO.
- **Risks/study notes:** Old translation metadata (2008); likely stale relative to current code evolution.

## FILE: `sources/desktop/plasma-workspace/po/nn/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO slave.
- **Important symbols/config:** Desktop folder display name in `kio_desktop.cpp`.
- **Dependencies/integration:** KIO virtual desktop path presentation.
- **Risks/study notes:** Minimal content; old revision date suggests likely low-maintenance/stable string set.

## FILE: `sources/desktop/plasma-workspace/po/nn/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager (history, actions, QR/barcode, editing, popup behavior, shortcuts).
- **Important symbols/config:** Core behavior settings in `klipper.kcfg`; config/action dialogs in `configdialog.cpp`/`edit*dialog.cpp`; QML UI for history delegates and tools.
- **Dependencies/integration:** Integrates clipboard/selection mechanics, action regex-command system, notification/popup UX, and shortcuts.
- **Risks/study notes:** Mix of mature and new strings; several new/fuzzy/untranslated entries around QR code copy flow and starred-history behavior need completion.

## FILE: `sources/desktop/plasma-workspace/po/nn/krdb.po`
- **Purpose:** Localization for `krdb` generated X resources header comment.
- **Important symbols/config:** Template comment line in `krdb.cpp`.
- **Dependencies/integration:** Part of resource database generation for Plasma/X11 styling propagation.
- **Risks/study notes:** Tiny file, low functional risk.

## FILE: `sources/desktop/plasma-workspace/po/nn/krunner.po`
- **Purpose:** Localization for KRunner executable and search UI.
- **Important symbols/config:** CLI flags/help in `main.cpp`; runner UI interactions in `qml/RunCommand.qml` (query box, plugin filter, config, pin/keep-open, recent queries).
- **Dependencies/integration:** Integrates with KRunner plugin system and shell invocation paths (`use clipboard query`, `background`, `list plugins`).
- **Risks/study notes:** PO revision lags POT by years; likely untranslated newer strings elsewhere despite this excerpt being mostly complete.

## FILE: `sources/desktop/plasma-workspace/po/nn/ksmserver.po`
- **Purpose:** Localization for Plasma session manager/server messages (startup validation, logout/session restoration).
- **Important symbols/config:** Startup diagnostics and CLI options in `main.cpp`; logout cancellation/status in `logout.cpp`; resource-exhaustion notifications in `server.cpp`.
- **Dependencies/integration:** Core session lifecycle component (restore, lock mode, remote connections, XSMP/session resources).
- **Risks/study notes:** Operational/error strings are high importance; mistranslations may hinder troubleshooting startup/session failures.

