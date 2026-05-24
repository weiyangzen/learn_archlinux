# Research: sources/desktop/plasma-workspace/po/sk/kded_devicenotifications.po

Source group: `group-012997-d6afa2d1130f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/sk/freespacenotifier.po`
- **Purpose:** Slovak localization for Plasma low-disk-space notifier UI, settings, and notification text.
- **Important symbols/config:** Strings tied to `freespacenotifier.cpp`, `module.cpp`, `.kcfg` entries (`minimumSpace`, `minimumSpacePercentage`, `enableNotification`), and prefs UI labels/suffixes (`MiB`, `%`).
- **Dependencies:** KDE i18n system (`kde-format`), KConfigXT metadata (`.kcfg`), and notifier module/action names.
- **Integration role:** Provides user-facing wording for disk warning actions (open Filelight/file manager, configure warning) and partition-specific warning messages.
- **Risks/study notes:** `PO-Revision-Date` (2021) is much older than POT (2025), so newer source strings may be under-reviewed.

## `sources/desktop/plasma-workspace/po/sk/kcm_autostart.po`
- **Purpose:** Slovak translations for Autostart KCM (apps/scripts/unit control, logs, state labels).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`, state labels in `unit.cpp`, main/add/remove UI flows in `ui/main.qml`, unit controls in `ui/entry.qml`.
- **Dependencies:** QML UI, systemd unit status/control concepts, journal/log loading.
- **Integration role:** Localizes both classic autostart item management and runtime unit status operations.
- **Risks/study notes:** Text mentions executable requirements and delayed details until reboot; correctness matters for troubleshooting UX. PO date (2023) vs POT (2025) indicates possible drift.

## `sources/desktop/plasma-workspace/po/sk/kcm_colors.po`
- **Purpose:** Large Slovak catalog for color scheme KCM, color editor utility, previews, and CLI apply tool.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent flags), editor dialogs (`scmeditor*`), `plasma-apply-colorscheme.cpp` options/messages.
- **Dependencies:** KDE color scheme infrastructure, QML + Qt Widgets editor UIs, CLI tooling.
- **Integration role:** Covers install/import/delete/edit/apply flows and detailed preview semantics (roles like Active/Visited/Negative/Neutral/Positive).
- **Risks/study notes:** Several strings appear mistranslated or partially English (e.g., delete tooltip text). Very broad surface area; high regression risk from stale translations.

## `sources/desktop/plasma-workspace/po/sk/kcm_componentchooser.po`
- **Purpose:** Slovak localization for default application/component chooser (browser, mail, terminal, media, etc.).
- **Important symbols/config:** Component chooser classes (`componentchooser*.cpp`), MIME-association detail overlay (`ui/ComponentOverlay.qml`), category layout in `ui/main.qml`.
- **Dependencies:** MIME association model, default-app backend logic, QML config pages.
- **Integration role:** Localizes both high-level defaults and per-MIME reassignment warnings/actions.
- **Risks/study notes:** Some strings look semantically off in Slovak (e.g., calendar text mirroring dialer wording). Check for truncation/concatenation issues in MIME warning line.

## `sources/desktop/plasma-workspace/po/sk/kcm_cursortheme.po`
- **Purpose:** Slovak strings for cursor theme KCM, cursor-theme CLI apply tool, and launch feedback dialog.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeouts, install/overwrite/restart messages.
- **Dependencies:** Cursor theme archive install logic, Plasma session apply tool, QML dialogs.
- **Integration role:** Supports selecting/removing/installing cursor themes and configuring launch feedback animations.
- **Risks/study notes:** Multiple tooltip translations appear copied from unrelated strings (“Názov aktuálnej témy kurzora”), likely localization quality issue.

## `sources/desktop/plasma-workspace/po/sk/kcm_desktoptheme.po`
- **Purpose:** Slovak localization for Plasma Style (desktop theme) KCM and CLI apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), install/remove/apply/list messages, UI filters (light/dark/compatible).
- **Dependencies:** Plasma theme package management, QML KCM UI, CLI utility.
- **Integration role:** Provides user messaging for installing/removing/applying Plasma styles and file import flow.
- **Risks/study notes:** Some delete tooltips include English fragments (“delete system-installed…”), indicating untranslated/mixed entries.

## `sources/desktop/plasma-workspace/po/sk/kcm_feedback.po`
- **Purpose:** Slovak localization for User Feedback privacy/telemetry KCM.
- **Important symbols/config:** Main explanatory privacy text, central-disable notice, “view sent data” labels.
- **Dependencies:** KDE user feedback framework and QML settings page.
- **Integration role:** Critical consent/clarity layer for telemetry settings.
- **Risks/study notes:** PO revision is very recent (2026-04-10), likely comparatively up to date and lower drift risk.

## `sources/desktop/plasma-workspace/po/sk/kcm_fonts.po`
- **Purpose:** Slovak translations for fonts KCM (font roles, anti-aliasing, subpixel, hinting, forced DPI).
- **Important symbols/config:** `fontsaasettingsbase.kcfg` (`forceFontDPI`), `fontssettings.kcfg` role fonts, subpixel/hinting enums in `kxftconfig.cpp`, warnings in `ui/main.qml`.
- **Dependencies:** Font rendering config (X11-specific DPI force), QML UI, Xft-related backend.
- **Integration role:** Localizes high-impact readability/rendering settings and user guidance.
- **Risks/study notes:** POT is very recent (2026-05-21) while PO is 2023, so new behavior text may be under-translated or outdated.

## `sources/desktop/plasma-workspace/po/sk/kcm_icons.po`
- **Purpose:** Slovak localization for icon theme KCM install/remove/select flows.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), install-progress strings in `main.cpp`, removal restrictions and file chooser in QML.
- **Dependencies:** Icon theme archive handling and KDE theme registry.
- **Integration role:** User messaging for icon theme lifecycle and eligibility constraints (active/system themes cannot be deleted).
- **Risks/study notes:** Some tooltips are incorrect placeholders (e.g., active theme tooltip equals “Name of current icon theme”); cleanup needed.

## `sources/desktop/plasma-workspace/po/sk/kcm_lookandfeel.po`
- **Purpose:** Slovak localization for Global Theme KCM, day/night switching, and `lnftool`.
- **Important symbols/config:** `lookandfeelsettings.kcfg` (`lookAndFeelPackage`, light/dark alternates, automatic switching and idle interval), apply/list/reset options in `tool/lnftool.cpp`.
- **Dependencies:** Global theme packaging, QML workflows, day/night scheduler integration.
- **Integration role:** Central UX for applying complete appearance bundles and optional timed light/dark behavior.
- **Risks/study notes:** Includes advanced destructive warning (desktop layout reset); translation accuracy is high-impact for preventing accidental data/layout loss.

## `sources/desktop/plasma-workspace/po/sk/kcm_nightlight.po`
- **Purpose:** Slovak localization for Night Light (blue-light filter) UI and temperature/schedule controls.
- **Important symbols/config:** Switching mode list, day/night temperature sliders (`%1 K`), transition status text.
- **Dependencies:** Night color backend + QML control panel.
- **Integration role:** User-facing controls for enabling/disabling schedule and tuning warmth.
- **Risks/study notes:** Clear translation bug: “Always on” is translated as “Vždy vypnuté” (always off), which can invert user intent.

## `sources/desktop/plasma-workspace/po/sk/kcm_nighttime.po`
- **Purpose:** Slovak translations for new shared day/night cycle KCM (sunrise/sunset basis, location/manual modes).
- **Important symbols/config:** Sunrise/sunset/custom-time controls, transition duration, location provider privacy text, map interaction labels.
- **Dependencies:** Geo/time services (GeoClue2 or other provider), world map UI, day-night consumers (Night Light, dynamic wallpapers).
- **Integration role:** Cross-feature timing coordinator for time-based UX.
- **Risks/study notes:** New file (2026) with fresh PO revision; good recency, but provider-specific privacy wording should be reviewed carefully.

## `sources/desktop/plasma-workspace/po/sk/kcm_notifications.po`
- **Purpose:** Slovak localization for notifications KCM (DND, popup behavior, app-specific rules, sounds/badges/history).
- **Important symbols/config:** Global toggles, auto-DND conditions (mirroring/share/fullscreen), popup timeout/location, per-event options in `ApplicationConfiguration.qml`.
- **Dependencies:** Plasma notifications widget/service, source model for apps/system services, sound preview path.
- **Integration role:** Primary control surface for notification policy and per-app overrides.
- **Risks/study notes:** POT (2026) vs PO (2023) suggests drift risk; incorrect or stale wording here directly affects user trust in DND behavior.

## `sources/desktop/plasma-workspace/po/sk/kcm_regionandlang.po`
- **Purpose:** Slovak localization for language/locale formats KCM (language ordering, locale categories, examples, package generation errors).
- **Important symbols/config:** Models (`optionsmodel`, `localelistmodel`, `binarydialectmodel`), locale-gen/helper and distro-specific installer messages, per-category locale override UI.
- **Dependencies:** System locale tools (`localectl`, `locale-gen`), package manager hooks (Ubuntu helper), QML pages.
- **Integration role:** Bridges GUI locale preferences with system-level locale generation and support package installation.
- **Risks/study notes:** Many operational error strings; precise translation is crucial for debugging failed locale setup.

## `sources/desktop/plasma-workspace/po/sk/kcm_soundtheme.po`
- **Purpose:** Slovak localization for sound theme KCM (install/select/preview notification sounds).
- **Important symbols/config:** Fallback theme metadata (“FreeDesktop”), archive install statuses, preview/error messages, file chooser patterns.
- **Dependencies:** Sound theme archive parser/player, QML preview controls.
- **Integration role:** Controls event sound branding and notification sound enablement.
- **Risks/study notes:** Multiple untranslated English fragments in Slovak `msgstr` (e.g., “Choose Sound Theme”, “Theme Files…”, some status strings), indicating incomplete localization.

## `sources/desktop/plasma-workspace/po/sk/kcm_style.po`
- **Purpose:** Slovak localization for application style KCM (Qt widget style, icons in menus/buttons, toolbar label policy, GTK style bridge).
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icon visibility, toolbar label modes), GTK archive validation/install flow.
- **Dependencies:** Qt style plugins, optional GTK theme integration, QML settings pages.
- **Integration role:** Provides consistent wording for cross-toolkit styling and toolbar/icon behavior.
- **Risks/study notes:** POT 2025 with PO 2023 suggests newer options may lag; style config dialog errors should remain very clear for recoverability.

## `sources/desktop/plasma-workspace/po/sk/kcm_users.po`
- **Purpose:** Slovak localization for Users KCM (account CRUD, password changes, avatars, fingerprint enrollment).
- **Important symbols/config:** Fingerprint state/error messages (`fingerprintmodel.cpp`), user detail actions and safeguards (`UserDetailsPage.qml`), wallet password prompt, image crop/resize errors.
- **Dependencies:** System account backend, fprint stack, KWallet integration, image handling.
- **Integration role:** High-stakes account administration and authentication UX.
- **Risks/study notes:** Safety-critical warnings are present (cannot delete self, logged-in user handling, admin-account minimum); translation correctness directly affects system access safety.

## `sources/desktop/plasma-workspace/po/sk/kcm_wallpaper.po`
- **Purpose:** Slovak localization for wallpaper KCM shell UI.
- **Important symbols/config:** Basic labels for wallpaper page, “set for all screens”, wallpaper type selector, plugin acquisition.
- **Dependencies:** Wallpaper plugin architecture and QML host KCM.
- **Integration role:** Entry-point localization for wallpaper plugin selection/config.
- **Risks/study notes:** Very small/new file (2026 revision), likely low complexity but depends on plugin-provided strings elsewhere.

## `sources/desktop/plasma-workspace/po/sk/kcminit.po`
- **Purpose:** Slovak localization for `kcminit` startup initializer CLI tool.
- **Important symbols/config:** Tool description, startup module listing option, module argument label.
- **Dependencies:** Plasma startup pipeline and control module initialization.
- **Integration role:** Developer/admin-facing startup diagnostics and targeted module init.
- **Risks/study notes:** Very old PO revision (2015) versus POT 2025; likely stale and may miss newer CLI strings.

## `sources/desktop/plasma-workspace/po/sk/kded_devicenotifications.po`
- **Purpose:** Slovak localization for KDED device notifications (display/USB connect/disconnect events).
- **Important symbols/config:** Notification titles and bodies for detected/removed displays and USB devices.
- **Dependencies:** KDED hardware event monitoring and Plasma notification service.
- **Integration role:** User-visible hardware hotplug feedback.
- **Risks/study notes:** Includes one fuzzy obsolete entry; verify active strings for consistency and tense/person agreement.

## `sources/desktop/plasma-workspace/po/sk/kded_donationmessage.po`
- **Purpose:** Slovak localization for KDE donation reminder notification.
- **Important symbols/config:** Notification title/body and compact action button labels.
- **Dependencies:** KDED periodic messaging + notification action handling.
- **Integration role:** Fundraising prompt UX.
- **Risks/study notes:** Action labels intentionally short; translation should stay concise to avoid truncation in notifications.

## `sources/desktop/plasma-workspace/po/sk/kded_geotimezoned.po`
- **Purpose:** Slovak localization for geolocation-based timezone daemon messaging.
- **Important symbols/config:** OSD messages for timezone/clock changes and refresh/error status lines.
- **Dependencies:** Geotimezone service, timezone resolver, OSD/notification display.
- **Integration role:** Explains automatic timezone adjustments to users and surfaces refresh-state errors.
- **Risks/study notes:** New 2026 file; monitor for terminology consistency with other time/location modules (`kcm_nighttime`, clock settings).

