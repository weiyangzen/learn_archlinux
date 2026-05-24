# Research: sources/desktop/plasma-workspace/po/pa/kded_devicenotifications.po

Source group: `group-012934-10080cba9128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/pa/freespacenotifier.po`
- **Purpose:** Punjabi localization for Plasma low-disk-space notifier UI, settings labels, and warning messages.
- **Important symbols/config:** `freespacenotifier.cpp` actions (`Open in Filelight`, `Open in File Manager`, configure warning), `freespacenotifier.kcfg` keys (`minimumSpace`, `minimumSpacePercentage`, `enableNotification`), prefs UI in `freespacenotifier_prefs_base.ui`.
- **Dependencies/integration:** Integrates with Plasma notifications, file manager, and Filelight action path; configuration is kcfg-backed.
- **Risks:** One long explanatory string is untranslated (`msgstr ""`), so Punjabi users may see English fallback; old obsolete strings indicate behavior/history drift.
- **Study notes:** Follow `module.cpp` thresholds/message formatting to confirm trigger logic (MiB + percentage conjunction).

## `sources/desktop/plasma-workspace/po/pa/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM covering app/script autostart and systemd unit status/log controls.
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; runtime status labels in `unit.cpp`; workflow actions in `ui/main.qml` (`Add New`, login/logout scripts, executable checks); per-entry controls in `ui/entry.qml` (`Start/Stop`, logs refresh).
- **Dependencies/integration:** Tied to systemd units and journal access (`Failed to open journal`), plus file permission/executable checks for scripts.
- **Risks:** Several `fuzzy` and empty translations (accessible labels/status text) can reduce accessibility quality and consistency.
- **Study notes:** Check how KCM maps legacy XDG autostart vs systemd units; verify log-loading error paths and fallback UX.

## `sources/desktop/plasma-workspace/po/pa/kcm_colors.po`
- **Purpose:** Localization for color-scheme management KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent toggles), editor dialogs (`scmeditordialog`, `scmeditorcolors`, disabled effects/options UIs), CLI options/messages in `plasma-apply-colorscheme.cpp`.
- **Dependencies/integration:** Uses scheme file install/import flow (`.colors`), interacts with Plasma appearance stack and accent-color pipeline.
- **Risks:** Many untranslated newer strings (accent/wallpaper, frame contrast warnings, CLI help), plus fuzzy entries may expose mixed-language UI.
- **Study notes:** Review save/overwrite/read-only logic and accent-color precedence (`custom` vs `wallpaper` vs scheme).

## `sources/desktop/plasma-workspace/po/pa/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser (browser, mail, calendar, terminal, file manager, media apps, map, dialer).
- **Important symbols/config:** Component chooser classes (`componentchooser*.cpp`), app detail overlay (`ui/ComponentOverlay.qml`) including MIME compatibility and force-open actions.
- **Dependencies/integration:** Works with MIME associations and default handlers across categories; provides manual override paths.
- **Risks:** Some fuzzy/untranslated strings (calendar label/title texts) can degrade clarity; mismatch between advertised MIME support and forced associations is a UX hazard.
- **Study notes:** Inspect compatibility detection path that generates warning (“may not support all file types”).

## `sources/desktop/plasma-workspace/po/pa/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme selection, install/remove flows, launch-feedback dialog, and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), archive install errors in `kcmcursortheme.cpp`, CLI arguments/messages in `plasma-apply-cursortheme.cpp`, launch feedback settings in `LaunchFeedbackDialog.qml`.
- **Dependencies/integration:** Integrates with icon theme storage (`icons` dir), Plasma session restart semantics, and cursor-size availability reporting.
- **Risks:** Terminology transition from “cursor” to “pointer” is incomplete in translations (`fuzzy` entries), risking inconsistent UI language.
- **Study notes:** Verify restart-required messaging and size fallback behavior when requested size missing.

## `sources/desktop/plasma-workspace/po/pa/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme` CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), install/remove error messages in `kcm.cpp`, filtering and delete constraints in `ui/main.qml`.
- **Dependencies/integration:** Theme package import (`zip`, `tar.gz`, `tar.bz2`), ties into Plasma style selection and system/user theme permissions.
- **Risks:** Some modern tooltip strings are fuzzy/untranslated, especially delete restrictions; may cause partial English UI.
- **Study notes:** Confirm exact conditions for “cannot delete active/system-installed” and removal failure handling.

## `sources/desktop/plasma-workspace/po/pa/kcm_feedback.po`
- **Purpose:** Localization for User Feedback KCM (telemetry consent level and transparency text).
- **Important symbols/config:** `ui/main.qml` texts for central disablement, privacy explanation, sent-data preview.
- **Dependencies/integration:** Depends on KDE feedback framework and distro policy switches (“disabled centrally”).
- **Risks:** Privacy-policy link text changed; one newer string translated while earlier richer paragraph was modified—needs consistency check for legal/comms accuracy.
- **Study notes:** Validate that translated privacy messaging still matches current data categories shown in UI.

## `sources/desktop/plasma-workspace/po/pa/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM: font role selection, anti-aliasing, hinting, subpixel rendering, DPI forcing.
- **Important symbols/config:** `fontssettings.kcfg` font roles; `fontsaasettingsbase.kcfg` DPI-for-X11; rendering enums in `kxftconfig.cpp`; warnings and guidance in `ui/main.qml`.
- **Dependencies/integration:** X11-specific DPI override, Qt/fontconfig rendering settings, global scale guidance linkage.
- **Risks:** Many long explanatory tooltips newly added and translated inconsistently across eras; potential terminology drift around scaling vs DPI.
- **Study notes:** Cross-check that Punjabi labels for rendering modes (RGB/BGR/Vertical) remain technically unambiguous.

## `sources/desktop/plasma-workspace/po/pa/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM (install/get/remove/select icon theme).
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), install pipeline messages in `main.cpp`, UI delete restrictions and file-picker filters in `ui/main.qml`.
- **Dependencies/integration:** Theme archive parsing/install; integration with Plasma-wide icon theme resolution.
- **Risks:** Recent tooltip strings partly fuzzy/untranslated; PO revision date is older than POT, so translation lag is likely.
- **Study notes:** Verify plural/install-progress messages map correctly to multi-theme archive installs.

## `sources/desktop/plasma-workspace/po/pa/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool` CLI (apply/list global themes, day/night switching, snapshot current theme).
- **Important symbols/config:** `lookandfeelsettings.kcfg` keys for active/alternate themes and automatic switching policies; CLI options in `tool/lnftool.cpp`; rich QML flows for deletion, preview, save-current-theme, and apply-scope options.
- **Dependencies/integration:** Orchestrates multiple appearance subsystems (colors, style, icons, pointers, fonts, layout, splash, task switcher).
- **Risks:** Multiple newly introduced strings are untranslated (snapshot/save flow, some confirmations), reducing usability for Punjabi users.
- **Study notes:** Inspect automatic mode behavior with `--apply` and “keep automatic mode” flag interaction.

## `sources/desktop/plasma-workspace/po/pa/kcm_nightlight.po`
- **Purpose:** Localization for Night Light KCM (blue light filter schedule/mode and temperature controls).
- **Important symbols/config:** `ui/main.qml` switching modes (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders (`%1 K`), explanatory timeline text in `DayNightView.qml`.
- **Dependencies/integration:** Uses day/night cycle configuration and likely geolocation/sun-time backend.
- **Risks:** Some labels marked fuzzy; historical options removed/renamed, so stale translations could cause semantic mismatch.
- **Study notes:** Confirm Punjabi wording distinguishes “day light temperature” vs “night light temperature” clearly.

## `sources/desktop/plasma-workspace/po/pa/kcm_notifications.po`
- **Purpose:** Localization for Notifications KCM: global behavior, Do Not Disturb policies, popup positioning, per-app event settings.
- **Important symbols/config:** `kcm.cpp` action (`Toggle do not disturb`), source grouping in `sourcesmodel.cpp`, extensive controls in `ui/main.qml` and `ui/ApplicationConfiguration.qml`.
- **Dependencies/integration:** Depends on Plasma notification widget presence, task manager badges, app progress jobs, and per-event capabilities.
- **Risks:** Several newly changed labels are fuzzy; wording around “show in DND/history/popup” must remain precise to avoid policy confusion.
- **Study notes:** Validate per-app event fallback (“app does not support per-event config”) and custom popup-position UX.

## `sources/desktop/plasma-workspace/po/pa/kcm_regionandlang.po`
- **Purpose:** Localization for Region & Language KCM: language priority, locale categories, numeric/time/currency/address formats, binary unit dialects.
- **Important symbols/config:** Models/utilities in `binarydialectmodel.cpp`, `optionsmodel.cpp`, `localelistmodel.cpp`, language generation helpers (`localegeneratorubuntu.cpp`, `localegenhelper.cpp`), UI pages for advanced language selection and per-category locale override.
- **Dependencies/integration:** Interacts with system locale tools (`localectl`, `locale-gen`, Ubuntu `check-language-support`) and package installation workflow.
- **Risks:** High complexity/error-surface; untranslated “Inherit Language” and several new helper messages can leave mixed-language recovery/error UI.
- **Study notes:** This file is key for distro-specific behavior; inspect privilege/escalation and failure messaging paths carefully.

## `sources/desktop/plasma-workspace/po/pa/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM, including install-from-archive and sound preview.
- **Important symbols/config:** Fallback theme metadata in `kcm_soundtheme.cpp`; install error/status pipeline; UI toggles (`Enable notification sounds`) and preview actions in `ui/main.qml`.
- **Dependencies/integration:** Uses freedesktop sound-theme inheritance and archive import (`tar.*`, `zip`).
- **Risks:** Many status strings currently empty (`msgstr ""`), so install outcomes may appear untranslated.
- **Study notes:** Validate plural handling for multi-theme archive installs and missing-sound fallback messaging.

## `sources/desktop/plasma-workspace/po/pa/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt widget style + GTK style integration + icon/toolbar text behavior).
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes), GTK theme install/preview page, style configuration dialog messages.
- **Dependencies/integration:** Bridges KDE/Qt style with GNOME/GTK theme selection and theme archive installation.
- **Risks:** Style-load/apply failure messages are critical and translated; some older obsolete blocks indicate major UI migration from QWidget to QML.
- **Study notes:** Check whether GTK2/GTK3/GTK4 handling is unified in current code despite legacy message history.

## `sources/desktop/plasma-workspace/po/pa/kcm_users.po`
- **Purpose:** Localization for Users KCM: account management, avatar selection/cropping, password changes, fingerprint enrollment/auth setup.
- **Important symbols/config:** Fingerprint status/error mapping in `fingerprintmodel.cpp`; user CRUD and save errors in `user.cpp`; extensive QML flows (`CreateUser`, `UserDetailsPage`, `FingerprintDialog`, `PicturesSheet`).
- **Dependencies/integration:** Depends on system user management backend, fingerprint stack, image processing, and KWallet password-change suggestion flow.
- **Risks:** Security-sensitive UX text must be exact; newly added caution/tooltips about deleting logged-in users and admin constraints should be checked for translation clarity.
- **Study notes:** Prioritize reviewing irreversible/destructive action dialogs and authentication edge cases.

## `sources/desktop/plasma-workspace/po/pa/kcminit.po`
- **Purpose:** Localization for `kcminit` command-line startup initializer for control modules.
- **Important symbols/config:** CLI description and options in `main.cpp` (`list startup modules`, `module to run`).
- **Dependencies/integration:** Runs early-session KCM init routines.
- **Risks:** Translation is very old (2008) while POT is modern; likely stale terminology and missing newer strings.
- **Study notes:** Good candidate for freshness audit due to large metadata age gap.

## `sources/desktop/plasma-workspace/po/pa/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device notifications (display/USB connect-disconnect events).
- **Important symbols/config:** Notification titles/messages in `devicenotifications.cpp` (`Display Detected/Removed`, `USB Device Detected/Removed`, `%1 has been connected/disconnected`).
- **Dependencies/integration:** Hooks hardware event detection to Plasma notification system.
- **Risks:** Event wording must stay consistent (“connected/disconnected” vs older “plugged in/went away”) to avoid ambiguity.
- **Study notes:** Verify generic fallback messages when device name is unavailable.

## `sources/desktop/plasma-workspace/po/pa/kded_geotimezoned.po`
- **Purpose:** Localization for geo-timezone KDED module OSD and refresh/error messages.
- **Important symbols/config:** `geotimezonemodule.cpp` OSD strings (`Time zone changed to %1`, `Clock changed to ...`), refresh-state and invalid-timezone errors.
- **Dependencies/integration:** Integrates geolocation-derived timezone updates with system clock/timezone adjustment and on-screen display.
- **Risks:** Very new file; short OSD strings are user-visible and need concise correctness; invalid-zone handling text should remain clear.
- **Study notes:** Check concurrency guard path (“refresh already in progress”) and when no timezone result is produced.

