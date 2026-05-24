# Research: sources/desktop/plasma-workspace/po/ia/kded_devicenotifications.po

Source group: `group-012833-10ae5afec3ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ia/freespacenotifier.po`
- **Purpose:** Interlingua translations for Plasma free-space notifier UI, settings, and warning notifications.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions like “Open in Filelight”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier_prefs_base.ui`, KDE i18n extraction (`#, kde-format`).
- **Integration role:** Localizes runtime low-disk alerts and KCM preference labels in Plasma workspace.
- **Risks/study notes:** Placeholder-heavy disk messages (`%1/%2/%3`) must remain consistent; obsolete entries (`#~`) show behavior history and can help regressions tracking.

### `sources/desktop/plasma-workspace/po/ia/kcm_autostart.po`
- **Purpose:** Interlingua strings for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** validation errors in `autostartmodel.cpp`; unit states in `unit.cpp`; main workflows in `ui/main.qml` and `ui/entry.qml`.
- **Dependencies:** QML UI, systemd unit status/log integration, file permission/executable checks.
- **Integration role:** User-facing language layer for startup/login/logout automation management.
- **Risks/study notes:** Many technical verbs (“Start/Stop/Refresh”, login/logout script distinctions) require consistent terminology; malformed spacing/punctuation in some translations suggests QA pass value.

### `sources/desktop/plasma-workspace/po/ia/kcm_colors.po`
- **Purpose:** Very broad localization for Color Scheme KCM, scheme editor, previews, CLI apply tool.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent), editor tabs/options/effects, `plasma-apply-colorscheme.cpp` CLI strings.
- **Dependencies:** KCM UI/QML, Qt Designer `.ui` files, color editor utility, command-line helper.
- **Integration role:** Covers both GUI and CLI color workflows, including install/import/delete/apply feedback.
- **Risks/study notes:** High placeholder/context density (`msgctxt` heavy); translation consistency across “View/Window/Button/Selection” roles is critical to avoid user confusion.

### `sources/desktop/plasma-workspace/po/ia/kcm_componentchooser.po`
- **Purpose:** Translations for default-application/component chooser KCM.
- **Important symbols/config:** component chooser classes (browser, email, terminal, PDF, etc.), MIME association warnings, “Force/Open All in %1”.
- **Dependencies:** QML front-end (`ComponentOverlay.qml`, `main.qml`), component model classes.
- **Integration role:** Localizes workflow for selecting preferred handlers and resolving MIME mismatches.
- **Risks/study notes:** Correctness of action wording matters (forced reassignment can be destructive); keep MIME-related phrasing precise.

### `sources/desktop/plasma-workspace/po/ia/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM + launch feedback dialog + cursor CLI apply tool.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), launch feedback timeout settings, install/remove theme flows.
- **Dependencies:** QML pages, cursor theme archive handling, `plasma-apply-cursortheme.cpp`.
- **Integration role:** User-visible strings for cursor theme selection, installation, and behavior tuning.
- **Risks/study notes:** Restart-required warnings appear in multiple paths; keep messaging aligned to avoid ambiguity.

### `sources/desktop/plasma-workspace/po/ia/kcm_desktoptheme.po`
- **Purpose:** Interlingua for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** `desktopthemesettings.kcfg` `name`; filters (light/dark/color-scheme-compatible); install/remove/edit actions.
- **Dependencies:** KCM backend `kcm.cpp`, QML UI, CLI apply helper.
- **Integration role:** Localization for theme lifecycle (list/apply/install/remove) in GUI and CLI.
- **Risks/study notes:** Theme deletion constraints (active/system-installed) are safety-critical; translations should keep prohibition clear.

### `sources/desktop/plasma-workspace/po/ia/kcm_feedback.po`
- **Purpose:** Strings for User Feedback KCM (telemetry consent and transparency).
- **Important symbols/config:** central-disable warning, privacy explanation, sent-data view labels.
- **Dependencies:** QML-only surface (`ui/main.qml`), KDE feedback framework.
- **Integration role:** Presents consent/privacy messaging in localized form.
- **Risks/study notes:** Privacy wording is sensitive; one suspicious translation (`"View sent data:" -> "1"`) indicates a likely localization defect worth follow-up.

### `sources/desktop/plasma-workspace/po/ia/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font roles, anti-aliasing, hinting, subpixel, DPI).
- **Important symbols/config:** `fontssettings.kcfg` font roles; `fontsaasettingsbase.kcfg` DPI forcing; rendering mode enumerations in `kxftconfig.cpp`.
- **Dependencies:** QML UI, X11-specific DPI semantics, font rendering backend options.
- **Integration role:** Localized controls for typography/readability system-wide.
- **Risks/study notes:** Technical tooltip accuracy is important; wrong wording can mislead users into harmful DPI overrides.

### `sources/desktop/plasma-workspace/po/ia/kcm_icons.po`
- **Purpose:** Interlingua strings for icon theme KCM (install/list/remove).
- **Important symbols/config:** `iconssettingsbase.kcfg` current icon theme; archive validation/install progress strings.
- **Dependencies:** backend in `main.cpp`, QML UI.
- **Integration role:** Localizes icon theme management workflow and status.
- **Risks/study notes:** Archive format/file filter strings should stay precise to reduce user import errors.

### `sources/desktop/plasma-workspace/po/ia/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme (Look and Feel) KCM and `lnftool`.
- **Important symbols/config:** `lookandfeelsettings.kcfg` for normal/light/dark automatic switching and idle behavior; snapshot/save theme flows.
- **Dependencies:** multiple QML pages (static/day-night/options/snapshot), CLI tool (`tool/lnftool.cpp`).
- **Integration role:** Bridges top-level theming orchestration across appearance/layout modules.
- **Risks/study notes:** Many irreversible/destructive warnings (layout reset) require strong clarity; check consistency between simple and advanced apply options.

### `sources/desktop/plasma-workspace/po/ia/kcm_nightlight.po`
- **Purpose:** Translations for Night Light KCM (blue-light filter and temperatures).
- **Important symbols/config:** switching modes (always on/off, sunrise/sunset), day/night Kelvin sliders, transition status text.
- **Dependencies:** QML UI (`DayNightView.qml`, `main.qml`), daytime cycle backend.
- **Integration role:** Localized exposure of color-temperature controls.
- **Risks/study notes:** Temporal phrasing around transitions should be exact to prevent schedule misunderstanding.

### `sources/desktop/plasma-workspace/po/ia/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle settings (sunrise/sunset source, geolocation/manual times).
- **Important symbols/config:** mode selection, sunrise/sunset labels, transition duration, auto/manual location, latitude/longitude, polar-day/night warnings.
- **Dependencies:** GeoClue/GeoIP messaging, map UI (`WorldMap.qml`), sun path visualization.
- **Integration role:** Provides common scheduling foundation used by time-based features (Night Light, dynamic wallpaper, etc.).
- **Risks/study notes:** Location privacy text and edge-case messages (polar regions) are high-impact and should remain unambiguous.

### `sources/desktop/plasma-workspace/po/ia/kcm_notifications.po`
- **Purpose:** Interlingua for Notifications KCM (global behavior + per-app/per-event settings).
- **Important symbols/config:** Do Not Disturb toggles/auto-enable conditions, popup timeout/location/history/badges, event sound controls.
- **Dependencies:** `kcm.cpp`, `sourcesmodel.cpp`, several QML pages.
- **Integration role:** Localizes central notification policy UI across Plasma and app-specific sources.
- **Risks/study notes:** Behavior toggles are nuanced; wording must distinguish popup visibility vs history vs DND exceptions.

### `sources/desktop/plasma-workspace/po/ia/kcm_regionandlang.po`
- **Purpose:** Extensive localization for Region & Language KCM and locale generation helpers.
- **Important symbols/config:** language list/order, locale categories (numbers/time/currency/etc.), binary dialects (IEC/JEDEC/SI), locale generation/install errors.
- **Dependencies:** multiple C++ models (`optionsmodel`, `localelistmodel`, `localegenhelper`, Ubuntu-specific generator), QML pages.
- **Integration role:** User-facing localization for system locale selection and format inheritance.
- **Risks/study notes:** This file affects critical system setup flows; error strings around `localectl`, `locale-gen`, package installation should be reviewed carefully.

### `sources/desktop/plasma-workspace/po/ia/kcm_soundtheme.po`
- **Purpose:** Translation for sound theme KCM (theme selection, install, preview, fallback).
- **Important symbols/config:** fallback “FreeDesktop” theme, install/archive status, notification sounds enable toggle, preview errors.
- **Dependencies:** `kcm_soundtheme.cpp`, QML UI audio preview interactions.
- **Integration role:** Localizes sound identity and feedback customization.
- **Risks/study notes:** Preview-failure diagnostics should remain faithful; currently one quote typo (`"%1!`) suggests minor QA issue.

### `sources/desktop/plasma-workspace/po/ia/kcm_style.po`
- **Purpose:** Localization for Application Style KCM, including GTK theme integration and icon/toolbar options.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar labels), GTK archive checks.
- **Dependencies:** C++ style backend, QML pages (`GtkStylePage`, `EffectSettingsPopup`), Qt `.ui` preview.
- **Integration role:** Provides text for style selection/configuration across Qt and GTK presentation surfaces.
- **Risks/study notes:** Terminology consistency for toolbar label modes (none/text/beside/below) is important for discoverability.

### `sources/desktop/plasma-workspace/po/ia/kcm_users.po`
- **Purpose:** Localization for Users KCM (account management, avatar, password, fingerprint enrollment).
- **Important symbols/config:** fingerprint error states and guidance, account type changes, delete-user safeguards, KWallet password prompt.
- **Dependencies:** C++ models (`fingerprintmodel`, `user`, `usermodel`) + many QML dialogs/pages.
- **Integration role:** Covers privileged account operations and biometric UX messaging.
- **Risks/study notes:** Security-sensitive strings (deletion, privilege, auth) need careful validation; many conditional warnings make context fidelity essential.

### `sources/desktop/plasma-workspace/po/ia/kcm_wallpaper.po`
- **Purpose:** Minimal localization for Wallpaper KCM shell page.
- **Important symbols/config:** title, “set for all screens”, wallpaper type selector, plugin acquisition.
- **Dependencies:** `ui/main.qml` and wallpaper plugin ecosystem.
- **Integration role:** User-facing entry points for wallpaper plugin/type management.
- **Risks/study notes:** Small file but central UX labels; “all screens” wording should stay explicit for multi-monitor behavior.

### `sources/desktop/plasma-workspace/po/ia/kcminit.po`
- **Purpose:** Translations for `kcminit` startup initializer utility.
- **Important symbols/config:** tool description, “list startup modules”, “module to run”.
- **Dependencies:** `main.cpp` CLI path.
- **Integration role:** Localizes diagnostic/admin CLI surface for control-module startup initialization.
- **Risks/study notes:** PO is older (2021 revision) than POT date in header; likely translation lag risk.

### `sources/desktop/plasma-workspace/po/ia/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device plug/unplug notifications (display + USB).
- **Important symbols/config:** titles/body for connected/disconnected events with optional `%1` device name.
- **Dependencies:** `devicenotifications.cpp`, notification subsystem.
- **Integration role:** Runtime hotplug feedback text layer.
- **Risks/study notes:** Event symmetry (connected vs disconnected) should be maintained; includes a fuzzy obsolete variant indicating prior wording changes.

### `sources/desktop/plasma-workspace/po/ia/kded_donationmessage.po`
- **Purpose:** Strings for KDE donation reminder notification.
- **Important symbols/config:** notification title/body and two action buttons (“Donate…”, dismiss).
- **Dependencies:** `donationmessage.cpp`, system notifications.
- **Integration role:** Localized fundraising prompt in Plasma session context.
- **Risks/study notes:** CTA brevity is intentional; tone/localization quality can affect user trust and engagement.

### `sources/desktop/plasma-workspace/po/ia/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-driven timezone daemon messages.
- **Important symbols/config:** OSD strings for timezone/clock updates; refresh-in-progress and invalid-timezone errors.
- **Dependencies:** `geotimezonemodule.cpp`, geolocation/timezone backend.
- **Integration role:** User-visible status for automatic timezone correction.
- **Risks/study notes:** Short OSD messages must remain concise and precise; mis-translation here can cause user concern about unexpected time changes.

