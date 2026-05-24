# Research: sources/desktop/plasma-workspace/po/id/kded_devicenotifications.po

Source group: `group-012836-c1ca04ca312c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/id/freespacenotifier.po`
- **Purpose:** Indonesian localization for low-disk-space notifier UI and warnings.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; actions “Open in Filelight/File Manager”, “Configure Warning…”.
- **Dependencies:** `freespacenotifier.cpp`, `.kcfg`, prefs `.ui`, and notifier module messages for Root/Home/partition states.
- **Integration role:** Feeds translated strings into Plasma disk-space KDED/KCM notifier flow.
- **Risks & study notes:** Several `fuzzy`/empty translations; `PO-Revision-Date` (2022) is older than POT (2025), so new strings likely lag.

### `sources/desktop/plasma-workspace/po/id/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Path validation errors in `autostartmodel.cpp`; Start/Stop/log UI in `ui/entry.qml`; add-menu flows in `ui/main.qml`.
- **Dependencies:** Systemd unit state/log handling (`unit.cpp`), QML KCM UI, login/logout script selection dialogs.
- **Integration role:** User-facing text for session startup/shutdown automation management.
- **Risks & study notes:** Some `fuzzy` accessibility labels and untranslated entries; check wording consistency for “autostart”, “login/logout scripts”.

### `sources/desktop/plasma-workspace/po/id/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM, color-scheme editor, and `plasma-apply-colorscheme`.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; install/import/export/edit/remove scheme strings.
- **Dependencies:** KCM backend (`colors.cpp`), editor UIs (`scmeditor*`, `preview.ui`, `setpreview.ui`), CLI apply/list/accent handling.
- **Integration role:** Core theme pipeline text for Plasma appearance customization and scheme tooling.
- **Risks & study notes:** Large surface with many new strings, some `fuzzy`/empty tooltips; POT 2026 vs PO 2024 suggests translation drift risk.

### `sources/desktop/plasma-workspace/po/id/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser (browser, mail, calendar, file manager, etc.).
- **Important symbols/config:** Component chooser classes (`componentchooser*`), MIME mismatch warnings in `ui/main.qml`, override actions in `ComponentOverlay.qml`.
- **Dependencies:** MIME association logic and application-desktop metadata.
- **Integration role:** Controls system default handlers and communicates compatibility to user.
- **Risks & study notes:** Some `fuzzy` entries (e.g., calendar); ensure “default” vs “baku” terminology is consistent.

### `sources/desktop/plasma-workspace/po/id/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM, install/remove flows, launch-feedback settings, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeout entries; pointer terminology updates in UI/CLI strings.
- **Dependencies:** Theme archive handling, XCursor theme sizes (`xcursortheme.cpp`), QML for launch feedback.
- **Integration role:** User-visible text for pointer theme selection + runtime apply behavior.
- **Risks & study notes:** Many `fuzzy` entries from “cursor”→“pointer” migration; verify terminology consistency and archive error wording.

### `sources/desktop/plasma-workspace/po/id/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) selection, install/remove, and apply CLI tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), install/remove status in `kcm.cpp`, `plasma-apply-desktoptheme.cpp` list/apply messages.
- **Dependencies:** Theme package install/download pipeline and QML filtering (light/dark/compatible).
- **Integration role:** Provides strings for Plasma style lifecycle operations.
- **Risks & study notes:** Minor translation quality issues/typos and some `fuzzy` tooltips; check removal-related messages.

### `sources/desktop/plasma-workspace/po/id/kcm_feedback.po`
- **Purpose:** Localization for User Feedback KCM privacy/telemetry consent messaging.
- **Important symbols/config:** Central-disable warning, anonymous-data explanation, “Read more privacy policy”, sent-data view labels.
- **Dependencies:** Plasma feedback UI (`ui/main.qml`) and KDE telemetry framework.
- **Integration role:** Legal/privacy-facing copy for data sharing controls.
- **Risks & study notes:** Main explanatory text changed; some parts are `fuzzy` or split into new strings that may be incomplete.

### `sources/desktop/plasma-workspace/po/id/kcm_fonts.po`
- **Purpose:** Localization for system font roles, anti-aliasing, subpixel rendering, hinting, DPI forcing.
- **Important symbols/config:** `fontssettings.kcfg` roles, `fontsaasettingsbase.kcfg` `forceFontDPI`; `kxftconfig.cpp` option labels.
- **Dependencies:** Fontconfig/X11-side font rendering settings and QML font selectors.
- **Integration role:** User guidance and labels for global typography/rendering behavior.
- **Risks & study notes:** New warnings/tooltips include untranslated/fuzzy entries; this is high-impact UX text and should be reviewed carefully.

### `sources/desktop/plasma-workspace/po/id/kcm_icons.po`
- **Purpose:** Localization for icon theme selection and installation.
- **Important symbols/config:** `iconssettingsbase.kcfg` `Theme`; install pipeline messages in `main.cpp`; remove constraints in `ui/main.qml`.
- **Dependencies:** Icon theme archive extraction and theme registry.
- **Integration role:** Strings for icon-theme management KCM.
- **Risks & study notes:** Some new delete-tooltip strings still empty/fuzzy; verify consistency of “theme installed successfully” statuses.

### `sources/desktop/plasma-workspace/po/id/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, day/night auto-switch flags (`automaticLookAndFeel*`), `--apply`, `--list`, `--resetLayout`.
- **Dependencies:** Theme package engine, idle/time-of-day logic, layout-apply subsystem.
- **Integration role:** Top-level “apply whole appearance stack” UX (colors, icons, style, layout, etc.).
- **Risks & study notes:** Many recently added strings (snapshot/day-night) are untranslated or `fuzzy`; this file has broad user-facing impact.

### `sources/desktop/plasma-workspace/po/id/kcm_nightlight.po`
- **Purpose:** Localization for Night Light/blue-light filter scheduling and temperature controls.
- **Important symbols/config:** Switching mode list (“Always off/on”, sunrise/sunset), day/night Kelvin sliders, configure button.
- **Dependencies:** Night color backend + scheduling/location configuration UI.
- **Integration role:** User control text for circadian color temperature behavior.
- **Risks & study notes:** Several entries are `fuzzy`; mode naming changed over time, so confirm semantic accuracy for on/off vs adaptive modes.

### `sources/desktop/plasma-workspace/po/id/kcm_notifications.po`
- **Purpose:** Localization for Plasma notifications KCM (global + per-app/event settings).
- **Important symbols/config:** DND toggles/auto rules, popup placement/timeout, history/badges, event-level sound/popup settings.
- **Dependencies:** Notification plasmoid presence, application notification event metadata, sound preview integration.
- **Integration role:** Central UX text for notification policy and behavior.
- **Risks & study notes:** Some strings newly introduced or `fuzzy`; verify clarity for DND exceptions and popup positioning controls.

### `sources/desktop/plasma-workspace/po/id/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/format settings and locale generation workflow.
- **Important symbols/config:** Categories (language, numbers, time, currency, measurements, paper, address, phone, binary dialect); helpers (`localectl`, `locale-gen`, Ubuntu package support).
- **Dependencies:** System locale tooling, package manager integration, and KCM locale models.
- **Integration role:** Bridge between Plasma UI and OS locale generation/configuration.
- **Risks & study notes:** Operational error messages require precision; some entries are `fuzzy` or have minor wording/typo issues.

### `sources/desktop/plasma-workspace/po/id/kcm_soundtheme.po`
- **Purpose:** Localization for selecting/installing sound themes and previewing sounds.
- **Important symbols/config:** Fallback “FreeDesktop” theme metadata; install status/error strings; preview controls.
- **Dependencies:** Sound theme archive parsing and notification-sound backend.
- **Integration role:** Connects notification audio UX to theme assets.
- **Risks & study notes:** Multiple untranslated `msgstr ""` entries (including install/status UI); high completeness gap.

### `sources/desktop/plasma-workspace/po/id/kcm_style.po`
- **Purpose:** Localization for Qt application style KCM, toolbar/icon display options, and GTK theme page.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes; GTK archive validation.
- **Dependencies:** Qt widget styles, KDE style KCM backend, optional GTK theme integration.
- **Integration role:** Fine-grained application chrome/controls appearance settings.
- **Risks & study notes:** Mostly mature, but check minor wording quality and older legacy terminology in remaining strings.

### `sources/desktop/plasma-workspace/po/id/kcm_users.po`
- **Purpose:** Localization for user account management KCM (create/edit/delete users, passwords, avatars, fingerprints).
- **Important symbols/config:** Fingerprint enrollment feedback/error taxonomy, account type logic, deletion safeguards, KWallet prompt.
- **Dependencies:** User account backend/polkit, fingerprint device service, image crop/resize pipeline.
- **Integration role:** Security-sensitive account management UX text.
- **Risks & study notes:** Some newly added safety dialogs/tooltips appear untranslated; ensure critical warnings are fully localized and unambiguous.

### `sources/desktop/plasma-workspace/po/id/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer CLI help text.
- **Important symbols/config:** Module listing and startup-run options in `main.cpp`.
- **Dependencies:** KCM startup infrastructure.
- **Integration role:** Developer/admin-facing command-line diagnostics.
- **Risks & study notes:** PO is old (2018) vs POT 2025; likely stale coverage for newer strings.

### `sources/desktop/plasma-workspace/po/id/kded_devicenotifications.po`
- **Purpose:** Localization for USB/display connect/disconnect notifications from a KDED module.
- **Important symbols/config:** Titles “Display Detected/Removed”, “USB Device Detected/Removed”, per-device `%1` messages.
- **Dependencies:** Hardware event detection (likely Solid/udev/display hotplug).
- **Integration role:** Runtime system notifications for device state changes.
- **Risks & study notes:** Several `fuzzy` entries due wording changes (plugged/unplugged vs connected/disconnected); semantic accuracy is important.

### `sources/desktop/plasma-workspace/po/id/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation reminder notification.
- **Important symbols/config:** Notification title/body and action buttons (“Donate…”, “No Thanks”).
- **Dependencies:** KDED scheduled notification module.
- **Integration role:** Non-core but user-visible outreach message.
- **Risks & study notes:** Minor `fuzzy` change in donate button punctuation/ellipsis; low technical risk.

### `sources/desktop/plasma-workspace/po/id/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-based time zone daemon feedback.
- **Important symbols/config:** OSD text for timezone/clock change; refresh-in-progress and invalid-timezone errors.
- **Dependencies:** Geolocation + timezone resolution services and clock update path.
- **Integration role:** User feedback when timezone auto-adjustment occurs.
- **Risks & study notes:** Small file, focused scope; verify terse OSD phrasing remains clear.

