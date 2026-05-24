# Research: sources/desktop/plasma-workspace/po/lv/kded_devicenotifications.po

Source group: `group-012893-04d8d8d73bee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/lv/freespacenotifier.po`
- **Purpose:** Latvian localization for low-disk-space notifier UI, settings, and runtime notifications.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`.kcfg`); `%1/%2/%3` placeholders in partition warnings.
- **Dependencies:** Strings map to `freespacenotifier.cpp`, `module.cpp`, `.ui`, `.kcfg`; consumed via KDE i18n/gettext pipeline.
- **Integration role:** Drives user-visible warnings/actions (“Open in Filelight”, “Configure Warning…”), including root/home/partition-specific messages.
- **Risks:** Old obsolete entries (`#~`) indicate behavior/UI evolution; placeholder formatting with `%` and spacing must stay exact.
- **Study notes:** Verify conjunction semantics of MiB+percentage threshold text against actual logic.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_autostart.po`
- **Purpose:** Localization for Session Autostart KCM (apps/scripts/systemd units/log viewing).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; unit state labels from `unit.cpp`; many `@action/@label` contexts in QML.
- **Dependencies:** `ui/main.qml`, `ui/entry.qml`, C++ backend models; KDE format + systemd/journal integration text.
- **Integration role:** Covers add/remove/start/stop flows and diagnostics for autostart entries.
- **Risks:** Multiple fuzzy/legacy strings in obsolete block; login/logout executable requirement wording must match behavior.
- **Study notes:** Check consistency of “autostarted yet” phrasing and terminology for “session” vs “login”.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_colors.po`
- **Purpose:** Large localization set for color schemes KCM, editor dialogs, previews, and CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, wallpaper-derived accent toggles; many preview labels/tooltips and effect options.
- **Dependencies:** `colors.cpp`, editor UI `.ui` files, `plasma-apply-colorscheme.cpp`, QML pages.
- **Integration role:** User-facing text for installing/editing/removing schemes and accent behavior.
- **Risks:** Some untranslated/fuzzy entries remain (e.g., read-only scheme error, removal tooltips); heavy placeholder/tag usage increases regression risk.
- **Study notes:** Verify consistent translation of “accent”, “theme” vs “scheme”, and delete constraints (active/system-installed).

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser (browser, mail, calendar, phone, media, docs, utilities, map).
- **Important symbols/config:** Component-specific selector labels; overlay actions for MIME reassignment and force-open behavior.
- **Dependencies:** Component chooser C++ classes + QML overlay/main pages.
- **Integration role:** Controls default handler UX and explanatory warnings when app MIME support is incomplete.
- **Risks:** At least one fuzzy/new string (“default calendar application”); potential grammar issue in “file manager” translation.
- **Study notes:** Validate consistency of category labels and “Force All to Open in %1” action intent.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and launch-feedback dialog.
- **Important symbols/config:** `cursorTheme`/`cursorSize` labels now shifted to “pointer” terminology; install/remove/apply CLI messages.
- **Dependencies:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, launch feedback QML.
- **Integration role:** User flows for theme install/remove/select size and launch animation tuning.
- **Risks:** Mixed legacy “cursor” vs new “pointer” wording (plus fuzzy flags) can create terminology inconsistency.
- **Study notes:** Check restart-required messaging and delete-tooltip constraints for active/system themes.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) selection, install/remove, and CLI apply.
- **Important symbols/config:** Current style key (`desktopthemesettings.kcfg`), filter labels (all/light/dark/color-scheme-compatible).
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`.
- **Integration role:** Presents style lifecycle actions and validation errors.
- **Risks:** Some newer delete-tooltip strings are untranslated; older obsolete block shows significant UI migration.
- **Study notes:** Confirm distinction between “theme” and “Plasma style” is stable across UI.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_feedback.po`
- **Purpose:** Localization for KDE user-feedback consent/configuration page.
- **Important symbols/config:** Central-disable warning, privacy explanation, “Read more” link text, data-preview label.
- **Dependencies:** `ui/main.qml`; KDE KUIT markup.
- **Integration role:** Privacy communication and telemetry scope transparency.
- **Risks:** Long explanatory string changed from older version; ensure no truncated policy context in translation.
- **Study notes:** Check tone/clarity consistency with KDE privacy messaging standards.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_fonts.po`
- **Purpose:** Localization for fonts KCM (font roles, anti-aliasing, subpixel rendering, hinting, DPI).
- **Important symbols/config:** `forceFontDPI` (X11), font role keys, rendering/hinting enums (`Vendor default`, `RGB/BGR`, `None/Slight/Full`).
- **Dependencies:** `kxftconfig.cpp`, QML main/font widgets, `.kcfg`.
- **Integration role:** System typography configuration and warnings about scaling/readability.
- **Risks:** Technical tooltip text is dense; mistranslation can mislead on DPI/scaling tradeoffs.
- **Study notes:** Verify consistency of “global scale” guidance vs forcing DPI behavior.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM install/select/remove flows.
- **Important symbols/config:** Current theme key (`iconssettingsbase.kcfg`), archive validation/install status strings, delete constraints.
- **Dependencies:** `main.cpp`, `ui/main.qml`.
- **Integration role:** User-visible icon theme management and progress status.
- **Risks:** Some new tooltip lines are untranslated; one status has informal/older punctuation style.
- **Study notes:** Check removal wording and consistency of “theme installed successfully” punctuation across modules.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching (time/idle), snapshot/save-current-theme UI.
- **Dependencies:** `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, multiple QML pages (static/day-night/options/snapshot).
- **Integration role:** High-level theming orchestration across appearance/layout components.
- **Risks:** Complex option matrix; mistranslation could cause destructive misunderstanding (desktop layout replacement warning).
- **Study notes:** Validate short labels for destructive actions (“Delete Permanently”) and day/night automation semantics.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_nightlight.po`
- **Purpose:** Localization for Night Light color-temperature controls.
- **Important symbols/config:** Switching mode list (`Always off/on`, `Sunrise and sunset`), Kelvin labels, day/night temperature sliders.
- **Dependencies:** `ui/main.qml`, `ui/DayNightView.qml`.
- **Integration role:** Blue-light filter scheduling and temperature tuning UX.
- **Risks:** One entry marked fuzzy (“Always on”); Kelvin format changed from prior `%1K` to `%1 K`.
- **Study notes:** Ensure translated mode labels map cleanly to backend enum behavior.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle configuration (used by time-based features).
- **Important symbols/config:** Source-of-times mode (location vs custom), sunrise/sunset labels, transition duration, map interaction text.
- **Dependencies:** QML pages (`main`, `SunPath`, `WorldMap`, `TimeField`) and geolocation service messaging.
- **Integration role:** Central day-night schedule provider for Night Light/dynamic wallpaper.
- **Risks:** Service-description strings are long and technical; coordinate labels must remain unambiguous.
- **Study notes:** Review polar day/night fallback messages for clarity and actionability.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (global behavior + per-application events).
- **Important symbols/config:** Do Not Disturb toggles/conditions, popup location/timeouts, app event controls (popup/sound/history/badges).
- **Dependencies:** `kcm.cpp`, `sourcesmodel.cpp`, several QML pages/dialogs.
- **Integration role:** Governs notification visibility/persistence/feedback and app-specific overrides.
- **Risks:** Many near-synonymous labels can confuse if inconsistent (show popup vs show popups vs history); plural timing forms must remain correct.
- **Study notes:** Validate distinction between system-level page and application-specific page strings.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_regionandlang.po`
- **Purpose:** Localization for language/region/locale formatting KCM.
- **Important symbols/config:** Locale categories (numbers/time/currency/etc.), binary dialect options (IEC/JEDEC/SI), language stack management.
- **Dependencies:** Multiple C++ models (`optionsmodel`, `localelistmodel`, `exampleutility`, locale generator helpers) + QML pages.
- **Integration role:** Controls locale inheritance and per-category formatting previews.
- **Risks:** New untranslated placeholders/usagetips exist; highly technical helper errors must remain precise for troubleshooting.
- **Study notes:** Check casing/terminology consistency for binary units (`KiB` vs `kB`) and “Default for System” variants.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM (theme selection, install, preview, notification sounds).
- **Important symbols/config:** Fallback theme (`FreeDesktop`), install/import status, per-sound preview tooltips.
- **Dependencies:** `kcm_soundtheme.cpp`, `ui/main.qml`.
- **Integration role:** Manages auditory feedback theme and runtime preview.
- **Risks:** Several key strings are currently untranslated/empty (`msgstr ""`), including install statuses and file dialog labels.
- **Study notes:** Prioritize filling empty strings; verify plural handling for successful multi-theme install.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_style.po`
- **Purpose:** Localization for Qt application style KCM, GTK style bridge page, and toolbar/icon display options.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar text placement settings.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, QML pages, preview `.ui`.
- **Integration role:** Defines widget style UX and cross-toolkit visual alignment entry points.
- **Risks:** Some legacy text still references older KDE-era phrasing; apply failure messages are critical for diagnostics.
- **Study notes:** Validate short option labels (“None”, “Text only”, “Beside icons”, “Below icon”) for consistent UI tone.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_users.po`
- **Purpose:** Localization for user management KCM (accounts, passwords, avatars, fingerprints).
- **Important symbols/config:** Fingerprint enrollment/error statuses, account type controls, delete-user confirmation flows, KWallet password prompt.
- **Dependencies:** C++ backend (`user.cpp`, `fingerprintmodel.cpp`, `usermodel.cpp`) + many QML dialogs/pages.
- **Integration role:** Supports privileged account lifecycle operations and biometric setup UX.
- **Risks:** High-impact strings (deletion, admin constraints, auth limitations) must be exact; mistranslation could cause destructive mistakes.
- **Study notes:** Confirm consistency of login-state constraints (“cannot edit/delete while logged in”) and biometric capability disclaimers.

## FILE: `sources/desktop/plasma-workspace/po/lv/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM shell.
- **Important symbols/config:** Screen-scoped apply toggle, wallpaper plugin type selector, “Get New Plugins…”.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Entry UI for wallpaper plugin-based configuration.
- **Risks:** Small file; limited coverage means upstream text changes can quickly create missing context.
- **Study notes:** Keep terminology aligned with other modules (“theme/plugin/wallpaper type”).

## FILE: `sources/desktop/plasma-workspace/po/lv/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initialization tool CLI/help.
- **Important symbols/config:** Module listing/startup options and app metadata.
- **Dependencies:** `main.cpp`.
- **Integration role:** Mostly developer/admin-facing startup module initialization messaging.
- **Risks:** Minimal, but command descriptions must stay concise and accurate.
- **Study notes:** Obsolete “Module %1 not found” suggests removed/changed error flow.

## FILE: `sources/desktop/plasma-workspace/po/lv/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device connect/disconnect notifications (display/USB).
- **Important symbols/config:** Notification titles and body text with optional device `%1`.
- **Dependencies:** `devicenotifications.cpp`.
- **Integration role:** Real-time hardware event messaging in Plasma notifications.
- **Risks:** Observed likely translation mismatch: `%1 has been connected.` mapped to Latvian text meaning disconnected (`atvienots`), potential semantic bug.
- **Study notes:** Audit all connect/disconnect pairs for polarity consistency.

## FILE: `sources/desktop/plasma-workspace/po/lv/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation reminder notification.
- **Important symbols/config:** Notification title/body and two short action buttons.
- **Dependencies:** `donationmessage.cpp`.
- **Integration role:** Periodic fundraising prompt in system notifications.
- **Risks:** Button text must remain brief due notification space constraints.
- **Study notes:** Keep tone persuasive but non-intrusive; verify ellipsis style consistency.

## FILE: `sources/desktop/plasma-workspace/po/lv/kded_geotimezoned.po`
- **Purpose:** Localization for geo-timezone daemon status/OSD and refresh errors.
- **Important symbols/config:** OSD short texts with `%1/%2` for timezone/time display; refresh-state and invalid-timezone errors.
- **Dependencies:** `geotimezonemodule.cpp`.
- **Integration role:** Feedback when timezone auto-adjusts from location.
- **Risks:** OSD strings are length-sensitive; overlong translation can clip.
- **Study notes:** Ensure “already in progress” and invalid-data errors are clear for troubleshooting.

