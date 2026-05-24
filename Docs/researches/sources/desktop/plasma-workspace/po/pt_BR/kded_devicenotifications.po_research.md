# Research: sources/desktop/plasma-workspace/po/pt_BR/kded_devicenotifications.po

Source group: `group-012953-23513f3eaee1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-workspace/po/pt_BR/freespacenotifier.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/freespacenotifier.po)
- **Purpose:** pt_BR localization for Plasma low-disk-space notifier UI, actions, and warnings.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`), plus prefs UI labels from `freespacenotifier_prefs_base.ui`.
- **Dependencies surfaced:** notifier code (`freespacenotifier.cpp`), module logic (`module.cpp`), optional integration actions (`Filelight`, file manager).
- **Integration role:** user-facing strings for threshold config and runtime alerts for root/home/other partitions.
- **Risks/study notes:** message text couples two-threshold logic (“MiB and %”); translation must preserve AND semantics and placeholders `%1/%2/%3`.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_autostart.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_autostart.po)
- **Purpose:** pt_BR strings for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** validation errors in `autostartmodel.cpp` (absolute URL/file/readability checks); unit states in `unit.cpp` (`Running`, `Starting`, `Failed`).
- **Dependencies surfaced:** QML UI (`ui/main.qml`, `ui/entry.qml`), systemd unit control, journal/log loading.
- **Integration role:** controls add/remove/start/stop and categorization (Applications/Login/Pre-startup/Logout scripts).
- **Risks/study notes:** mixed legacy/modern wording in obsolete entries indicates ongoing UX migration; keep command/action tone consistent and preserve accessibility contexts (`@action`, `@label`).

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_colors.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_colors.po)
- **Purpose:** large pt_BR localization for Color Scheme KCM, color-scheme editor, and CLI applier.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; many color-role labels (`Normal Text`, `Negative`, `Focus`, etc.).
- **Dependencies surfaced:** C++ KCM/editor code, Qt Designer `.ui`, QML UI, `plasma-apply-colorscheme` CLI.
- **Integration role:** covers install/import/delete flows, preview labels/tooltips, disabled-effect settings, accent-color workflows.
- **Risks/study notes:** very high placeholder/context density (`msgctxt` critical); mistranslating role names can break user mental model of palette semantics.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_componentchooser.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_componentchooser.po)
- **Purpose:** pt_BR strings for default-application chooser (browser, mail, terminal, media, etc.).
- **Important symbols/config:** per-component chooser classes (`componentchooser*.cpp`), “Other…” fallback, MIME reassignment actions in overlay.
- **Dependencies surfaced:** QML pages (`ui/main.qml`, `ui/ComponentOverlay.qml`), MIME association backend.
- **Integration role:** maps preferred apps and optionally forces MIME openings for unsupported-but-usable apps.
- **Risks/study notes:** wording around “does not advertise support” is nuanced; must avoid implying hard incompatibility when it is only metadata mismatch.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_cursortheme.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_cursortheme.po)
- **Purpose:** pt_BR localization for cursor theme KCM and cursor launch-feedback settings.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, feedback timeouts in `launchfeedbacksettings.kcfg`.
- **Dependencies surfaced:** installer logic (`kcmcursortheme.cpp`), CLI (`plasma-apply-cursortheme.cpp`), QML dialogs, XCursor size metadata.
- **Integration role:** theme listing/install/remove/apply, size selection, launch animation preferences.
- **Risks/study notes:** restart-required messaging appears in both KCM and CLI; consistency matters to reduce user confusion about delayed effect.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_desktoptheme.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_desktoptheme.po)
- **Purpose:** pt_BR localization for Plasma Style (desktop theme) KCM and CLI applier.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name`; filters (`All/Light/Dark/Color scheme compatible`).
- **Dependencies surfaced:** `kcm.cpp` install/remove flows, `plasma-apply-desktoptheme.cpp`, QML management UI.
- **Integration role:** selects, installs, edits, and removes Plasma styles with system/user protections.
- **Risks/study notes:** “theme” vs “style” terminology is mixed by product design; translation consistency is important to avoid setting-scope ambiguity.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_feedback.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_feedback.po)
- **Purpose:** pt_BR localization for User Feedback KCM (telemetry consent/transparency UI).
- **Important symbols/config:** central-disable notice, privacy explanation, “View sent data”.
- **Dependencies surfaced:** QML-only surface from provided refs.
- **Integration role:** communicates opt-in model and privacy guarantees for Plasma telemetry levels.
- **Risks/study notes:** privacy copy is high-sensitivity text; semantic drift in translation can create legal/trust issues.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_fonts.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_fonts.po)
- **Purpose:** pt_BR localization for Fonts KCM (font families, AA, hinting, subpixel, DPI).
- **Important symbols/config:** font keys (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`), `forceFontDPI` on X11.
- **Dependencies surfaced:** backend `kxftconfig.cpp`, QML UI with warnings/tooltips.
- **Integration role:** system typography controls and rendering behavior warnings (global scale guidance).
- **Risks/study notes:** technical terminology (hinting/subpixel/DPI) must remain precise; mistranslation can cause wrong rendering expectations.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_icons.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_icons.po)
- **Purpose:** pt_BR localization for icon theme KCM.
- **Important symbols/config:** icon theme setting key `Theme` (`iconssettingsbase.kcfg`), install progress/status messages.
- **Dependencies surfaced:** C++ installer (`main.cpp`) and QML UI actions (install/get new/remove/open file).
- **Integration role:** icon theme lifecycle management and user feedback for archive validation/partial installs.
- **Risks/study notes:** contains many obsolete legacy strings; active vs obsolete separation matters during maintenance diffs.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_lookandfeel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_lookandfeel.po)
- **Purpose:** pt_BR localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, auto-switch flags (`automaticLookAndFeel*`), idle interval.
- **Dependencies surfaced:** CLI tool options, multiple QML flows (day/night selection, snapshot/save theme, granular apply options).
- **Integration role:** orchestrates cross-KCM appearance bundle application (colors/icons/fonts/plasma style/layout).
- **Risks/study notes:** destructive layout warning text is critical; translation clarity prevents accidental panel/widget resets.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_nightlight.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_nightlight.po)
- **Purpose:** pt_BR localization for Night Light control surface.
- **Important symbols/config:** switching modes (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders in Kelvin.
- **Dependencies surfaced:** QML views (`ui/main.qml`, `ui/DayNightView.qml`) and time-cycle integration.
- **Integration role:** front-end for blue-light filter mode and temperature values.
- **Risks/study notes:** text must distinguish day temperature vs night temperature and transition timing correctly.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_nighttime.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_nighttime.po)
- **Purpose:** pt_BR localization for shared day/night cycle settings (used by Night Light, dynamic wallpapers, etc.).
- **Important symbols/config:** location-based vs custom sunrise/sunset, transition duration, manual lat/long, polar-day/night errors.
- **Dependencies surfaced:** QML (`WorldMap`, `SunPath`, `TimeField`), GeoClue/GeoIP explanatory texts.
- **Integration role:** centralized temporal/geolocation policy provider for time-based desktop features.
- **Risks/study notes:** geolocation privacy copy and polar-condition error clarity are core UX correctness points.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_notifications.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_notifications.po)
- **Purpose:** pt_BR localization for Notifications KCM (global behavior + app/event overrides).
- **Important symbols/config:** DND triggers (mirroring, screen sharing, fullscreen focus, shortcut), popup placement/timers/history/badges.
- **Dependencies surfaced:** `kcm.cpp`, `sourcesmodel.cpp`, multiple QML pages (`ApplicationConfiguration`, `SourcesPage`, popup dialog).
- **Integration role:** policy hub for visibility, sounds, per-app events, and UI feedback channels.
- **Risks/study notes:** many stateful toggles; translation must preserve scope (global vs per-app vs per-event) to avoid misconfiguration.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_regionandlang.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_regionandlang.po)
- **Purpose:** pt_BR localization for Region & Language KCM and locale-generation helpers.
- **Important symbols/config:** locale option categories (language, numbers, time, currency, measurements, paper, address, name, phone, data sizes); binary dialect variants (IEC/JEDEC/SI).
- **Dependencies surfaced:** locale models, `localectl`, `locale-gen`, Ubuntu `check-language-support`, privileged helper.
- **Integration role:** controls language priority, locale formats, and system locale package generation/install flow.
- **Risks/study notes:** operational/error strings are admin-facing; precise executable names and failure causes are critical for support/debugging.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_soundtheme.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_soundtheme.po)
- **Purpose:** pt_BR localization for Sound Theme KCM.
- **Important symbols/config:** fallback theme identity (“FreeDesktop”), notification-sounds toggle, preview controls.
- **Dependencies surfaced:** installer backend (`kcm_soundtheme.cpp`) and QML preview UI.
- **Integration role:** manages sound theme selection, archive import, and event sound auditioning.
- **Risks/study notes:** preview failure messaging includes `%1/%2`; placeholder integrity is necessary for actionable diagnostics.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_style.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_style.po)
- **Purpose:** pt_BR localization for Qt/KDE Application Style KCM plus GTK style bridge.
- **Important symbols/config:** `widgetStyle`, icon visibility on buttons/menus, toolbar label modes.
- **Dependencies surfaced:** C++ style loader/apply logic (`kcmstyle.cpp`), GTK theme archive validator (`gtkpage.cpp`), QML config popups.
- **Integration role:** sets widget style and related affordances; links to GTK theme management for visual consistency across toolkit apps.
- **Risks/study notes:** invalid-archive and apply-failure errors are key recovery points; must remain explicit.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_users.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_users.po)
- **Purpose:** pt_BR localization for Users KCM (account management, passwords, avatars, fingerprints).
- **Important symbols/config:** fingerprint enrollment status/error matrix, account type constraints, delete-user flows with “keep/delete files”.
- **Dependencies surfaced:** C++ models (`fingerprintmodel.cpp`, `user.cpp`, `usermodel.cpp`) and extensive QML dialogs/pages.
- **Integration role:** front-end for local account lifecycle and auth-related UX guidance (including KWallet password sync prompt).
- **Risks/study notes:** security-critical wording (admin downgrade limits, self-delete restrictions, fingerprint limitations) must be unambiguous.

### [sources/desktop/plasma-workspace/po/pt_BR/kcm_wallpaper.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcm_wallpaper.po)
- **Purpose:** pt_BR localization for Wallpaper KCM shell UI.
- **Important symbols/config:** “Set for all screens”, wallpaper type selector, plugin acquisition action.
- **Dependencies surfaced:** QML-only in provided slice.
- **Integration role:** container UI for selecting wallpaper plugin/type and multi-screen application scope.
- **Risks/study notes:** small file; likely new module scaffold. Keep translations synchronized as plugin ecosystem strings evolve.

### [sources/desktop/plasma-workspace/po/pt_BR/kcminit.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kcminit.po)
- **Purpose:** pt_BR localization for `kcminit` startup initializer CLI/help text.
- **Important symbols/config:** options to list startup modules and run specific configuration modules.
- **Dependencies surfaced:** `main.cpp` CLI app metadata and option parser.
- **Integration role:** supports early-session KCM initialization pipeline.
- **Risks/study notes:** translation metadata is very old (2008) versus recent POT date; likely stale and needs modern review.

### [sources/desktop/plasma-workspace/po/pt_BR/kded_devicenotifications.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kded_devicenotifications.po)
- **Purpose:** pt_BR strings for KDED device connection notifications (display/USB).
- **Important symbols/config:** notification titles (`Display Detected/Removed`, `USB Device Detected/Removed`) and generic/device-specific body variants.
- **Dependencies surfaced:** `devicenotifications.cpp` runtime event handling.
- **Integration role:** user-visible hotplug feedback in Plasma notification system.
- **Risks/study notes:** `%1` device-name fallback behavior should stay natural both with and without resolved device names.

### [sources/desktop/plasma-workspace/po/pt_BR/kded_donationmessage.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kded_donationmessage.po)
- **Purpose:** pt_BR localization for periodic KDE donation prompt notification.
- **Important symbols/config:** title/body plus short action buttons (`Donate…`, `No Thanks`).
- **Dependencies surfaced:** `donationmessage.cpp` KDED module.
- **Integration role:** fundraising outreach via system notification channel.
- **Risks/study notes:** CTA strings are intentionally short; translation length impacts button fit and notification readability.

### [sources/desktop/plasma-workspace/po/pt_BR/kded_geotimezoned.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/pt_BR/kded_geotimezoned.po)
- **Purpose:** pt_BR strings for geolocation-driven timezone daemon notifications/status.
- **Important symbols/config:** OSD messages for timezone/clock changes, refresh-in-progress, invalid timezone receipt.
- **Dependencies surfaced:** `geotimezonemodule.cpp`.
- **Integration role:** informs users when automatic timezone detection updates session/system time context.
- **Risks/study notes:** short OSD strings must remain concise but precise; wrong phrasing can look like unexpected clock tampering.

