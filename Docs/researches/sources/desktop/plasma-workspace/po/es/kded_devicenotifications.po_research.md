# Research: sources/desktop/plasma-workspace/po/es/kded_devicenotifications.po

Source group: `group-012775-266daf54522c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/es/freespacenotifier.po`
- **Purpose:** Spanish localization for low-disk-space notifier UI, settings, and runtime warnings.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`); actions like “Open in Filelight/File Manager”, “Configure Warning”.
- **Dependencies/integration role:** Tied to `freespacenotifier.cpp`, `module.cpp`, prefs UI (`freespacenotifier_prefs_base.ui`); integrates with KDE notifications and storage monitoring.
- **Risks/study notes:** Placeholder/format integrity in `%1/%2/%3` warnings is critical; mixed threshold wording (“MiB and %”) should be checked for semantic consistency.

## `sources/desktop/plasma-workspace/po/es/kcm_autostart.po`
- **Purpose:** Spanish localization for Autostart KCM (apps/scripts/systemd unit management).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; unit states in `unit.cpp` (`Running`, `Failed`, etc.); QML actions for add/remove/start/stop and logs.
- **Dependencies/integration role:** Integrates with systemd units, journal access, file executability checks, and KCM QML pages.
- **Risks/study notes:** Strong reliance on status terminology and systemd semantics; incorrect translation of startup phase labels can mislead troubleshooting.

## `sources/desktop/plasma-workspace/po/es/kcm_colors.po`
- **Purpose:** Spanish localization for color scheme KCM, editor tool, and CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; editor tabs/options/effects; `plasma-apply-colorscheme` messages.
- **Dependencies/integration role:** Bridges KCM UI, standalone editor (`KColorSchemeEditor`), `.colors` file install flow, and session-level apply command.
- **Risks/study notes:** Very placeholder-heavy and domain-specific color vocabulary; ensure consistency across “scheme/theme/accent” and warning severity text.

## `sources/desktop/plasma-workspace/po/es/kcm_componentchooser.po`
- **Purpose:** Spanish localization for default application chooser (browser, mail, PDF, etc.).
- **Important symbols/config:** Component chooser classes per domain (`componentchooser*.cpp`), MIME compatibility warnings, “Force/Open all in %1”.
- **Dependencies/integration role:** Integrates with MIME associations, application model, and per-component QML controls.
- **Risks/study notes:** Terms around “default”, “force”, and MIME support must stay precise to avoid destructive user choices.

## `sources/desktop/plasma-workspace/po/es/kcm_cursortheme.po`
- **Purpose:** Spanish localization for pointer theme KCM and pointer launch-feedback settings.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeouts; `plasma-apply-cursortheme` CLI messages.
- **Dependencies/integration role:** Theme install/replace/remove flow, session restart messaging, XCursor size availability reporting.
- **Risks/study notes:** Distinguish icon-theme archive vs pointer-theme semantics; restart-required text is operationally important.

## `sources/desktop/plasma-workspace/po/es/kcm_desktoptheme.po`
- **Purpose:** Spanish localization for Plasma style (desktop theme) selection and apply/install/remove flows.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), `plasma-apply-desktoptheme` CLI output, filter labels (light/dark/compatible).
- **Dependencies/integration role:** Connects KCM UI with package install/removal and session theme application.
- **Risks/study notes:** Keep “theme” vs “Plasma style” wording coherent; deletion guard messages are safety-critical.

## `sources/desktop/plasma-workspace/po/es/kcm_feedback.po`
- **Purpose:** Spanish localization for telemetry/user-feedback consent UI.
- **Important symbols/config:** Central-disable notice, privacy explanation, “View sent data”.
- **Dependencies/integration role:** Integrates with KDE User Feedback framework and policy state.
- **Risks/study notes:** Privacy/legal phrasing must remain exact; avoid ambiguity about anonymity and data scope.

## `sources/desktop/plasma-workspace/po/es/kcm_fonts.po`
- **Purpose:** Spanish localization for global font settings, anti-aliasing, hinting, DPI, and warnings.
- **Important symbols/config:** `fontssettings.kcfg` font roles; `forceFontDPI` (`fontsaasettingsbase.kcfg`); `kxftconfig.cpp` options.
- **Dependencies/integration role:** KCM QML, font rendering stack (subpixel/hinting), X11 DPI override behavior.
- **Risks/study notes:** Technical terms (DPI, subpixel, hinting) must be consistently translated; warnings about scaling/DPI conflicts are high impact.

## `sources/desktop/plasma-workspace/po/es/kcm_icons.po`
- **Purpose:** Spanish localization for icon theme selection/install/remove.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), install status and archive validation messages.
- **Dependencies/integration role:** Theme archive ingestion plus KCM QML management actions.
- **Risks/study notes:** Archive-error text should clearly distinguish partial vs full install outcomes.

## `sources/desktop/plasma-workspace/po/es/kcm_lookandfeel.po`
- **Purpose:** Spanish localization for global theme (look-and-feel) KCM, including day/night switching and snapshotting current theme.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switch settings and idle interval.
- **Dependencies/integration role:** Works across appearance/layout subsystems; includes `lnftool` CLI integration and theme deletion/snapshot dialogs.
- **Risks/study notes:** This KCM orchestrates many sub-settings; wording must make destructive layout replacement clear.

## `sources/desktop/plasma-workspace/po/es/kcm_nightlight.po`
- **Purpose:** Spanish localization for Night Light color temperature scheduling.
- **Important symbols/config:** Switching modes (off/on/sunrise-sunset), day/night temperature sliders, schedule status text.
- **Dependencies/integration role:** Integrates with night-color controller and shared day/night timing configuration.
- **Risks/study notes:** Time phrasing (`%1`, `%2`) must remain unambiguous; Kelvin labels must stay precise.

## `sources/desktop/plasma-workspace/po/es/kcm_nighttime.po`
- **Purpose:** Spanish localization for centralized day/night cycle configuration used by multiple features.
- **Important symbols/config:** Sunrise/sunset source (device location vs custom), transition duration, manual lat/long, GeoClue2 notices.
- **Dependencies/integration role:** Shared timing backend for Night Light/dynamic wallpapers; map UI (`WorldMap.qml`) and sun path visualization.
- **Risks/study notes:** Location/privacy messaging is sensitive; polar-day/night fallback messages are edge-case critical.

## `sources/desktop/plasma-workspace/po/es/kcm_notifications.po`
- **Purpose:** Spanish localization for global and per-application notification behavior.
- **Important symbols/config:** Do Not Disturb triggers, popup/history/badge toggles, critical/low-priority policy, per-event sound/popups.
- **Dependencies/integration role:** Integrates with Plasma notification service/widget, source model, and shortcut action (“Toggle do not disturb”).
- **Risks/study notes:** Policy wording affects user expectations during screen sharing/fullscreen; ensure terms for “history”, “badges”, “popups” are stable.

## `sources/desktop/plasma-workspace/po/es/kcm_regionandlang.po`
- **Purpose:** Spanish localization for language/locale/format configuration.
- **Important symbols/config:** Locale categories (numbers/time/currency/etc.), binary dialect model (IEC/JEDEC/SI), language list and generation helpers.
- **Dependencies/integration role:** Interfaces with `localectl`, `locale-gen`, distro-specific helpers (`check-language-support`), and privileged locale-gen helper.
- **Risks/study notes:** Error paths are operationally complex; translations must preserve troubleshooting clues and command names exactly.

## `sources/desktop/plasma-workspace/po/es/kcm_soundtheme.po`
- **Purpose:** Spanish localization for sound theme selection/preview/install.
- **Important symbols/config:** Fallback `FreeDesktop` theme labels, notification-sound toggle, archive install status, preview errors.
- **Dependencies/integration role:** Theme package handling plus runtime sound preview in QML.
- **Risks/study notes:** Singular/plural install status and missing-sound fallback text should be verified for clarity.

## `sources/desktop/plasma-workspace/po/es/kcm_style.po`
- **Purpose:** Spanish localization for Qt widget style KCM and GTK style integration.
- **Important symbols/config:** `widgetStyle`, icon visibility in buttons/menus, toolbar label modes; GTK theme install/archive errors.
- **Dependencies/integration role:** Connects KDE style settings, optional style config dialog, and GNOME/GTK theming page.
- **Risks/study notes:** Cross-toolkit terminology must stay consistent; style-apply failure messages are key for diagnostics.

## `sources/desktop/plasma-workspace/po/es/kcm_users.po`
- **Purpose:** Spanish localization for user account management (accounts, avatars, passwords, fingerprints).
- **Important symbols/config:** Fingerprint enrollment feedback/errors, account type constraints, delete-account safety prompts, KWallet password sync prompt.
- **Dependencies/integration role:** Integrates with account backend, auth/polkit flows, image crop/resize paths, fingerprint device stack.
- **Risks/study notes:** High-stakes admin actions; deletion/auth strings must be exact. Finger-specific enrollment instructions need precision.

## `sources/desktop/plasma-workspace/po/es/kcm_wallpaper.po`
- **Purpose:** Spanish localization for wallpaper KCM shell (type selection, per-screen apply, plugin discovery).
- **Important symbols/config:** “Set for all screens”, “Wallpaper type”, “Get New Plugins”.
- **Dependencies/integration role:** Front-end entry point to wallpaper plugin ecosystem.
- **Risks/study notes:** Minimal file but central UX labels; consistency with broader wallpaper module terminology matters.

## `sources/desktop/plasma-workspace/po/es/kcminit.po`
- **Purpose:** Spanish localization for `KCMInit` startup initializer CLI.
- **Important symbols/config:** List startup modules, run specific module, tool description.
- **Dependencies/integration role:** Startup-time control-module initialization in Plasma session.
- **Risks/study notes:** CLI option wording should remain concise and unambiguous for scripting/docs.

## `sources/desktop/plasma-workspace/po/es/kded_devicenotifications.po`
- **Purpose:** Spanish localization for KDED device connection/disconnection notifications (display/USB).
- **Important symbols/config:** Notification titles/bodies with optional `%1` device name.
- **Dependencies/integration role:** Hooks into hardware event detection and Plasma notification system.
- **Risks/study notes:** Generic fallback messages (“A USB device…”) should remain clear when device naming fails.

## `sources/desktop/plasma-workspace/po/es/kded_donationmessage.po`
- **Purpose:** Spanish localization for KDE donation reminder notification.
- **Important symbols/config:** Notification title/body and two short actions (“Donate…”, “No Thanks”).
- **Dependencies/integration role:** KDED-triggered campaign messaging through notification framework.
- **Risks/study notes:** Button text length/clarity matters for notification layout; tone should stay polite and neutral.

## `sources/desktop/plasma-workspace/po/es/kded_geotimezoned.po`
- **Purpose:** Spanish localization for geolocation-based timezone daemon messages.
- **Important symbols/config:** OSD texts for timezone/clock changes; refresh-in-progress and invalid-timezone errors.
- **Dependencies/integration role:** Geolocation/timezone service integration with on-screen display and system clock updates.
- **Risks/study notes:** Timezone and clock-change messages must stay short and explicit to reduce user confusion.

## `sources/desktop/plasma-workspace/po/es/kfontinst.po`
- **Purpose:** Spanish localization for full font management stack (installer, viewer, printer, KCM, KIO font backend).
- **Important symbols/config:** Personal/system install choice, duplicate scan, enable/disable/move/delete flows, font metadata filters, Unicode preview labels.
- **Dependencies/integration role:** Deep integration with fontconfig, backend daemon, KIO protocol, print/view tools, and group management.
- **Risks/study notes:** Very large and operationally dense; maintain consistency in action verbs and error taxonomy to avoid destructive mistakes.

## `sources/desktop/plasma-workspace/po/es/kio_applications.po`
- **Purpose:** Spanish localization for `applications:/` KIO slave labels/errors.
- **Important symbols/config:** Root labels (“Applications”/“Programs”), unknown folder error.
- **Dependencies/integration role:** Virtual filesystem navigation for application entries.
- **Risks/study notes:** Small surface area; labels should align with launcher/menu terminology elsewhere.

## `sources/desktop/plasma-workspace/po/es/kio_desktop.po`
- **Purpose:** Spanish localization for `desktop:/` KIO slave label.
- **Important symbols/config:** “Desktop Folder”.
- **Dependencies/integration role:** Virtual desktop-folder provider naming in file dialogs/browsers.
- **Risks/study notes:** Single-string file; consistency with other desktop-folder translations is the main check.

