# Research: sources/desktop/plasma-workspace/po/lt/kded_devicenotifications.po

Source group: `group-012890-2a803c37c715`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/lt/freespacenotifier.po`
- **Purpose:** Lithuanian UI strings for Plasma free-space warning/notification module and its settings dialog.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`); actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies/integration:** Bound to C++ (`freespacenotifier.cpp`, `module.cpp`) and Qt UI (`freespacenotifier_prefs_base.ui`); consumed by KDE i18n at runtime.
- **Risks/study notes:** Threshold semantics are AND-based in explanatory text; placeholder strings (`%1/%2/%3`) in partition warnings must stay format-safe.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_autostart.po`
- **Purpose:** Lithuanian localization for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL, exists, readable), unit states in `unit.cpp` (Running/Failed/etc.), QML actions for Add/Remove/Start/Stop and script selection.
- **Dependencies/integration:** Uses QML UI (`ui/main.qml`, `ui/entry.qml`), systemd unit control/status, journal log loading.
- **Risks/study notes:** Many accessibility/context strings (`@action`, `@label`) and placeholders must remain consistent; executable-file requirement messaging is key behavior clue.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_colors.po`
- **Purpose:** Localization for Colors KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; install/copy errors; editor tabs/options/effects.
- **Dependencies/integration:** Ties to C++ editor/CLI, many `.ui` previews/tooltips, and color-set taxonomy (`View`, `Window`, `Selection`, etc.).
- **Risks/study notes:** Heavy use of technical color-role vocabulary and KUIT markup; CLI messages with `%1/%2` and URL text must preserve exact placeholders.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_componentchooser.po`
- **Purpose:** Strings for default-application chooser KCM across Internet/Multimedia/Documents/Utilities categories.
- **Important symbols/config:** Component chooser classes for browser/email/file manager/terminal/PDF/map/etc.; MIME support mismatch and force-association actions in overlay.
- **Dependencies/integration:** QML screens (`main.qml`, `ComponentOverlay.qml`) plus backend component chooser classes.
- **Risks/study notes:** MIME-type diagnostics and “force open all in %1” operations are high-impact; wording must avoid ambiguity in reassignment actions.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_cursortheme.po`
- **Purpose:** Localization for cursor-theme KCM, launch feedback dialog, and `plasma-apply-cursortheme` tool.
- **Important symbols/config:** `cursorTheme`, `cursorSize`; launch feedback timeouts (`cursorTimeout`, `taskbarTimeout`); install/overwrite/remove theme flows.
- **Dependencies/integration:** C++ install/apply logic, QML management UI, XCursor theme size availability messaging.
- **Risks/study notes:** Restart-required wording appears in multiple paths; available-size fallback messages and pluralized seconds are behavior-critical.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_desktoptheme.po`
- **Purpose:** Strings for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name`; install/remove success/failure and filters (all/light/dark/color-scheme-compatible).
- **Dependencies/integration:** C++ backend (`kcm.cpp`, CLI tool) + QML UI (`ui/main.qml`).
- **Risks/study notes:** Removal restrictions (active/system-installed themes) must be clear; CLI `%1/%2` diagnostics are user-facing and script-relevant.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_feedback.po`
- **Purpose:** Localization for User Feedback privacy/telemetry settings page.
- **Important symbols/config:** Central disable notice, privacy-policy link text, “The following information will be sent”, “View sent data”.
- **Dependencies/integration:** QML-only UI surface (`ui/main.qml`) for telemetry consent level visualization.
- **Risks/study notes:** Privacy wording is sensitive; anonymity and data-collection guarantees must stay exact.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_fonts.po`
- **Purpose:** Strings for Fonts KCM (font roles, anti-aliasing, subpixel rendering, hinting, DPI).
- **Important symbols/config:** `forceFontDPI`, `font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`; subpixel/hinting enum labels.
- **Dependencies/integration:** C++ config enums (`kxftconfig.cpp`) + QML controls/warnings/tooltips.
- **Risks/study notes:** Technical guidance text is long and nuanced; wrong wording can mislead scaling/DPI decisions and X11-specific behavior.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_icons.po`
- **Purpose:** Localization for icon-theme KCM install/select/remove workflow.
- **Important symbols/config:** Current icon theme key (`Theme`), archive validation/install progress messages, remove constraints.
- **Dependencies/integration:** C++ installer (`main.cpp`) + QML management UI.
- **Risks/study notes:** Archive error clarity matters; distinction between active/system-installed/user themes must be preserved.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_lookandfeel.po`
- **Purpose:** Strings for Global Theme KCM, day/night auto switching, snapshot/save-current-theme, and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, `defaultLightLookAndFeel`, `defaultDarkLookAndFeel`, `automaticLookAndFeel`, idle interval; apply options (appearance/layout subsets).
- **Dependencies/integration:** Backend tool (`tool/lnftool.cpp`) + rich QML dialogs (selectors, deletion, snapshot, options).
- **Risks/study notes:** Applying layout can delete current desktop/panel/widget setup; warnings must stay explicit.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue light filter) mode and temperature controls.
- **Important symbols/config:** Switching modes (always off/on/sunrise-sunset), day/night temperature sliders in Kelvin.
- **Dependencies/integration:** QML (`ui/main.qml`, `DayNightView.qml`) connected to compositor/display color pipeline.
- **Risks/study notes:** Time-transition sentences with `%1/%2` must remain precise; temperature labels (“Cool/Warm”) are UX anchors.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_nighttime.po`
- **Purpose:** Strings for shared day-night cycle configuration used by time-based features.
- **Important symbols/config:** Source of sunrise/sunset times (device location vs custom), manual latitude/longitude, transition duration.
- **Dependencies/integration:** QML components (`SunPath.qml`, `WorldMap.qml`) and location service integration (`GeoClue2` text).
- **Risks/study notes:** Polar day/night edge-case messages are important correctness indicators; map interaction text must handle touch vs mouse contexts.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_notifications.po`
- **Purpose:** Localization for Notifications KCM: Do Not Disturb, popups, history, badges, app-specific event rules.
- **Important symbols/config:** DND auto-triggers (mirroring/screen sharing/fullscreen), popup timeout/location, per-app event controls (popup/sound/history).
- **Dependencies/integration:** C++ KCM/backend model + QML pages (`main.qml`, `SourcesPage.qml`, `ApplicationConfiguration.qml`).
- **Risks/study notes:** Behavior toggles are combinatorial; wording must clearly distinguish global vs app-level settings and DND exceptions (critical/low priority).

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_regionandlang.po`
- **Purpose:** Localization for region/language KCM including locale categories and language ordering.
- **Important symbols/config:** Models for binary dialects (IEC/JEDEC/Metric), options categories (numbers/time/currency/address/etc.), locale generation/install errors.
- **Dependencies/integration:** C++ locale models/helpers (`localectl`, `locale-gen`, Ubuntu language package helper) + QML editors.
- **Risks/study notes:** Highly technical and system-impacting; messages around missing locale support, auth failures, and generated files must stay exact.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_soundtheme.po`
- **Purpose:** Strings for selecting/installing sound themes and previewing event sounds.
- **Important symbols/config:** Fallback “FreeDesktop” theme metadata, notification-sounds enable toggle, archive validation/install statuses.
- **Dependencies/integration:** C++ install/preview backend + QML list/preview UI.
- **Risks/study notes:** Pluralized install success and missing-sound fallback messages are easy to mistranslate; `%1/%2` in error lines are diagnostic-critical.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_style.po`
- **Purpose:** Localization for application widget style KCM, GTK style bridge, and icon/toolbar display options.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes; GTK archive validation/install prompts.
- **Dependencies/integration:** C++ style backend and dialogs + QML pages (`main.qml`, `GtkStylePage.qml`, `EffectSettingsPopup.qml`).
- **Risks/study notes:** Style-application failure text (`Failed to apply selected style`) is key troubleshooting surface; toolbar label mode terms must stay distinct.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_users.po`
- **Purpose:** Strings for user account management KCM: create/delete users, avatar, passwords, fingerprint enrollment.
- **Important symbols/config:** Account type (Standard/Administrator), logged-in-user deletion safeguards, KWallet password sync prompt, fingerprint error/enrollment guidance.
- **Dependencies/integration:** C++ user/fingerprint models + extensive QML flows (`ChangePassword`, `CreateUser`, `FingerprintDialog`, `PicturesSheet`).
- **Risks/study notes:** Security-sensitive wording (auth, deletion, admin privilege, biometric status) must be unambiguous; many state-specific messages require consistent tone.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcm_wallpaper.po`
- **Purpose:** Minimal localization for Wallpaper KCM shell.
- **Important symbols/config:** “Set for all screens”, wallpaper type selector, “Get New Plugins…”.
- **Dependencies/integration:** QML page (`ui/main.qml`) acting as entry to wallpaper plugin ecosystem.
- **Risks/study notes:** Small file but high-visibility strings; “all screens” semantics should remain precise.

## FILE: `sources/desktop/plasma-workspace/po/lt/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initialization tool.
- **Important symbols/config:** CLI descriptions for listing startup modules and running a specific config module.
- **Dependencies/integration:** C++ command-line utility (`main.cpp`) used early in Plasma startup.
- **Risks/study notes:** Old PO revision date versus newer POT date suggests potential staleness; CLI strings should remain concise and script-friendly.

## FILE: `sources/desktop/plasma-workspace/po/lt/kded_devicenotifications.po`
- **Purpose:** Strings for KDED device notifications (display and USB connect/disconnect events).
- **Important symbols/config:** Notification titles/body for detected/removed display and USB device, optional device-name interpolation `%1`.
- **Dependencies/integration:** `devicenotifications.cpp` backend emitting desktop notifications.
- **Risks/study notes:** Hotplug notifications are frequent; terse and clear wording is important to avoid alert fatigue/confusion.

## FILE: `sources/desktop/plasma-workspace/po/lt/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation reminder notification.
- **Important symbols/config:** Title/body + short action buttons (“Donate…”, “No Thanks”).
- **Dependencies/integration:** `donationmessage.cpp` KDED module generating system notification with action buttons.
- **Risks/study notes:** Fundraising language must stay polite and concise; action labels should remain short for notification UI constraints.

## FILE: `sources/desktop/plasma-workspace/po/lt/kded_geotimezoned.po`
- **Purpose:** Strings for geolocation-based timezone daemon notifications/status.
- **Important symbols/config:** OSD texts for timezone/clock changes, refresh-in-progress, invalid timezone receipt.
- **Dependencies/integration:** `geotimezonemodule.cpp` with location/timezone services and on-screen display.
- **Risks/study notes:** Timezone change messaging is operationally sensitive; `%1/%2` formatting must remain exact to prevent time confusion.

