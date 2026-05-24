# Research: sources/desktop/plasma-workspace/po/az/kded_devicenotifications.po

Source group: `group-012707-25d1e0b5494d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/az/freespacenotifier.po`
- **Purpose:** Azerbaijani localization for low-disk-space notifier UI/messages (actions, warning thresholds, partition-specific alerts).
- **Important symbols/config:** Strings map to `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier.kcfg`, and `freespacenotifier_prefs_base.ui`; config keys include `minimumSpace`, `minimumSpacePercentage`, `enableNotification`.
- **Dependencies/integration:** Tied to Plasma notification flow, settings KCM page (`General`), and external tools/actions like Filelight and file manager.
- **Risks:** Several translations look linguistically inconsistent/typo-prone; placeholder formatting risk in `%` strings (e.g., `%3` vs `%3%` style expectation); legacy obsolete strings indicate evolving UX.
- **Study notes:** Useful for tracing how storage thresholds are exposed in UI and how partition-specific alerts are composed.

### `sources/desktop/plasma-workspace/po/az/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd unit status, add/remove/start/stop, logs).
- **Important symbols/config:** References `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`; includes validation errors (absolute URL, file readability, executability).
- **Dependencies/integration:** Integrates with systemd unit state, journal log loading, login/logout script selection dialogs.
- **Risks:** Multiple `#, fuzzy` entries and at least one empty translation; some wording errors suggest potential UX confusion in status/actions.
- **Study notes:** Good source for enumerating autostart entity types: Applications, Login Scripts, Pre-startup Scripts, Logout Scripts.

### `sources/desktop/plasma-workspace/po/az/kcm_colors.po`
- **Purpose:** Localization for color scheme management/editor and CLI apply tool.
- **Important symbols/config:** `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, `accentColorFromWallpaper`, etc.); editor modules (`scmeditor*`, `setpreview.ui`); CLI `plasma-apply-colorscheme.cpp`.
- **Dependencies/integration:** Connects KCM UI, color-scheme file install/import path, editor dialog flow, accent-color modes, and session-level apply tooling.
- **Risks:** Many strings; untranslated/new strings exist; fuzzy tooltip strings indicate incomplete localization; high risk of terminology inconsistency across “accent/selection/tint”.
- **Study notes:** Strong map of feature surface: scheme install/remove/edit, accent source policies, disabled-state rendering effects, contrast controls.

### `sources/desktop/plasma-workspace/po/az/kcm_componentchooser.po`
- **Purpose:** Localization for default app chooser (browser, mail, calendar, terminal, map, media, etc.).
- **Important symbols/config:** Component chooser backend classes (`componentchooser*.cpp`) and overlay/main QML for MIME reassignment details.
- **Dependencies/integration:** Integrates with file association system and per-category default app settings.
- **Risks:** Some fuzzy/untranslated strings (notably newer calendar/default labels); potential mismatch between “dialer/phone numbers” terminology.
- **Study notes:** Overlay text clarifies two assignment modes: advertised MIME support vs forced reassignment.

### `sources/desktop/plasma-workspace/po/az/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM + launch feedback subdialog + CLI apply tool.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg`, `plasma-apply-cursortheme.cpp`, `ui/LaunchFeedbackDialog.qml`.
- **Dependencies/integration:** Theme install/remove path, available size fallback logic, session restart messaging, launch animation behavior.
- **Risks:** Many fuzzy strings due to “cursor”→“pointer” terminology migration; quoting style changed in source (“ ”), which can affect consistency checks.
- **Study notes:** Captures both appearance (theme/size) and behavioral feedback (pointer/task-manager launch animation).

### `sources/desktop/plasma-workspace/po/az/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) selection/install/remove and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), `kcm.cpp` install/remove errors, `plasma-apply-desktoptheme.cpp`, `ui/main.qml` filters and actions.
- **Dependencies/integration:** Hooks into theme package management and current session theme switching.
- **Risks:** Some newer removal tooltip strings untranslated/fuzzy; user-facing failure diagnostics depend on precise wording.
- **Study notes:** Distinguishes style filters (all/light/dark/color-scheme-compatible) and “follows color scheme” behavior.

### `sources/desktop/plasma-workspace/po/az/kcm_feedback.po`
- **Purpose:** Localization for user feedback/privacy consent UI.
- **Important symbols/config:** Mainly `ui/main.qml` explanatory/privacy text, disablement notice, sent-data view labels.
- **Dependencies/integration:** Connects to KDE telemetry level UI and privacy-policy link path.
- **Risks:** Old PO revision date vs newer POT suggests stale translations; fuzzy main explanatory paragraph may diverge from current policy wording.
- **Study notes:** Critical file for legal/consent clarity; should be reviewed for exactness and completeness.

### `sources/desktop/plasma-workspace/po/az/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font families, AA, hinting, subpixel, DPI policy).
- **Important symbols/config:** `fontssettings.kcfg`, `fontsaasettingsbase.kcfg`, `kxftconfig.cpp` enum labels, dense QML warnings/tooltips.
- **Dependencies/integration:** Interacts with rendering stack settings (X11 DPI forcing), UI scaling guidance, accessibility/readability safeguards.
- **Risks:** Some warnings appear truncated/awkward; high semantic sensitivity in technical tooltip translations.
- **Study notes:** Good reference for exposure of rendering options and guardrails (min 4pt, display-font warnings, global-scale recommendation).

### `sources/desktop/plasma-workspace/po/az/kcm_icons.po`
- **Purpose:** Localization for icon theme selection and installation.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), install pipeline messages in `main.cpp`, QML remove/install actions.
- **Dependencies/integration:** Theme archive validation/extraction and active/system theme deletion restrictions.
- **Risks:** PO revision older than POT; newer strings include untranslated deletion tooltips.
- **Study notes:** Focused module; mostly package lifecycle and basic chooser UI.

### `sources/desktop/plasma-workspace/po/az/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool` CLI.
- **Important symbols/config:** `lookandfeelsettings.kcfg` includes alternate light/dark packages and automatic switching/idle interval; many new QML dialogs (day/night, snapshot/save current theme).
- **Dependencies/integration:** Coordinates multiple appearance subsystems (colors, icons, fonts, pointers, layouts, splash, task switcher).
- **Risks:** Significant untranslated/fuzzy coverage in newer day/night and snapshot flows; high UX impact because this module orchestrates many settings at once.
- **Study notes:** Key integration hub for “apply everything vs selective apply” behavior and theme lifecycle (preview/remove/save).

### `sources/desktop/plasma-workspace/po/az/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue-light filter) mode and temperature controls.
- **Important symbols/config:** `ui/main.qml`, `ui/DayNightView.qml`; mode options: always off/on/sunrise-sunset; day/night Kelvin sliders.
- **Dependencies/integration:** Depends on day/night timing settings and temperature transition logic.
- **Risks:** Some fuzzy strings and wording quality issues; mode labels changed from legacy text, risk of inconsistent options.
- **Study notes:** Useful to track simplified modern UX vs older removed custom-location/time text.

### `sources/desktop/plasma-workspace/po/az/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle configuration (used by Night Light, dynamic wallpapers, etc.).
- **Important symbols/config:** `ui/main.qml`, `SunPath.qml`, `WorldMap.qml`, `TimeField.qml`; supports automatic location and manual coordinates, sunrise/sunset, transition duration.
- **Dependencies/integration:** Integrates with geolocation services (GeoClue2/other provider), map interaction, polar day/night edge-case messaging.
- **Risks:** A few fuzzy tooltip-context updates; location/privacy text must stay accurate.
- **Study notes:** Centralized timing infrastructure module for multiple time-based Plasma features.

### `sources/desktop/plasma-workspace/po/az/kcm_notifications.po`
- **Purpose:** Localization for notification behavior KCM (Do Not Disturb, popups, history, badges, per-app event settings).
- **Important symbols/config:** `kcm.cpp` DND toggle action; `sourcesmodel.cpp`; QML pages for global and app-specific configuration.
- **Dependencies/integration:** Ties into notification widget presence/provider detection, per-source events, popup positioning, shortcut binding.
- **Risks:** Some fuzzy/new strings (e.g., custom position chooser wording) and minor grammar issues; confusing terminology may affect policy choices.
- **Study notes:** Good map of policy matrix: critical/low-priority behavior, full-screen/screen-sharing/mirroring automation.

### `sources/desktop/plasma-workspace/po/az/kcm_regionandlang.po`
- **Purpose:** Localization for regional formats and language stack management.
- **Important symbols/config:** Models for locales/options/binary dialects; helper diagnostics for `localectl`, `locale-gen`, Ubuntu language packages; broad QML for per-category locale override.
- **Dependencies/integration:** Strong OS-level integration (glibc locale generation, package installation, privileged helper, reboot/login cycle).
- **Risks:** Complex, high-impact text; untranslated new placeholders/tips exist; errors must remain precise to guide remediation.
- **Study notes:** One of the most system-sensitive KCMs; especially important for installer/distros and non-glibc edge cases.

### `sources/desktop/plasma-workspace/po/az/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme chooser and preview.
- **Important symbols/config:** `kcm_soundtheme.cpp` install/validation statuses; QML for enable notification sounds, inheritance display, per-sound demo preview.
- **Dependencies/integration:** Theme archive installer and fallback freedesktop theme metadata.
- **Risks:** Many newly added install/status strings untranslated; may degrade error transparency.
- **Study notes:** Compact module; primary value is clear install feedback and preview affordances.

### `sources/desktop/plasma-workspace/po/az/kcm_style.po`
- **Purpose:** Localization for application widget style and GTK theme bridge.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icon/menu visibility, toolbar label styles), GTK page actions, style config dialog errors.
- **Dependencies/integration:** Cross-toolkit integration (Qt/KDE style + GNOME/GTK theme selection/install).
- **Risks:** Older PO revision with likely drift; toolbar label option translations include semantic reinterpretations (e.g., “None” wording).
- **Study notes:** Useful when analyzing KDE/GTK visual consistency path.

### `sources/desktop/plasma-workspace/po/az/kcm_users.po`
- **Purpose:** Localization for user account management, passwords, avatars, account type, and fingerprint enrollment.
- **Important symbols/config:** `fingerprintmodel.cpp`, `UserDetailsPage.qml`, `CreateUser.qml`, avatar/cropping sheets, wallet password prompt.
- **Dependencies/integration:** Depends on account backend, fingerprint hardware/stack, KWallet, permission/escalation flows, file deletion policy.
- **Risks:** Security-sensitive wording; mistranslations can cause destructive misunderstandings (delete user/files, admin downgrade constraints).
- **Study notes:** High-value file for UX safety review; contains many branch-specific warnings and eligibility constraints.

### `sources/desktop/plasma-workspace/po/az/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM shell (type selection, all-screens option, plugin acquisition).
- **Important symbols/config:** Minimal `ui/main.qml` surface: title, “set for all screens”, wallpaper type, “Get New Plugins”.
- **Dependencies/integration:** Integrates with wallpaper plugin system and multi-screen setting propagation.
- **Risks:** Small file but key labels; low complexity.
- **Study notes:** Appears early-stage/minimal compared to larger KCMs.

### `sources/desktop/plasma-workspace/po/az/kcminit.po`
- **Purpose:** Localization for `kcminit` startup module runner CLI/help text.
- **Important symbols/config:** `main.cpp` strings for listing startup modules and specifying module to run.
- **Dependencies/integration:** Startup path for control-module initialization in Plasma session boot.
- **Risks:** Very old PO revision; likely stale terminology.
- **Study notes:** Operationally important but translation scope is tiny.

### `sources/desktop/plasma-workspace/po/az/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device connect/disconnect notifications (display + USB).
- **Important symbols/config:** `devicenotifications.cpp` titles/body lines for detected/removed events.
- **Dependencies/integration:** Hooks to hardware event detection and Plasma notification service.
- **Risks:** Fuzzy entries around “plugged/connected/disconnected” migration; wording precision matters for event meaning.
- **Study notes:** Good example of terminology modernization in hardware UX.

### `sources/desktop/plasma-workspace/po/az/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation prompt notification.
- **Important symbols/config:** Notification title/body and action buttons (“Donate…”, “No Thanks”).
- **Dependencies/integration:** KDED periodic messaging path through system notifications.
- **Risks:** Button text is intentionally short; fuzzy update around ellipsis form.
- **Study notes:** Messaging tone is important; should stay concise and non-ambiguous.

### `sources/desktop/plasma-workspace/po/az/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-driven timezone daemon messages.
- **Important symbols/config:** OSD messages for timezone/clock change, refresh-in-progress, invalid timezone.
- **Dependencies/integration:** Geolocation/timezone detection service + clock adjustment workflow.
- **Risks:** Short operational strings; must preserve brevity and correctness.
- **Study notes:** Indicates user-visible confirmations when automatic timezone updates occur.

### `sources/desktop/plasma-workspace/po/az/kfontinst.po`
- **Purpose:** Large localization set for font installer/viewer/printer and font management KCM.
- **Important symbols/config:** Covers installer apps, duplicate scan dialog, group management, backend job runner errors, KIO fonts protocol, Unicode preview tooling.
- **Dependencies/integration:** Deep integration with filesystem locations (personal/system fonts), daemon/backend, KIO, print subsystem, fontconfig engine, auth/permissions.
- **Risks:** Very large and old; high chance of drift; many technical error paths where translation precision is critical.
- **Study notes:** Core reference for end-to-end font lifecycle in KDE (install/move/enable/disable/delete/preview/print/export).

### `sources/desktop/plasma-workspace/po/az/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual directory labels and errors.
- **Important symbols/config:** `kio_applications.cpp` strings for root names (“Applications”, “Programs”) and unknown folder error.
- **Dependencies/integration:** Used by file managers/launchers resolving application virtual paths.
- **Risks:** Minimal scope, but old revision date implies potential staleness.
- **Study notes:** Small yet foundational user-facing label set for application browsing.

