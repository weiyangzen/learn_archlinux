# Research: sources/desktop/plasma-workspace/po/gl/kded_devicenotifications.po

Source group: `group-012812-06202497d84d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/gl/freespacenotifier.po`
- **Purpose:** Galician localization for Plasma low-disk-space notifier UI, settings text, and alert messages.
- **Important symbols/config:** References `freespacenotifier.kcfg` keys (`minimumSpace`, `minimumSpacePercentage`, `enableNotification`) and actions (`Open in Filelight`, `Open in File Manager`, `Configure Warning…`).
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, prefs `.ui`, and KConfigXT-backed settings.
- **Integration role:** User-facing text for disk-threshold warning flow and settings KCM page.
- **Risks:** Old/obsolete strings retained (`#~`), which may hide historical behavior drift; check whether warning wording remains aligned with current threshold logic.
- **Study notes:** Good file for mapping notification lifecycle and threshold semantics from UI to backend.

### `sources/desktop/plasma-workspace/po/gl/kcm_autostart.po`
- **Purpose:** Localization for the Autostart KCM (apps/scripts/systemd units at login/logout/pre-start).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL, exists, readable, file type), runtime state labels in `unit.cpp` (`Running`, `Failed`, etc.), and QML actions (`Add New`, `Login Script…`, `Stop/Start`).
- **Dependencies:** Systemd unit status/journal integration (`GetAll`, “Failed to open journal”), QML UI pages.
- **Integration role:** Bridges user control over autostart entries and runtime observability (status/logs).
- **Risks:** Multiple `fuzzy`/empty translations (notably accessibility labels) can degrade accessibility quality and UX clarity.
- **Study notes:** High value for tracing modern transition from legacy autostart behavior to systemd-aware management.

### `sources/desktop/plasma-workspace/po/gl/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`), editor tabs/options, and install/import/save error paths.
- **Dependencies:** KConfigXT, QML and Qt Widgets editor UIs, CLI apply tool.
- **Integration role:** Central text layer for theme color selection, editing, install/remove, accent-color modes.
- **Risks:** Some new strings remain untranslated/empty (e.g., frame/outline contrast warnings/tooltips), creating mixed-language UI; this file is very large and prone to translation drift.
- **Study notes:** Good source for understanding color role taxonomy and disabled/inactive effect model.

### `sources/desktop/plasma-workspace/po/gl/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser by category (browser, email, calendar, terminal, etc.).
- **Important symbols/config:** Component chooser prompts per app type, MIME-association conflict/warning overlay text, “Open All in %1” and force-association actions.
- **Dependencies:** Component chooser backends (`componentchooser*.cpp`) and QML overlay/main pages.
- **Integration role:** User-facing defaults management and MIME reassignment feedback.
- **Risks:** New calendar/map labels include untranslated/fuzzy entries; potential mismatch between visible labels and backend category evolution.
- **Study notes:** Useful to inspect how KDE communicates “soft support” vs forced MIME association.

### `sources/desktop/plasma-workspace/po/gl/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM, launch-feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`) and launch feedback timeouts in `launchfeedbacksettings.kcfg`.
- **Dependencies:** Theme archive install/remove paths, CLI apply tool, xcursor size reporting.
- **Integration role:** Pointer theme selection/install plus launch-animation behavior controls.
- **Risks:** Terminology migration from “cursor” to “pointer” is incomplete (`fuzzy` entries), which can create inconsistent UX wording.
- **Study notes:** Good candidate for terminology consistency audit across KCM + CLI + notifications.

### `sources/desktop/plasma-workspace/po/gl/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), install/remove status messages, filter modes (all/light/dark/color-scheme-compatible), and delete restrictions.
- **Dependencies:** Theme installer/remover backend (`kcm.cpp`), QML main page, CLI apply tool.
- **Integration role:** Handles end-user Plasma style selection and package lifecycle feedback.
- **Risks:** Some new deletion-tooltips are untranslated, causing inconsistent language in critical destructive actions.
- **Study notes:** Compare with icons/cursor/lookandfeel KCMs for shared install/remove UX patterns.

### `sources/desktop/plasma-workspace/po/gl/kcm_feedback.po`
- **Purpose:** Localization for User Feedback KCM (telemetry consent and visibility of sent data).
- **Important symbols/config:** Central-disable warning, privacy-policy explanatory text, “View sent data”.
- **Dependencies:** QML UI only in this excerpt; likely tied to KDE feedback framework.
- **Integration role:** Consent communication layer and policy discoverability.
- **Risks:** New privacy-policy link text remains untranslated; fuzzy main explanatory block indicates potential mismatch with latest source wording.
- **Study notes:** Important file for privacy/legal text QA and clarity review.

### `sources/desktop/plasma-workspace/po/gl/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM including anti-aliasing, subpixel rendering, hinting, DPI forcing.
- **Important symbols/config:** `fontssettings.kcfg` font-role keys, `fontsaasettingsbase.kcfg` DPI force on X11, renderer options in `kxftconfig.cpp`.
- **Dependencies:** Qt/QML UI + fontconfig-like rendering concepts (subpixel/hinting).
- **Integration role:** User text for typography configuration and warnings about scaling/DPI misuse.
- **Risks:** Some behaviors are platform-specific (X11-only DPI force); stale or misapplied guidance can confuse Wayland users if backend behavior diverges.
- **Study notes:** Strong source for understanding KDE’s recommended scaling hierarchy (global scaling before extreme font size/DPI tweaks).

### `sources/desktop/plasma-workspace/po/gl/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM (install/get new/remove/open theme).
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), archive validation/install progress messages, delete restrictions.
- **Dependencies:** `main.cpp` installer workflow and QML main page.
- **Integration role:** Text layer for icon theme package management.
- **Risks:** Untranslated new tooltip strings for deletion constraints; could weaken clarity around why actions are disabled.
- **Study notes:** Similar control surface to cursor/plasma style/sound theme modules; useful for cross-KCM consistency checks.

### `sources/desktop/plasma-workspace/po/gl/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool` CLI, including day/night automatic switching and theme snapshot/save.
- **Important symbols/config:** `lookandfeelsettings.kcfg` (`lookAndFeelPackage`, light/dark alternates, automatic switching, idle interval), `lnftool` options (`--apply`, reset layout, preserve automatic mode).
- **Dependencies:** QML flows for apply options, deletion confirmation, day/night cycle config, screenshot/preview selection.
- **Integration role:** Orchestrates multi-subsystem theme application (appearance + layouts).
- **Risks:** Many newly added strings are untranslated/empty (especially day/night and snapshot UI), creating major mixed-language surface.
- **Study notes:** High-priority localization debt; also key for understanding how global themes coordinate other KCM settings.

### `sources/desktop/plasma-workspace/po/gl/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue-light filter) KCM.
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`, configure), day/night temperature sliders and Kelvin labels.
- **Dependencies:** QML day/night view and main configuration UI.
- **Integration role:** User controls for circadian color temperature transitions.
- **Risks:** Several fuzzy/new strings around mode labels and configuration button; wording precision matters for schedule semantics.
- **Study notes:** Good for tracing simplified mode model vs older “custom times/manual location” model (present in obsolete entries).

### `sources/desktop/plasma-workspace/po/gl/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (system + per-application behavior).
- **Important symbols/config:** Do Not Disturb toggles/conditions, popup placement and timeout, history, badges, per-event sound/popup controls.
- **Dependencies:** `kcm.cpp` shortcut action, `sourcesmodel.cpp`, multiple QML pages/dialogs.
- **Integration role:** Central policy UI for notification visibility and interaction behavior.
- **Risks:** A few fuzzy/new labels (system/app configuration buttons, timeout indicator, custom position) may impact discoverability.
- **Study notes:** Useful for mapping notification policy levels: global mode, source-level defaults, and event-level overrides.

### `sources/desktop/plasma-workspace/po/gl/kcm_regionandlang.po`
- **Purpose:** Localization for Region & Language KCM, locale generation, and formatting categories.
- **Important symbols/config:** Models for language/locale/options/binary size dialects; installer/helper error text (`localectl`, `locale-gen`, package install paths); category labels (numbers/time/currency/address/etc.).
- **Dependencies:** System locale tooling (`localectl`, `locale-gen`, Ubuntu `check-language-support`), helper process with authorization.
- **Integration role:** User-facing locale selection plus backend support-file generation/install workflow.
- **Risks:** Multiple fuzzy labels in binary dialect naming; untranslated new placeholders/tips for missing locale settings; operational errors here are high-impact for first-login UX.
- **Study notes:** Strong source for distro-specific code paths and locale provisioning failure handling.

### `sources/desktop/plasma-workspace/po/gl/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM and archive-based theme install.
- **Important symbols/config:** Fallback “FreeDesktop” theme descriptors, install/validation status messages, preview controls, notification-sound enable toggle.
- **Dependencies:** `kcm_soundtheme.cpp` backend + QML preview/install UI.
- **Integration role:** Controls sound theme selection and per-theme sample preview.
- **Risks:** Several core status/action strings are currently untranslated (including install results), which is user-visible in primary flows.
- **Study notes:** Check plural handling on “Themes installed successfully” and fallback-inheritance display.

### `sources/desktop/plasma-workspace/po/gl/kcm_style.po`
- **Purpose:** Localization for Application Style KCM (Qt widget style + GTK style bridge + icon/toolbar label behavior).
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icons in buttons/menus, toolbar label modes), GTK archive validation/install selectors.
- **Dependencies:** Qt style backend (`kcmstyle.cpp`), GTK theme page, icon/toolbar effect popup QML.
- **Integration role:** Controls visual widget style and cross-toolkit GTK appearance coherence.
- **Risks:** Older module with mixed legacy/current strings; ensure style config dialog error texts still match current plugin loading paths.
- **Study notes:** Useful for examining KDE/GTK coexistence UX and toolbar text/icon policy controls.

### `sources/desktop/plasma-workspace/po/gl/kcm_users.po`
- **Purpose:** Localization for Users KCM: account create/edit/delete, avatar management, password changes, fingerprint enrollment.
- **Important symbols/config:** Fingerprint workflow/status messages (`fingerprintmodel.cpp`, enroll feedback by finger), user mutation constraints (can’t delete self/change logged-in username), file deletion options.
- **Dependencies:** User-management backend, fingerprint subsystem, image crop/resize pipeline, likely polkit-authenticated operations.
- **Integration role:** Primary desktop UI for local account administration and biometric setup.
- **Risks:** Security-sensitive messaging; untranslated new tooltips around username/delete constraints may reduce admin clarity at critical operations.
- **Study notes:** High-value for permission/error-path auditing and biometric UX edge cases.

### `sources/desktop/plasma-workspace/po/gl/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer tool.
- **Important symbols/config:** CLI descriptions (`list startup modules`, `module to run`) and program identity.
- **Dependencies:** `main.cpp` command-line module runner.
- **Integration role:** Boot/session initialization plumbing for control modules.
- **Risks:** Very old translation metadata (2011 revision) vs recent POT date indicates potential staleness.
- **Study notes:** Small file; useful for startup diagnostics commands and module invocation semantics.

### `sources/desktop/plasma-workspace/po/gl/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device connect/disconnect notifications (displays and USB devices).
- **Important symbols/config:** Notification titles and body messages for detected/removed events, device-name substitution.
- **Dependencies:** `devicenotifications.cpp` runtime hardware event handling.
- **Integration role:** User notification layer for hotplug events.
- **Risks:** Several fuzzy strings around “connected/disconnected” terminology; incorrect polarity wording would be confusing.
- **Study notes:** Verify consistency with actual event direction (plugged/unplugged) and previous deprecated wording in obsolete entries.

### `sources/desktop/plasma-workspace/po/gl/kded_donationmessage.po`
- **Purpose:** Localization for periodic KDE donation prompt notification.
- **Important symbols/config:** Notification title/body and concise CTA buttons (“Donate…”, “No Thanks”).
- **Dependencies:** `donationmessage.cpp` KDED module.
- **Integration role:** Non-critical but user-visible fundraising messaging.
- **Risks:** CTA string changed to ellipsis and is fuzzy; short-button wording quality impacts click intent.
- **Study notes:** Small file; mostly copy-quality and tone consistency check.

### `sources/desktop/plasma-workspace/po/gl/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-based timezone daemon messages and OSD.
- **Important symbols/config:** OSD texts for timezone/clock changes, refresh-in-progress, invalid timezone errors.
- **Dependencies:** `geotimezonemodule.cpp` geolocation/timezone service.
- **Integration role:** Real-time user feedback when timezone auto-adjusts.
- **Risks:** Time/zone messaging must stay short and precise; mistranslation can cause trust issues in automatic clock adjustments.
- **Study notes:** Good entry point for studying timezone auto-update UX and failure handling.

