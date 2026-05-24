# Research: sources/desktop/plasma-workspace/po/nl/kded_devicenotifications.po

Source group: `group-012913-6b0da31fe681`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/nl/freespacenotifier.po`
- **Purpose:** Dutch localization for the free-space warning notifier (low disk space alerts and settings UI).
- **Important symbols/config:** Strings map to `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier.kcfg` (`minimumSpace`, `minimumSpacePercentage`, `enableNotification`), and `freespacenotifier_prefs_base.ui`.
- **Dependencies:** KDE i18n, KConfigXT-generated settings, notifier actions (Filelight, file manager).
- **Integration role:** Provides localized runtime notification text with `%1/%2/%3` placeholders for partition name and remaining space.
- **Risks:** Placeholder or unit mistranslation (`MiB`, `%`) can mislead users; old `#~` entries show behavior churn.
- **Study notes:** Threshold logic is dual-condition (absolute MiB + percentage), visible directly from help text.

### `sources/desktop/plasma-workspace/po/nl/kcm_autostart.po`
- **Purpose:** Dutch strings for Autostart KCM (apps/scripts/systemd units at login/logout).
- **Important symbols/config:** Error validation in `autostartmodel.cpp`; unit states/log errors in `unit.cpp`; UI flows in `ui/main.qml` and `ui/entry.qml`.
- **Dependencies:** Systemd unit management, journald log access, file executability checks.
- **Integration role:** Localizes add/remove/start/stop actions, status display, and per-entry diagnostics.
- **Risks:** Ambiguous translation of “active/running” or script phase labels (login/pre-start/logout) can cause wrong user actions.
- **Study notes:** Module supports both startup config and live unit control, not just static file-based autostart.

### `sources/desktop/plasma-workspace/po/nl/kcm_colors.po`
- **Purpose:** Dutch localization for color scheme KCM, color scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent flags), editor dialogs/UI files, install/apply error paths in `colors.cpp`.
- **Dependencies:** KConfig, KColorScheme tooling, filesystem/network for importing schemes, CLI argument parsing.
- **Integration role:** Covers full lifecycle: browse/filter/install/edit/remove schemes and apply accent colors.
- **Risks:** Very high placeholder/context density (`msgctxt` heavy); mistranslating derived-color notes or read-only warnings can break user expectations.
- **Study notes:** Contains both KCM and standalone editor localization, plus command-line UX strings.

### `sources/desktop/plasma-workspace/po/nl/kcm_componentchooser.po`
- **Purpose:** Localization for default application/component selection KCM.
- **Important symbols/config:** Component chooser classes per category (browser, email, terminal, map, etc.); MIME reassignment UI in `ComponentOverlay.qml`.
- **Dependencies:** MIME association system, `.desktop` app metadata, category-specific chooser backends.
- **Integration role:** Bridges high-level “default app” picks with file-type association consistency checks.
- **Risks:** Wording around “force open” and unsupported MIME handling can imply stronger guarantees than backend can provide.
- **Study notes:** Clear split between category selection UI and detailed MIME conflict remediation dialog.

### `sources/desktop/plasma-workspace/po/nl/kcm_cursortheme.po`
- **Purpose:** Dutch translations for cursor theme KCM and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), launch feedback settings (`cursorTimeout`, `taskbarTimeout`), install/remove flow and restart notices.
- **Dependencies:** Cursor theme archives, icon/theme dirs, session reload behavior, XCursor size availability.
- **Integration role:** Handles theme selection, size override, launch-feedback tuning, and CLI automation.
- **Risks:** Restart requirement text is operationally critical; wrong translation can cause “applied but not visible” confusion.
- **Study notes:** KCM includes an embedded launch-feedback configuration dialog, not purely cursor visuals.

### `sources/desktop/plasma-workspace/po/nl/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`Theme.name`), install/remove status in `kcm.cpp`, filter modes in `ui/main.qml`.
- **Dependencies:** Theme package management (download/unpack/remove), Plasma session theme switching.
- **Integration role:** User-facing messages for selecting, installing, deleting, and CLI-applying Plasma styles.
- **Risks:** Difference between “theme installed” and “theme applied” can be lost if translated loosely.
- **Study notes:** Includes compatibility filter (“Follows color scheme”), indicating tighter coupling with color system than older style pickers.

### `sources/desktop/plasma-workspace/po/nl/kcm_feedback.po`
- **Purpose:** Dutch localization for User Feedback privacy/telemetry KCM.
- **Important symbols/config:** Central-disable warning, privacy explainer, sent-data view labels.
- **Dependencies:** KDE user-feedback framework and distro policy controls.
- **Integration role:** Communicates opt-in telemetry scope and anonymity guarantees.
- **Risks:** Privacy text precision is high-stakes; mistranslation can create legal/compliance ambiguity.
- **Study notes:** Scope appears Plasma-focused and intentionally minimal in controls in this catalog slice.

### `sources/desktop/plasma-workspace/po/nl/kcm_fonts.po`
- **Purpose:** Localization for font selection/antialiasing/hinting/DPI KCM.
- **Important symbols/config:** `fontssettings.kcfg` font roles; `fontsaasettingsbase.kcfg` DPI forcing; rendering mode enums in `kxftconfig.cpp`.
- **Dependencies:** Fontconfig/X11 DPI behavior, global scaling subsystem, Qt font rendering pipeline.
- **Integration role:** Exposes typography policy and rendering hints with warnings for usability edge cases.
- **Risks:** Technical terms (“hinting”, “sub-pixel”, DPI) must stay semantically accurate; bad translation can cause destructive tuning.
- **Study notes:** Strong guidance steers users toward global scaling over extreme font-size/DPI hacks.

### `sources/desktop/plasma-workspace/po/nl/kcm_icons.po`
- **Purpose:** Dutch strings for icon theme KCM install/select/remove workflow.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), archive install status/errors in `main.cpp`, deletion constraints in `ui/main.qml`.
- **Dependencies:** Icon theme archive formats, theme directory ownership rules.
- **Integration role:** Localizes icon theme package management and active-theme safeguards.
- **Risks:** Partial-install success message indicates non-atomic behavior; user can misread state as fully healthy.
- **Study notes:** Older icon-size/effects controls are now obsolete (`#~`), useful for historical behavior mapping.

### `sources/desktop/plasma-workspace/po/nl/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool` CLI.
- **Important symbols/config:** `lookandfeelsettings.kcfg` (active package, light/dark alternates, automatic switch, idle interval); snapshot/save-current-theme dialogs.
- **Dependencies:** Global theme packages, day/night scheduler, layout reset machinery, screenshot/preview assets.
- **Integration role:** Central orchestrator for applying multi-domain appearance/layout bundles.
- **Risks:** Applying desktop layout is destructive (resets panels/widgets); warning strings are safety-critical.
- **Study notes:** Supports dynamic light/dark switching plus “save current theme” authoring flow.

### `sources/desktop/plasma-workspace/po/nl/kcm_nightlight.po`
- **Purpose:** Dutch localization for Night Light color-temperature KCM.
- **Important symbols/config:** Switching mode list (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders (Kelvin), schedule explanation in `DayNightView.qml`.
- **Dependencies:** Time-cycle service and display color transformation backend.
- **Integration role:** Presents warm/cool filtering behavior and schedule state to users.
- **Risks:** Time phrasing must clearly separate transition start vs fully-changed completion.
- **Study notes:** Much legacy/manual-location content is now obsolete, suggesting responsibilities shifted to a dedicated nighttime module.

### `sources/desktop/plasma-workspace/po/nl/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle configuration used by time-based features.
- **Important symbols/config:** Mode switch (location-based vs custom times), sunrise/sunset fields, transition duration, GeoClue service disclosures, map interaction strings.
- **Dependencies:** GeoClue/location providers, sun-path calculation, map widget assets/licensing.
- **Integration role:** Upstream scheduler settings likely consumed by Night Light and dynamic wallpaper features.
- **Risks:** Polar day/night edge-case messaging is essential for trust; wrong wording causes invalid user expectations.
- **Study notes:** Explicitly documents privacy behavior for automatic location determination.

### `sources/desktop/plasma-workspace/po/nl/kcm_notifications.po`
- **Purpose:** Dutch localization for system/application notification policy KCM.
- **Important symbols/config:** Do Not Disturb automation triggers, popup behavior controls, per-app/per-event tuning, sound preview/reset paths.
- **Dependencies:** Plasma notification daemon/widget availability, source model for apps/services, shortcut system.
- **Integration role:** Governs global policy plus fine-grained source-specific notification behavior.
- **Risks:** If DND exceptions (“critical”, “low priority”) are unclear, users may miss or get spammed by alerts.
- **Study notes:** Includes detection text for non-Plasma notification providers, useful for troubleshooting integration drift.

### `sources/desktop/plasma-workspace/po/nl/kcm_regionandlang.po`
- **Purpose:** Localization for locale/language/regional formats KCM.
- **Important symbols/config:** Multiple models (`LanguageListModel`, `LocaleListModel`, `OptionsModel`, binary dialect selection), locale generation helper error paths, package install errors.
- **Dependencies:** `localectl`, `locale-gen`, distro-specific helpers (`check-language-support`), privilege escalation for `/etc/locale.gen`.
- **Integration role:** Coordinates UI language order, numeric/time/currency/address formats, and system locale provisioning.
- **Risks:** This module touches privileged/system-wide locale state; unclear failure messages can block recovery.
- **Study notes:** Rich example generators (address/name/phone) indicate emphasis on previewing locale effects, not just selecting codes.

### `sources/desktop/plasma-workspace/po/nl/kcm_soundtheme.po`
- **Purpose:** Dutch localization for sound theme selection and preview.
- **Important symbols/config:** Fallback “FreeDesktop” theme identity, archive install status in `kcm_soundtheme.cpp`, per-sound preview UI and failure messaging.
- **Dependencies:** Sound theme inheritance (`Based on`), archive extraction, audio playback backend.
- **Integration role:** Lets users enable notification sounds, pick theme, and validate via preview buttons.
- **Risks:** Missing-sound fallback messaging is key; users may think theme is broken when inheritance resolves sound elsewhere.
- **Study notes:** Pluralized install success implies archives may contain multiple themes.

### `sources/desktop/plasma-workspace/po/nl/kcm_style.po`
- **Purpose:** Localization for application widget style KCM, including GTK theme bridge.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icons on buttons/menus, toolbar label modes), GTK archive validation, style config dialog errors.
- **Dependencies:** Qt style plugins, GTK theme integration layer, toolbar/icon display settings.
- **Integration role:** Controls widget rendering style and related toolbar/icon presentation policy.
- **Risks:** Failure to load style config dialogs can leave partially configured appearance; error strings should prompt fallback actions.
- **Study notes:** Includes a dedicated GTK page, highlighting cross-toolkit consistency goals.

### `sources/desktop/plasma-workspace/po/nl/kcm_users.po`
- **Purpose:** Dutch localization for user account management KCM (accounts, avatars, passwords, fingerprints).
- **Important symbols/config:** Fingerprint enrollment state/error strings, create/delete user flows, admin/standard account type constraints, KWallet password-sync prompt.
- **Dependencies:** User management backend, authentication/polkit, fprint device stack, image processing for avatars.
- **Integration role:** Front-end for local account lifecycle and identity/security profile configuration.
- **Risks:** High-stakes actions (delete user, keep/delete files, privilege demotion) rely on precise warning text.
- **Study notes:** Explicitly states fingerprint login is not yet supported; fingerprints are for unlock/elevation workflows.

### `sources/desktop/plasma-workspace/po/nl/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM shell UI.
- **Important symbols/config:** Wallpaper type selector, “set for all screens”, plugin acquisition action.
- **Dependencies:** Wallpaper plugin system and multi-screen configuration.
- **Integration role:** Entry point for wallpaper plugin selection/configuration.
- **Risks:** Minimal string set here implies heavy logic elsewhere; translators must preserve concise action semantics.
- **Study notes:** New/compact catalog suggests this KCM delegates most behavior to dynamically loaded wallpaper plugins.

### `sources/desktop/plasma-workspace/po/nl/kcminit.po`
- **Purpose:** Dutch localization for `kcminit` startup initialization utility.
- **Important symbols/config:** CLI descriptions for listing startup modules and running a specific config module.
- **Dependencies:** KCM plugin discovery and Plasma startup sequence.
- **Integration role:** Developer/admin-facing command to initialize control modules at session start.
- **Risks:** Very old translation metadata (2008) vs new POT date can imply stale terminology.
- **Study notes:** Small catalog but important for debugging startup initialization paths.

### `sources/desktop/plasma-workspace/po/nl/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device connection/disconnection notifications.
- **Important symbols/config:** Notification titles/bodies for display and USB attach/remove events; optional device-name interpolation `%1`.
- **Dependencies:** Hardware event monitoring (display hotplug, USB events) and notification service.
- **Integration role:** User-visible event reporting for peripheral state changes.
- **Risks:** Generic fallback strings must stay clear when device identity is unavailable.
- **Study notes:** Terminology shifted from “plugged in” to “connected/detected,” indicating wording modernization.

### `sources/desktop/plasma-workspace/po/nl/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation prompt notification.
- **Important symbols/config:** Notification title/body and two short actions (“Donate…”, “No Thanks”).
- **Dependencies:** KDED timed/conditional messaging and notification action handling.
- **Integration role:** Non-core but ecosystem-support messaging channel inside Plasma session.
- **Risks:** CTA button length and clarity matter due to constrained notification UI space.
- **Study notes:** Messaging emphasizes funding for development/infrastructure continuity.

### `sources/desktop/plasma-workspace/po/nl/kded_geotimezoned.po`
- **Purpose:** Localization for geographic time-zone daemon notifications/status.
- **Important symbols/config:** OSD messages for timezone and clock changes, refresh-in-progress, invalid timezone errors.
- **Dependencies:** Geolocation/timezone resolution service and system clock/timezone update path.
- **Integration role:** Communicates automatic timezone adjustments and failure states to users.
- **Risks:** Incorrectly localized timezone-change notices can cause trust issues when system time jumps.
- **Study notes:** Distinguishes timezone update from resultant clock change, useful for debugging perceived time drift.

