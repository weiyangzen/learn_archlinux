# Research: sources/desktop/plasma-workspace/po/fr/kded_devicenotifications.po

Source group: `group-012802-9afca795de6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/fr/freespacenotifier.po`
- **Purpose:** French localization for low-disk-space notifier UI, settings, and notification text.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; actions like “Open in Filelight/File Manager”, “Configure Warning…”.
- **Dependencies:** Strings reference `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and `.ui` files.
- **Integration role:** Drives user-facing text for runtime alerts and KCM settings for disk-space thresholds.
- **Risks:** Unit wording inconsistency (`MiB` vs translated `Mo/Mio`), old obsolete strings indicate behavior churn.
- **Study notes:** Verify placeholder ordering (`%1/%2/%3`) and threshold logic text matches current backend semantics (“and” condition wording).

## `sources/desktop/plasma-workspace/po/fr/kcm_autostart.po`
- **Purpose:** French strings for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** File validation errors; unit statuses (`Running`, `Failed`, etc.); actions for add/remove/start/stop.
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, QML pages (`ui/main.qml`, `ui/entry.qml`).
- **Integration role:** Localizes both management UI and runtime logs/status reporting.
- **Risks:** Possible mistranslation of imperative “Start” as “Au démarrage” in button context; execution-state wording quality impacts usability.
- **Study notes:** Review accessibility-context translations (`@action`, `@label`) and systemd-centric terminology consistency.

## `sources/desktop/plasma-workspace/po/fr/kcm_colors.po`
- **Purpose:** Large French catalog for Color Scheme KCM + color-scheme editor + CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; many preview labels/tooltips.
- **Dependencies:** `colors.cpp`, `colorssettings.kcfg`, editor C++/UI, `plasma-apply-colorscheme.cpp`, QML UI.
- **Integration role:** Covers installation errors, editing workflow, preview semantics, and command-line feedback.
- **Risks:** Very high placeholder/terminology surface; duplicated conceptual labels across preview widgets can drift.
- **Study notes:** Prioritize QA for derived-background notes, accent-color modes, and CLI validation/error strings.

## `sources/desktop/plasma-workspace/po/fr/kcm_componentchooser.po`
- **Purpose:** French localization for Default Applications / Component Chooser KCM.
- **Important symbols/config:** Per-category default app prompts (browser, email, PDF, terminal, etc.); MIME compatibility overlay actions.
- **Dependencies:** `components/componentchooser*.cpp`, `applicationmodel.cpp`, QML overlay/main pages.
- **Integration role:** Supports default-handler selection plus mismatch diagnostics for MIME support.
- **Risks:** Misleading compatibility warnings can cause wrong defaults; nuanced “force association” wording must be clear.
- **Study notes:** Recheck phone/dialer and map terminology for locale familiarity.

## `sources/desktop/plasma-workspace/po/fr/kcm_cursortheme.po`
- **Purpose:** French strings for cursor-theme KCM and cursor apply CLI.
- **Important symbols/config:** `cursorTheme`, `cursorSize`; install/overwrite prompts; launch-feedback options.
- **Dependencies:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, `launchfeedbacksettings.kcfg`, QML dialogs.
- **Integration role:** Localizes theme management and auxiliary launch animation settings.
- **Risks:** Session-restart messaging must stay consistent; archive/theme terminology mixes “icon theme” and pointer theme.
- **Study notes:** Validate finger-safe wording around deletion restrictions and size fallback messages.

## `sources/desktop/plasma-workspace/po/fr/kcm_desktoptheme.po`
- **Purpose:** French localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), install/remove workflow, theme filters (light/dark/color-scheme-compatible).
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, QML main UI.
- **Integration role:** User-facing management of Plasma style packages.
- **Risks:** Installation failure messages are generic; limited diagnostic detail in localized UX.
- **Study notes:** Verify consistency between “theme”, “Plasma style”, and file dialog filters.

## `sources/desktop/plasma-workspace/po/fr/kcm_feedback.po`
- **Purpose:** French strings for User Feedback KCM.
- **Important symbols/config:** Central-disable notice, privacy-policy link, sent-data visibility text.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Communicates telemetry opt-in and transparency guarantees.
- **Risks:** One long translated paragraph appears duplicated/repeated, likely translation merge error.
- **Study notes:** High-priority cleanup candidate: readability and trust messaging quality are critical here.

## `sources/desktop/plasma-workspace/po/fr/kcm_fonts.po`
- **Purpose:** French localization for Fonts KCM (font families, AA, subpixel, hinting, DPI).
- **Important symbols/config:** `fontssettings.kcfg` family entries; `forceFontDPI` (X11); AA range exclusion; subpixel/hinting enums.
- **Dependencies:** `kxftconfig.cpp`, QML UI (`ui/main.qml`), KCFG files.
- **Integration role:** Front-end text for typography rendering configuration.
- **Risks:** Technical terms (DPI/PPP, hinting, subpixel orders) can confuse users if inconsistent; translation typo risk (`Police général`).
- **Study notes:** Validate terminology coherence and warning severity text around DPI/scaling guidance.

## `sources/desktop/plasma-workspace/po/fr/kcm_icons.po`
- **Purpose:** French strings for icon theme KCM.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), archive install flow, delete restrictions.
- **Dependencies:** `main.cpp`, `ui/main.qml`.
- **Integration role:** Package installation status + theme selection UI.
- **Risks:** Partial install warning (“most themes installed”) needs clear expectation management.
- **Study notes:** Obsolete block shows older icon-size controls removed; useful for historical behavior tracking.

## `sources/desktop/plasma-workspace/po/fr/kcm_lookandfeel.po`
- **Purpose:** French localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching (time/idle interval), snapshot/export UI.
- **Dependencies:** `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, multiple QML components.
- **Integration role:** Central orchestrator text for applying multi-component appearance bundles.
- **Risks:** High-impact warnings about layout reset must be unambiguous; many deletion/apply confirmations.
- **Study notes:** Good file for tracing how Plasma distinguishes “appearance settings” vs “desktop/window layout”.

## `sources/desktop/plasma-workspace/po/fr/kcm_nightlight.po`
- **Purpose:** French strings for Night Light control (blue light filter).
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`), day/night Kelvin sliders.
- **Dependencies:** `ui/main.qml`, `ui/DayNightView.qml`.
- **Integration role:** User control over color temperature behavior.
- **Risks:** Temporal messaging (“begins/fully changed by”) must align with backend transition math.
- **Study notes:** Historical commented-out strings indicate migration to separate nighttime module.

## `sources/desktop/plasma-workspace/po/fr/kcm_nighttime.po`
- **Purpose:** French localization for shared day-night cycle settings (used by Night Light/dynamic wallpaper).
- **Important symbols/config:** Location vs custom schedule, sunrise/sunset times, transition duration, GeoClue/location services text.
- **Dependencies:** `ui/main.qml`, `ui/SunPath.qml`, `ui/WorldMap.qml`, `ui/TimeField.qml`.
- **Integration role:** Common scheduling substrate for time-based features.
- **Risks:** Privacy/location-service wording is sensitive; map interaction hints should distinguish touch vs mouse clearly.
- **Study notes:** Polar day/night fallback messages are important edge-case UX.

## `sources/desktop/plasma-workspace/po/fr/kcm_notifications.po`
- **Purpose:** French strings for notifications KCM (system + per-app).
- **Important symbols/config:** Do Not Disturb automation conditions, popup behavior, history/badges/progress options, per-event sound/popups.
- **Dependencies:** `kcm.cpp`, `sourcesmodel.cpp`, multiple QML pages.
- **Integration role:** Governs how Plasma notification backend is presented and tuned.
- **Risks:** Complex matrix of visibility conditions can confuse if labels are imprecise.
- **Study notes:** Check consistency between global settings and per-application overrides wording.

## `sources/desktop/plasma-workspace/po/fr/kcm_regionandlang.po`
- **Purpose:** French localization for Region & Language KCM.
- **Important symbols/config:** Locale categories (numbers/time/currency/etc.), binary dialect modes (IEC/JEDEC/SI), language list management, locale generation errors.
- **Dependencies:** Multiple C++ models (`optionsmodel`, `localelistmodel`, `localegenhelper`, etc.) + QML pages.
- **Integration role:** Core i18n/l10n configuration and system locale generation UX.
- **Risks:** High technical complexity; distro-specific paths (`check-language-support`, `locale-gen`, `localectl`) require accurate error communication.
- **Study notes:** Excellent reference file for KDE locale architecture and fallback/default semantics.

## `sources/desktop/plasma-workspace/po/fr/kcm_soundtheme.po`
- **Purpose:** French strings for sound theme KCM.
- **Important symbols/config:** Fallback “FreeDesktop” theme, notification sound enable toggle, per-theme preview/error text.
- **Dependencies:** `kcm_soundtheme.cpp`, QML main UI.
- **Integration role:** Localizes install flow and preview interactions.
- **Risks:** Archive validation and preview-failure messages should remain actionable.
- **Study notes:** Inheritance text (`Based on:`) helps inspect theme chaining behavior.

## `sources/desktop/plasma-workspace/po/fr/kcm_style.po`
- **Purpose:** French localization for application style KCM (Qt styles + GTK style bridge + toolbar/icon behavior).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, QML pages, preview UI.
- **Integration role:** Defines text for style selection and cross-toolkit consistency controls.
- **Risks:** Old revision date (2024) versus newer POT can imply untranslated newer strings.
- **Study notes:** Review GTK archive validation and “configure style” error paths.

## `sources/desktop/plasma-workspace/po/fr/kcm_users.po`
- **Purpose:** French localization for Users KCM (account management, avatars, passwords, fingerprints).
- **Important symbols/config:** Fingerprint enrollment/error flows, admin/standard account type constraints, delete-user variants, KWallet password sync prompt.
- **Dependencies:** `fingerprintmodel.cpp`, `user.cpp`, `usermodel.cpp`, extensive QML dialogs/pages.
- **Integration role:** Security-critical account-management UX text.
- **Risks:** Very high impact of mistranslation in destructive operations (delete user/files) and authentication guidance.
- **Study notes:** Validate clarity of “logged-in user” constraints and fingerprint prompts (press vs swipe paths).

## `sources/desktop/plasma-workspace/po/fr/kcm_wallpaper.po`
- **Purpose:** French strings for Wallpaper KCM.
- **Important symbols/config:** Set-for-all-screens toggle, wallpaper type selector, plugin discovery action.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Thin localization layer for wallpaper plugin host UI.
- **Risks:** Small file but user-visible entry points; terminology should match rest of appearance KCMs.
- **Study notes:** Newly introduced module (2025+); monitor for rapid string churn.

## `sources/desktop/plasma-workspace/po/fr/kcminit.po`
- **Purpose:** French localization for `KCMInit` startup utility.
- **Important symbols/config:** Startup module listing and “module to run” CLI options.
- **Dependencies:** `main.cpp`.
- **Integration role:** Mostly command-line/help text for initialization process.
- **Risks:** Very old translation revision (2013) against newer POT date; likely stale/missing updates.
- **Study notes:** Candidate for translation refresh audit.

## `sources/desktop/plasma-workspace/po/fr/kded_devicenotifications.po`
- **Purpose:** French strings for KDED device notifications (display + USB connect/disconnect).
- **Important symbols/config:** Notification titles/bodies for detected/removed hardware events.
- **Dependencies:** `devicenotifications.cpp`.
- **Integration role:** Runtime notification text shown by background daemon.
- **Risks:** Event wording needs temporal precision (connected vs disconnected) to avoid user confusion.
- **Study notes:** Straightforward but high-frequency notifications; brevity and clarity matter.

## `sources/desktop/plasma-workspace/po/fr/kded_donationmessage.po`
- **Purpose:** French localization for KDE donation prompt notification.
- **Important symbols/config:** Notification title/body and short action buttons (“Donate…”, “No Thanks”).
- **Dependencies:** `donationmessage.cpp`.
- **Integration role:** Periodic fundraising notification UX.
- **Risks:** Tone and brevity affect engagement; button labels must remain concise.
- **Study notes:** Minimal file, easy to keep synchronized.

## `sources/desktop/plasma-workspace/po/fr/kded_geotimezoned.po`
- **Purpose:** French strings for geolocation-driven timezone daemon.
- **Important symbols/config:** OSD texts for timezone/clock change, refresh-in-progress, invalid timezone errors.
- **Dependencies:** `geotimezonemodule.cpp`.
- **Integration role:** Communicates automatic timezone adjustments and failure states.
- **Risks:** Timezone/clock change messaging must be short but explicit to prevent perceived clock “jumps.”
- **Study notes:** Useful for tracing geotimezone user-notification behavior and error reporting paths.

