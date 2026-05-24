# Research: sources/desktop/plasma-workspace/po/it/kded_devicenotifications.po

Source group: `group-012855-75bec00af335`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/it/freespacenotifier.po`
- **Purpose:** Italian localization for Plasma’s low-disk-space notifier UI, config text, and notification messages.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`), actions like “Open in Filelight/File Manager”.
- **Dependencies:** Tied to `freespacenotifier.cpp`, `module.cpp`, `.ui` prefs, KDE i18n pipeline (`kde-format`).
- **Integration role:** Supplies user-facing text for warning thresholds and remediation actions in disk-space alerts.
- **Risks:** Threshold wording could be misread (AND logic in explanatory text); legacy obsolete strings indicate behavior history drift.
- **Study notes:** Compare live behavior with phrasing around root/home/partition-specific alerts and verify translated action labels match current UI.

## `sources/desktop/plasma-workspace/po/it/kcm_autostart.po`
- **Purpose:** Italian localization for the Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL, file exists/readable/executable), states in `unit.cpp` (“Running”, “Failed”), QML actions (`Add New`, `Login Script`, `Logout Script`).
- **Dependencies:** systemd unit status/log retrieval, QML UI (`ui/main.qml`, `ui/entry.qml`), journal access.
- **Integration role:** Drives UX for creating/managing startup entries and reading runtime status/logs.
- **Risks:** Status/log wording must stay precise for troubleshooting; executable requirement messages are high-impact for user success.
- **Study notes:** Validate category names and “Pre-startup Scripts” translation consistency with actual behavior.

## `sources/desktop/plasma-workspace/po/it/kcm_colors.po`
- **Purpose:** Italian localization for color-scheme KCM, editor tool, and CLI apply utility.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper` (`colorssettings.kcfg`); extensive editor UI labels and disabled/inactive effects controls.
- **Dependencies:** KCM + editor binaries (`kcolorschemeeditor`, `plasma-apply-colorscheme`), `.ui` previews, QML front-end.
- **Integration role:** Covers full color workflow: listing schemes, editing roles/effects, installing/importing, applying scheme/accent color.
- **Risks:** Very large string surface increases inconsistency risk; nuanced terms (accent/tint/contrast/active/inactive) can confuse if inconsistent.
- **Study notes:** Prioritize QA for terminology coherence across KCM, editor tabs, and CLI messages.

## `sources/desktop/plasma-workspace/po/it/kcm_componentchooser.po`
- **Purpose:** Italian localization for default-app chooser (browser, mail, file manager, terminal, media, map, etc.).
- **Important symbols/config:** Component chooser classes per app type, MIME-association warnings, manual configuration actions.
- **Dependencies:** QML overlay/details pages, MIME association metadata, component-specific chooser backends.
- **Integration role:** User guidance for assigning default handlers and handling incomplete MIME support.
- **Risks:** Ambiguity around “force open all” operations may cause unintended global association changes.
- **Study notes:** Check clarity of warning text when chosen app lacks advertised MIME support.

## `sources/desktop/plasma-workspace/po/it/kcm_cursortheme.po`
- **Purpose:** Italian localization for cursor theme KCM, launch feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize` (`cursorthemesettings.kcfg`), install/remove/overwrite flow, launch feedback timeout strings.
- **Dependencies:** theme archive validation/extraction, xcursor size availability, QML UI + CLI tool.
- **Integration role:** Manages pointer theme selection, installation, deletion protections, and launch animation settings.
- **Risks:** Restart-required messaging is critical; archive/theme-vs-icon wording should remain accurate to avoid confusion.
- **Study notes:** Verify install error strings distinguish cursor themes from generic icon themes cleanly.

## `sources/desktop/plasma-workspace/po/it/kcm_desktoptheme.po`
- **Purpose:** Italian localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `name` in `desktopthemesettings.kcfg`; install/remove/apply/list theme flows.
- **Dependencies:** KCM backend (`kcm.cpp`), `plasma-apply-desktoptheme`, QML theme browser.
- **Integration role:** User-facing layer for theme lifecycle and session-level application.
- **Risks:** “Theme installation failed” generic wording may hide root cause; deletion guard strings are safety-critical.
- **Study notes:** Confirm translations differentiate Plasma Style from Global Theme in user mental model.

## `sources/desktop/plasma-workspace/po/it/kcm_feedback.po`
- **Purpose:** Italian localization for telemetry/user-feedback KCM.
- **Important symbols/config:** centralized-disable notice, privacy explanation, “View sent data”.
- **Dependencies:** QML-only settings UI; backend policy toggle likely external.
- **Integration role:** Communicates consent model and transparency for anonymous usage reporting.
- **Risks:** Privacy wording must be exact; mistranslation can create trust/compliance issues.
- **Study notes:** Review legal/privacy tone consistency with KDE policy pages.

## `sources/desktop/plasma-workspace/po/it/kcm_fonts.po`
- **Purpose:** Italian localization for fonts KCM (font roles, anti-aliasing, subpixel rendering, hinting, DPI).
- **Important symbols/config:** `forceFontDPI`, font-role keys (`font`, `fixed`, `smallestReadableFont`, etc.), subpixel/hinting enums from `kxftconfig.cpp`.
- **Dependencies:** X11 DPI behavior, QML UI, fontconfig/Xft-related backend semantics.
- **Integration role:** Guides users through typography/accessibility/rendering-quality controls.
- **Risks:** DPI and scaling guidance is high-impact; incorrect nuance can lead to unusable UI.
- **Study notes:** Validate technical accuracy of subpixel/hinting help text and warnings around very small/large fonts.

## `sources/desktop/plasma-workspace/po/it/kcm_icons.po`
- **Purpose:** Italian localization for icon-theme KCM.
- **Important symbols/config:** `Theme` (`iconssettingsbase.kcfg`), archive install status, multi-theme install progress messages, deletion protections.
- **Dependencies:** archive extraction/install backend, QML theme list and file picker.
- **Integration role:** Supports icon theme selection/installation/removal UX.
- **Risks:** Partial-install warning must stay clear to prevent false confidence.
- **Study notes:** Check “system-installed theme cannot be deleted” messages remain consistent with permissions model.

## `sources/desktop/plasma-workspace/po/it/kcm_lookandfeel.po`
- **Purpose:** Italian localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, `automaticLookAndFeel`, idle-based switching; snapshot/create-theme UI.
- **Dependencies:** global theme package metadata, day/night cycle config, layout reset behavior, CLI options (`--apply`, list, reset layout).
- **Integration role:** Orchestrates cross-KCM appearance bundles and optional day/night automation.
- **Risks:** Applying layout is destructive (desktops/panels/widgets reset); wording must strongly warn.
- **Study notes:** Verify “automatic mode disabled by apply” and preserve-mode option text are unambiguous.

## `sources/desktop/plasma-workspace/po/it/kcm_nightlight.po`
- **Purpose:** Italian localization for Night Light (blue light filter) KCM.
- **Important symbols/config:** switching modes (always on/off, sunrise/sunset), day/night temperature sliders (Kelvin), transition description strings.
- **Dependencies:** QML controls and time-cycle provider.
- **Integration role:** Exposes color-temperature scheduling and preview semantics to users.
- **Risks:** Time transition phrasing must be precise to avoid schedule misunderstanding.
- **Study notes:** Ensure “Cool (no filter)” vs “Warm” translation conveys filter intensity correctly.

## `sources/desktop/plasma-workspace/po/it/kcm_nighttime.po`
- **Purpose:** Italian localization for shared day-night cycle configuration (used by Night Light/dynamic wallpaper).
- **Important symbols/config:** location-based vs custom sunrise/sunset, transition duration, GeoClue service explanation, manual lat/long inputs.
- **Dependencies:** geolocation services, sun-path computation, map interaction UI.
- **Integration role:** Central timing source for time-aware features.
- **Risks:** Geolocation/privacy text must be clear; polar day/night fallback guidance is critical.
- **Study notes:** Validate map interaction strings for touch vs mouse and edge-case messaging reliability.

## `sources/desktop/plasma-workspace/po/it/kcm_notifications.po`
- **Purpose:** Italian localization for notifications KCM (global and per-application behavior).
- **Important symbols/config:** Do Not Disturb auto-enable conditions, popup policy/location/timeout, app-event sound/popup toggles, badges/history controls.
- **Dependencies:** notification plasmoid availability, source models, per-app event configuration backend.
- **Integration role:** Governs interruption policy and visibility pipeline across Plasma notifications.
- **Risks:** Misleading wording in DND exceptions (critical/low-priority) can cause missed alerts.
- **Study notes:** Check consistency between global settings and per-app overrides wording.

## `sources/desktop/plasma-workspace/po/it/kcm_regionandlang.po`
- **Purpose:** Italian localization for locale/language/format KCM.
- **Important symbols/config:** language ordering, locale categories (numbers/time/currency/etc.), binary dialects (IEC/JEDEC/Metric), locale generation/install errors.
- **Dependencies:** `localectl`, `locale-gen`, distro helpers (`check-language-support`), Geo/format example generators, QML selection pages.
- **Integration role:** Front-end for language stack and per-category regional formats, plus locale provisioning flow.
- **Risks:** This is operationally sensitive: bad translations around locale generation/errors can block setup.
- **Study notes:** Verify technical terms (IEC/JEDEC, system default C locale) and caution text about English fallback behavior.

## `sources/desktop/plasma-workspace/po/it/kcm_soundtheme.po`
- **Purpose:** Italian localization for sound-theme KCM.
- **Important symbols/config:** fallback “FreeDesktop” theme metadata, archive install statuses, “Enable notification sounds”, preview actions.
- **Dependencies:** archive handling, theme inheritance metadata, sound preview playback.
- **Integration role:** Enables selection and testing of system sound themes.
- **Risks:** Preview failure messaging should include actionable error context; plural install success must remain correct.
- **Study notes:** Confirm fallback/inheritance phrasing is clear when sounds are missing in selected theme.

## `sources/desktop/plasma-workspace/po/it/kcm_style.po`
- **Purpose:** Italian localization for Qt application style KCM plus GTK style bridge.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label style options.
- **Dependencies:** style plugin config dialogs, GTK theme archive install flow, QML control pages.
- **Integration role:** Controls widget style and cross-toolkit appearance alignment (Qt + GTK).
- **Risks:** Style apply failure and config-dialog load errors are key troubleshooting points.
- **Study notes:** Verify toolbar label option translations (“None/Text only/Beside/Below”) match visual behavior.

## `sources/desktop/plasma-workspace/po/it/kcm_users.po`
- **Purpose:** Italian localization for user management KCM (accounts, passwords, avatars, fingerprint enrollment).
- **Important symbols/config:** account type (Standard/Administrator), delete-user safety paths, fingerprint enrollment feedback/error states, KWallet password sync prompt.
- **Dependencies:** user backend permissions/polkit, fingerprint stack, image crop/resize paths, QML multi-dialog flow.
- **Integration role:** High-privilege user/admin UX for identity and auth management.
- **Risks:** Security-critical messaging (deletion, admin demotion constraints, fingerprint status) must be exact; typo-like strings should be reviewed.
- **Study notes:** Prioritize QA on destructive actions and logged-in-user edge cases.

## `sources/desktop/plasma-workspace/po/it/kcm_wallpaper.po`
- **Purpose:** Italian localization for wallpaper KCM.
- **Important symbols/config:** wallpaper type selector, “Set for all screens”, plugin acquisition action.
- **Dependencies:** wallpaper plugin system and QML front-end.
- **Integration role:** Minimal text layer for selecting wallpaper mode and sourcing plugins.
- **Risks:** Small file but high-visibility labels; ambiguity in multi-screen scope could confuse users.
- **Study notes:** Confirm “for all screens” behavior wording against per-screen editing UX.

## `sources/desktop/plasma-workspace/po/it/kcminit.po`
- **Purpose:** Italian localization for `kcminit` startup initialization utility.
- **Important symbols/config:** CLI help for listing startup-run modules and running a specific module.
- **Dependencies:** `main.cpp` command-line argument parser, control-module startup hooks.
- **Integration role:** Diagnostic/operational CLI text for startup module initialization.
- **Risks:** Very old PO revision compared to recent POT suggests potential stale terminology.
- **Study notes:** Good candidate for refresh pass due to age and translator metadata drift.

## `sources/desktop/plasma-workspace/po/it/kded_devicenotifications.po`
- **Purpose:** Italian localization for KDED device connection/disconnection notifications.
- **Important symbols/config:** display and USB attach/detach titles/bodies, optional device-name interpolation.
- **Dependencies:** hardware event monitoring in `devicenotifications.cpp`, Plasma notification service.
- **Integration role:** Real-time UX feedback for hardware topology changes.
- **Risks:** At least one visible mistranslation risk (“display disconnected” body appears to mention user disconnection).
- **Study notes:** Run linguistic QA on attach/detach symmetry and device-type specificity.

## `sources/desktop/plasma-workspace/po/it/kded_donationmessage.po`
- **Purpose:** Italian localization for KDE donation reminder notification.
- **Important symbols/config:** notification title/body and two action buttons (`Donate…`, `No Thanks`).
- **Dependencies:** KDED notification module scheduling/trigger.
- **Integration role:** Non-critical engagement messaging with short CTA labels.
- **Risks:** CTA brevity matters for notification layout; tone should remain polite and non-coercive.
- **Study notes:** Check consistency with KDE fundraising terminology used elsewhere.

## `sources/desktop/plasma-workspace/po/it/kded_geotimezoned.po`
- **Purpose:** Italian localization for geolocation-based timezone daemon notifications/status.
- **Important symbols/config:** OSD strings for timezone/clock changes and refresh/state errors.
- **Dependencies:** geolocation provider + timezone resolver + system clock integration.
- **Integration role:** User-visible confirmation and error surfacing for automatic timezone updates.
- **Risks:** Timezone/time-change wording must be very clear to avoid trust issues in clock behavior.
- **Study notes:** Validate short OSD phrasing and error specificity (“invalid timezone”, “refresh already in progress”).

