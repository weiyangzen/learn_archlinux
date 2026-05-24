# Research: sources/desktop/plasma-workspace/po/fi/kded_devicenotifications.po

Source group: `group-012799-896a12409bd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/fi/freespacenotifier.po`
- **Purpose:** Finnish localization for low-disk-space notifier UI, actions, and settings text.
- **Important symbols/config:** References `freespacenotifier.kcfg` entries `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; action labels from `freespacenotifier.cpp` and warning strings from `module.cpp`.
- **Dependencies:** KDE i18n pipeline (`kde-format`), KConfigXT (`.kcfg`), Qt UI (`.ui`) strings.
- **Integration role:** Supplies runtime UI/notification text for Free Space notifier KCM/notifier flow.
- **Risks/study notes:** Contains obsolete (`#~`) legacy strings; verify current warning logic wording still matches “both MiB and %” behavior.

### `sources/desktop/plasma-workspace/po/fi/kcm_autostart.po`
- **Purpose:** Finnish translations for Autostart KCM (apps/scripts/systemd units, logs, controls).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; runtime unit states in `unit.cpp`; major UI flow in `ui/main.qml` and `ui/entry.qml`.
- **Dependencies:** QML UI, systemd unit status/log retrieval, KDE i18n contexts (`@label`, `@action`).
- **Integration role:** User-facing layer for startup/logout script and autostart unit management.
- **Risks/study notes:** Includes translator ambiguity note around “run at login/logout”; semantics around executable requirement should be checked for clarity in Finnish.

### `sources/desktop/plasma-workspace/po/fi/kcm_colors.po`
- **Purpose:** Large Finnish catalog for Color Scheme KCM + color-scheme editor + CLI apply tool text.
- **Important symbols/config:** `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, wallpaper accent flags); `plasma-apply-colorscheme.cpp` CLI messages; extensive editor UI labels/tooltips.
- **Dependencies:** KCM UI (QML), editor UI (`.ui`), config storage, command-line utility.
- **Integration role:** Covers installation, editing, preview, removal restrictions, accent behavior, and CLI feedback.
- **Risks/study notes:** Has `#, fuzzy` and some empty `msgstr` entries (e.g., new delete/tooltips/read-only error), plus one duplicated sentence in a translation string; high-priority cleanup target.

### `sources/desktop/plasma-workspace/po/fi/kcm_componentchooser.po`
- **Purpose:** Finnish localization for Default Applications selector (browser, mail, terminal, map, etc.).
- **Important symbols/config:** Component chooser classes per app type; MIME reassignment details in `ui/ComponentOverlay.qml`; category sections in `ui/main.qml`.
- **Dependencies:** MIME association subsystem, QML UI, KDE component chooser backends.
- **Integration role:** Enables default app selection and per-MIME compatibility warnings.
- **Risks/study notes:** Some `fuzzy`/empty translations (e.g., calendar label); verify “Phone Numbers” category wording remains consistent with dialer semantics.

### `sources/desktop/plasma-workspace/po/fi/kcm_cursortheme.po`
- **Purpose:** Finnish strings for pointer theme KCM and launch feedback dialog.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `plasma-apply-cursortheme.cpp` CLI messages, launch feedback options.
- **Dependencies:** Pointer theme installer/validator, QML settings UI, KConfig.
- **Integration role:** Supports theme install/remove/apply and pointer feedback animation configuration.
- **Risks/study notes:** Ongoing terminology migration from “cursor” to “pointer” shows many `fuzzy` entries; consistency pass needed to avoid mixed vocabulary.

### `sources/desktop/plasma-workspace/po/fi/kcm_desktoptheme.po`
- **Purpose:** Finnish localization for Plasma Style (desktop theme) KCM and apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), install/remove/apply messages in `kcm.cpp` and `plasma-apply-desktoptheme.cpp`.
- **Dependencies:** Theme package management, QML filtering UI (light/dark/compatible), CLI tool.
- **Integration role:** Text layer for selecting/installing/removing Plasma styles.
- **Risks/study notes:** New delete-guard tooltips include unfinished/empty translations; check polish for “style” vs “theme” terminology.

### `sources/desktop/plasma-workspace/po/fi/kcm_feedback.po`
- **Purpose:** Finnish translations for User Feedback KCM privacy/telemetry consent UI.
- **Important symbols/config:** Central-disable warning, anonymous-data explanation, privacy-policy link text.
- **Dependencies:** QML UI and KDE feedback framework presentation.
- **Integration role:** User comprehension and trust messaging for telemetry controls.
- **Risks/study notes:** PO revision is old (2022) vs POT 2026; several newer strings are `fuzzy`/empty and likely stale.

### `sources/desktop/plasma-workspace/po/fi/kcm_fonts.po`
- **Purpose:** Finnish localization for Fonts KCM (font roles, AA, hinting, subpixel, DPI guidance).
- **Important symbols/config:** `fontssettings.kcfg` and `fontsaasettingsbase.kcfg`; option enums in `kxftconfig.cpp`; safety/usability warnings in `ui/main.qml`.
- **Dependencies:** Fontconfig/Xft-related settings, QML UI, scaling integration.
- **Integration role:** Communicates rendering tradeoffs and system-wide font role configuration.
- **Risks/study notes:** Translator comments indicate unresolved term choices (“Display” typeface); ensure consistency and avoid misleading users.

### `sources/desktop/plasma-workspace/po/fi/kcm_icons.po`
- **Purpose:** Finnish strings for icon theme KCM install/remove workflow.
- **Important symbols/config:** `iconssettingsbase.kcfg` current theme key; archive validation/install messages in `main.cpp`; delete guard tooltips in QML.
- **Dependencies:** Icon theme archive handling, KCM QML UI.
- **Integration role:** User-facing text for icon theme management.
- **Risks/study notes:** Some new tooltip strings are fuzzy/empty; also translation comment questions `%1` semantics in “Installing %1 theme…”.

### `sources/desktop/plasma-workspace/po/fi/kcm_lookandfeel.po`
- **Purpose:** Finnish localization for Global Theme KCM + `lnftool` CLI.
- **Important symbols/config:** `lookandfeelsettings.kcfg` includes automatic day/night switching and idle-delay controls; UI includes apply scope controls and theme snapshot creation.
- **Dependencies:** Global theme packages, day/night cycle config, desktop layout reset path, QML dialogs.
- **Integration role:** Central orchestration layer for multi-component appearance presets.
- **Risks/study notes:** Multiple newly added strings are still untranslated (empty `msgstr`), especially “Save Current Theme”/snapshot flow; likely user-visible gaps.

### `sources/desktop/plasma-workspace/po/fi/kcm_nightlight.po`
- **Purpose:** Finnish strings for Night Light (blue-light filter) quick settings UI.
- **Important symbols/config:** Mode selector (“Always off/on”, sunrise/sunset), day/night temperature sliders, transition status text.
- **Dependencies:** Day-night timing backend, QML sliders/labels.
- **Integration role:** User-facing control of color-temperature transitions.
- **Risks/study notes:** Contains `fuzzy` on new “Always on” label and Kelvin formatting updates; check for mode-label correctness.

### `sources/desktop/plasma-workspace/po/fi/kcm_nighttime.po`
- **Purpose:** Finnish localization for shared day-night cycle KCM (used by Night Light/dynamic wallpapers).
- **Important symbols/config:** Location-vs-custom time mode, sunrise/sunset/transition duration, manual coordinates, map interaction and polar-day/night warnings.
- **Dependencies:** GeoClue/location service text, map UI, time-field components.
- **Integration role:** Provides common temporal schedule settings consumed by other features.
- **Risks/study notes:** Good coverage, but verify wording of option sentence fragment (“Using custom times”) for Finnish grammar continuity.

### `sources/desktop/plasma-workspace/po/fi/kcm_notifications.po`
- **Purpose:** Finnish strings for Notifications KCM (global behavior + per-app events).
- **Important symbols/config:** Do Not Disturb automation conditions, popup position/timeout, progress badges, per-event sound/popup toggles.
- **Dependencies:** Notification plasmoid presence, source models, QML pages (`SourcesPage`, `ApplicationConfiguration`).
- **Integration role:** Core UX text for notification policy and app-specific overrides.
- **Risks/study notes:** Some recently renamed buttons are marked fuzzy; ensure distinctions between “system” and “applications” configuration pages are clear.

### `sources/desktop/plasma-workspace/po/fi/kcm_regionandlang.po`
- **Purpose:** Finnish localization for Region & Language KCM (locale categories and examples).
- **Important symbols/config:** Models for language/locale/binary dialect; helper error messages (`localectl`, `locale-gen`, package install); category names in `optionsmodel.cpp`.
- **Dependencies:** System locale tooling, distro-specific language package resolver, QML language-selection workflows.
- **Integration role:** Bridges user locale preferences to system locale generation and display formatting previews.
- **Risks/study notes:** Contains critical typo in source-referenced string translation context (`locatectl` vs `localectl` appears in text); also new informational strings are untranslated.

### `sources/desktop/plasma-workspace/po/fi/kcm_soundtheme.po`
- **Purpose:** Finnish strings for Sound Theme KCM (theme install and preview).
- **Important symbols/config:** Fallback `FreeDesktop` theme naming; archive install status paths; UI controls for notification sounds and preview.
- **Dependencies:** Sound theme archive reader/install logic, QML theme selector.
- **Integration role:** Manages system sound theme selection and validation feedback.
- **Risks/study notes:** Many key status/action strings are untranslated (empty `msgstr`), making this file notably incomplete.

### `sources/desktop/plasma-workspace/po/fi/kcm_style.po`
- **Purpose:** Finnish localization for application widget style KCM and GTK style bridge.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icon visibility, toolbar label modes); style config/load errors; GTK theme installer dialogs.
- **Dependencies:** Qt style plugins, GTK theme integration, QML configuration popups.
- **Integration role:** Controls app widget style plus icon/toolbar presentation details.
- **Risks/study notes:** Mostly mature; ensure legacy “Gtk/GNOME” capitalization consistency if upstream UI changed.

### `sources/desktop/plasma-workspace/po/fi/kcm_users.po`
- **Purpose:** Finnish translations for Users KCM: account management, password/avatar, fingerprint enrollment.
- **Important symbols/config:** Fingerprint error/state messages in `fingerprintmodel.cpp`; user CRUD and safeguards in `UserDetailsPage.qml`; image handling failures in `user.cpp`.
- **Dependencies:** Account service backend, polkit/admin auth, fingerprint device stack, QML dialogs.
- **Integration role:** High-impact security/account UX text.
- **Risks/study notes:** Broad coverage is strong; verify long explanatory texts for clarity and edge-case wording (logged-in account deletion, wallet password prompt).

### `sources/desktop/plasma-workspace/po/fi/kcm_wallpaper.po`
- **Purpose:** Finnish localization for Wallpaper KCM shell UI.
- **Important symbols/config:** Core labels: title, “set for all screens”, wallpaper type selector, plugin download action.
- **Dependencies:** Wallpaper plugin infrastructure and QML controls.
- **Integration role:** Minimal but central entry text for wallpaper selection.
- **Risks/study notes:** Small file, low risk; mostly straightforward and current.

### `sources/desktop/plasma-workspace/po/fi/kcminit.po`
- **Purpose:** Finnish strings for `kcminit` startup-initialization CLI tool.
- **Important symbols/config:** Tool description and options (list startup modules / run module).
- **Dependencies:** Startup module execution framework.
- **Integration role:** Mostly developer/admin-facing command-line messaging.
- **Risks/study notes:** PO revision is very old (2008) vs modern POT; likely outdated style and potentially missing new strings.

### `sources/desktop/plasma-workspace/po/fi/kded_devicenotifications.po`
- **Purpose:** Finnish notification texts for device connect/disconnect events (display, USB).
- **Important symbols/config:** Notification titles and bodies in `devicenotifications.cpp`; generic vs named device forms.
- **Dependencies:** KDE daemon device event detection pipeline.
- **Integration role:** Runtime system notifications for hardware hotplug events.
- **Risks/study notes:** Compact and current; ensure consistency between “detected/removed/connected/disconnected” wording for user clarity.

### `sources/desktop/plasma-workspace/po/fi/kded_donationmessage.po`
- **Purpose:** Finnish strings for KDE donation prompt notification.
- **Important symbols/config:** Notification title/body and two action buttons (“Donate…”, “No Thanks”).
- **Dependencies:** KDED notification delivery.
- **Integration role:** Lightweight campaign messaging in system notification channel.
- **Risks/study notes:** Very small scope; keep action labels short as intended by context.

### `sources/desktop/plasma-workspace/po/fi/kded_geotimezoned.po`
- **Purpose:** Finnish localization for geotimezoned daemon OSD/status messages.
- **Important symbols/config:** Time zone changed OSD text, clock changed text, refresh-in-progress and invalid-timezone errors.
- **Dependencies:** Geolocation/timezone detection backend and OSD display channel.
- **Integration role:** User-visible feedback when timezone is auto-adjusted.
- **Risks/study notes:** Check short OSD phrasing readability; strings are concise and likely fit overlay constraints.

