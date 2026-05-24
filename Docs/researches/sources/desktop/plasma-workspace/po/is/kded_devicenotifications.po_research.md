# Research: sources/desktop/plasma-workspace/po/is/kded_devicenotifications.po

Source group: `group-012852-47e39b19ee01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/is/freespacenotifier.po`
- **Purpose:** Icelandic translations for Plasma free-space warnings and its config UI.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; actions like “Open in Filelight/File Manager”; partition warning strings with `%1/%2/%3`.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, `.ui`; KDE i18n/gettext runtime.
- **Integration role:** Localizes low-disk-space notifier text, settings labels, and notification actions.
- **Risks/study notes:** Placeholder correctness is critical in warning sentences; includes obsolete legacy strings showing behavior evolution.

### `sources/desktop/plasma-workspace/po/is/kcm_autostart.po`
- **Purpose:** Icelandic localization for Session Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** File validation errors (`not absolute url`, `not readable`), unit states (`Running/Failed`), add/remove actions, categories (Applications/Login/Pre-startup/Logout Scripts).
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, QML pages (`ui/main.qml`, `ui/entry.qml`), systemd journal integration.
- **Integration role:** Provides all end-user text for autostart management and status/log UI.
- **Risks/study notes:** Many accessibility/context strings (`@action`, `@label`) should keep intent precise; numerous obsolete fuzzy entries indicate active UX churn.

### `sources/desktop/plasma-workspace/po/is/kcm_colors.po`
- **Purpose:** Icelandic translations for Colors KCM, scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`; editor tabs/options for disabled/inactive effects; import/install/save/overwrite flows.
- **Dependencies:** `colors.cpp`, editor sources/UI (`scmeditor*`, `preview.ui`, `setpreview.ui`), CLI tool.
- **Integration role:** Localizes both GUI and command-line color scheme operations, including advanced editing semantics.
- **Risks/study notes:** Very high placeholder/context density; terminology consistency (accent/tint/contrast/inactive) is key to avoid UX confusion.

### `sources/desktop/plasma-workspace/po/is/kcm_componentchooser.po`
- **Purpose:** Icelandic text for choosing default apps by category (browser, mail, PDF, terminal, etc.).
- **Important symbols/config:** Per-component “Select default …” labels; MIME-association mismatch warning/detail/force actions.
- **Dependencies:** component chooser C++ classes and QML (`ComponentOverlay.qml`, `main.qml`).
- **Integration role:** Drives localized default-application selection and MIME remediation dialogs.
- **Risks/study notes:** “Force/Open all in %1” semantics must remain unambiguous; many historical obsolete strings from legacy component chooser UX.

### `sources/desktop/plasma-workspace/po/is/kcm_cursortheme.po`
- **Purpose:** Icelandic localization for cursor theme KCM and cursor launch-feedback settings.
- **Important symbols/config:** `cursorTheme`, `cursorSize`; archive install/overwrite/remove flow; CLI `plasma-apply-cursortheme` list/apply/size options.
- **Dependencies:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, QML dialogs, `xcursortheme.cpp`.
- **Integration role:** Localizes pointer theme management plus launch animation feedback settings.
- **Risks/study notes:** Restart-required messages appear in multiple paths; theme vs icon wording must stay coherent.

### `sources/desktop/plasma-workspace/po/is/kcm_desktoptheme.po`
- **Purpose:** Icelandic translations for Plasma Style (desktop theme) KCM and CLI apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` `name`; install/remove failures; filters (all/light/dark/color-scheme-compatible); “Follows color scheme”.
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`.
- **Integration role:** Localized install/select/remove workflow for Plasma styles.
- **Risks/study notes:** Must distinguish “theme” vs “Plasma style” clearly; delete restrictions are policy-critical strings.

### `sources/desktop/plasma-workspace/po/is/kcm_feedback.po`
- **Purpose:** Icelandic text for User Feedback KCM.
- **Important symbols/config:** Central-disable notice, privacy explanation, links to policy, “View sent data”.
- **Dependencies:** `ui/main.qml`; KDE telemetry framework integration.
- **Integration role:** Communicates consent/privacy and what data is sent.
- **Risks/study notes:** Privacy wording must remain exact and trust-preserving.

### `sources/desktop/plasma-workspace/po/is/kcm_fonts.po`
- **Purpose:** Icelandic localization for Fonts KCM (font roles, AA, subpixel, hinting, DPI).
- **Important symbols/config:** `forceFontDPI`, font role keys (`font`, `fixed`, `menuFont`, etc.); subpixel modes (RGB/BGR/vertical); hinting levels.
- **Dependencies:** `fontssettings.kcfg`, `fontsaasettingsbase.kcfg`, `kxftconfig.cpp`, QML UI.
- **Integration role:** Localizes advanced text-rendering controls and warnings.
- **Risks/study notes:** Technical tooltip text is dense; incorrect translation can mislead system-wide rendering choices.

### `sources/desktop/plasma-workspace/po/is/kcm_icons.po`
- **Purpose:** Icelandic text for icon theme management KCM.
- **Important symbols/config:** current `Theme` setting; archive download/install/open/remove constraints.
- **Dependencies:** `iconssettingsbase.kcfg`, `main.cpp`, `ui/main.qml`.
- **Integration role:** Localizes icon-theme install/select/delete flow.
- **Risks/study notes:** Partial-install warning is operationally important; must preserve nuance that install may be incomplete.

### `sources/desktop/plasma-workspace/po/is/kcm_lookandfeel.po`
- **Purpose:** Icelandic localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, day/night auto-switch (`automaticLookAndFeel*`), idle interval, apply/reset layout options, snapshot/save theme flow.
- **Dependencies:** `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, multiple QML pages.
- **Integration role:** Localizes high-impact global theme application including selective apply controls.
- **Risks/study notes:** Warnings about layout replacement are destructive-path critical; light/dark auto-switch semantics must stay clear.

### `sources/desktop/plasma-workspace/po/is/kcm_nightlight.po`
- **Purpose:** Icelandic text for Night Light (blue light filter) controls.
- **Important symbols/config:** switching modes (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders in Kelvin, transition status sentences.
- **Dependencies:** `ui/main.qml`, `ui/DayNightView.qml`.
- **Integration role:** Localizes runtime schedule and temperature configuration messaging.
- **Risks/study notes:** Time placeholders `%1/%2` must remain accurate in explanatory strings.

### `sources/desktop/plasma-workspace/po/is/kcm_nighttime.po`
- **Purpose:** Icelandic localization for day-night cycle source/settings shared by time-based features.
- **Important symbols/config:** source mode (device location vs custom times), sunrise/sunset, transition duration, auto/manual location, latitude/longitude, polar-day/night errors.
- **Dependencies:** QML (`main.qml`, `SunPath.qml`, `WorldMap.qml`, `TimeField.qml`), geolocation service strings.
- **Integration role:** Supplies common scheduling UI text used by Night Light/dynamic wallpaper workflows.
- **Risks/study notes:** Geolocation privacy copy and polar edge-case messages are behavior-defining.

### `sources/desktop/plasma-workspace/po/is/kcm_notifications.po`
- **Purpose:** Icelandic text for notifications KCM (system + per-app).
- **Important symbols/config:** DND toggles/auto-enable rules, popup behavior/location/timeout, history/badges/progress visibility, per-event sound/popup controls.
- **Dependencies:** `kcm.cpp`, `sourcesmodel.cpp`, QML pages (`main`, `ApplicationConfiguration`, `SourcesPage`).
- **Integration role:** Localizes comprehensive notification policy configuration.
- **Risks/study notes:** Distinguishing “show in DND” vs normal popup/history visibility is subtle and easy to mistranslate.

### `sources/desktop/plasma-workspace/po/is/kcm_regionandlang.po`
- **Purpose:** Icelandic localization for region/language and locale formatting KCM.
- **Important symbols/config:** language ordering/add/remove flow, locale category overrides (numbers/time/currency/etc.), binary dialects (IEC/JEDEC/SI), locale generation/install errors.
- **Dependencies:** multiple C++ models (`optionsmodel`, `localelistmodel`, `localegenhelper`, Ubuntu-specific generator) and QML pages.
- **Integration role:** Localizes system locale selection, formatting previews, and support-package generation status.
- **Risks/study notes:** Highly technical/system-level messages; command names and error details must remain exact for troubleshooting.

### `sources/desktop/plasma-workspace/po/is/kcm_soundtheme.po`
- **Purpose:** Icelandic text for sound theme KCM.
- **Important symbols/config:** fallback theme metadata (`FreeDesktop`), archive install result statuses, enable notification sounds toggle, preview actions/errors.
- **Dependencies:** `kcm_soundtheme.cpp`, `ui/main.qml`.
- **Integration role:** Localizes sound theme selection, install, inheritance display, and sample playback.
- **Risks/study notes:** Preview failure messages should stay diagnostic; plural handling for “theme(s) installed” is implemented.

### `sources/desktop/plasma-workspace/po/is/kcm_style.po`
- **Purpose:** Icelandic localization for application style KCM and GTK style bridge.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label style keys; GTK theme archive validation/install.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, `styleconfdialog.cpp`, QML pages and preview UI.
- **Integration role:** Localizes Qt style selection and GNOME/GTK style interoperability settings.
- **Risks/study notes:** Older PO revision vs newer POT suggests potential untranslated/new strings risk.

### `sources/desktop/plasma-workspace/po/is/kcm_users.po`
- **Purpose:** Icelandic text for user account management KCM.
- **Important symbols/config:** create/edit/delete user, account type, password flows, avatar management, fingerprint enrollment/errors, wallet-password prompt.
- **Dependencies:** C++ models (`user`, `usermodel`, `fingerprintmodel`) and many QML dialogs/pages.
- **Integration role:** Localizes identity/security-critical account administration UX.
- **Risks/study notes:** Security-sensitive wording (admin rights, deletion consequences, logged-in constraints) must be precise; many hardware-specific fingerprint feedback strings.

### `sources/desktop/plasma-workspace/po/is/kcm_wallpaper.po`
- **Purpose:** Icelandic localization for wallpaper KCM.
- **Important symbols/config:** “Set for all screens”, wallpaper type selector, plugin acquisition action.
- **Dependencies:** `ui/main.qml` (plugin-driven wallpaper modules).
- **Integration role:** Provides core shell strings around wallpaper plugin selection.
- **Risks/study notes:** Small file but central entry point; plugin wording should match broader KDE plugin terminology.

### `sources/desktop/plasma-workspace/po/is/kcminit.po`
- **Purpose:** Icelandic translations for `kcminit` startup initializer CLI/help text.
- **Important symbols/config:** app description, startup module listing option, specific module run argument.
- **Dependencies:** `main.cpp` of kcminit.
- **Integration role:** Localizes startup-control-module initialization tool output.
- **Risks/study notes:** Very old PO revision (2016) against 2025 POT implies likely stale coverage.

### `sources/desktop/plasma-workspace/po/is/kded_devicenotifications.po`
- **Purpose:** Icelandic text for device connect/disconnect notifications daemon.
- **Important symbols/config:** titles/bodies for display and USB add/remove events; optional `%1` device name.
- **Dependencies:** `devicenotifications.cpp` (KDED module).
- **Integration role:** Localizes runtime hardware event notifications shown by Plasma.
- **Risks/study notes:** Generic fallback vs named device messages should remain consistent and non-alarming.

### `sources/desktop/plasma-workspace/po/is/kded_donationmessage.po`
- **Purpose:** Icelandic localization for KDE donation reminder notification.
- **Important symbols/config:** notification title/body and short CTA buttons (“Donate…”, “No Thanks”).
- **Dependencies:** `donationmessage.cpp` KDED module.
- **Integration role:** User-facing fundraising prompt localization.
- **Risks/study notes:** CTA brevity and tone are intentionally concise; translation should preserve that.

### `sources/desktop/plasma-workspace/po/is/kded_geotimezoned.po`
- **Purpose:** Icelandic text for geolocation-based timezone daemon notifications/status.
- **Important symbols/config:** OSD strings for timezone/clock change, refresh-in-progress, invalid timezone error.
- **Dependencies:** `geotimezonemodule.cpp`.
- **Integration role:** Localizes automatic timezone update feedback and error states.
- **Risks/study notes:** Time/zone placeholders `%1/%2` are operationally important; extra spacing typo appears in one error string source context.

