# Research: sources/desktop/plasma-workspace/po/ml/kcm_componentchooser.po

Source group: `group-012900-7c5528c7e0d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ml/freespacenotifier.po`
- **Purpose:** Malayalam localization for low-disk-space notifier UI/messages (actions, warning thresholds, partition/home alerts).
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`); UI strings in `freespacenotifier_prefs_base.ui`; runtime alerts from `module.cpp`.
- **Dependencies:** KDE i18n (`kde-format`), KConfigXT (`.kcfg`), Qt UI/QML/C++ string extraction.
- **Integration role:** Feeds translated labels for notification popup actions and warning settings panel in Plasma workspace.
- **Risks:** Several `#, fuzzy` entries and some empty translations suggest partially outdated localization after msgid changes (notably percentage-based warnings); placeholder ordering `%1/%2/%3` must stay exact.
- **Study notes:** Verify plural/placeholder correctness in partition warning strings and new percentage-threshold explanatory text.

### `sources/desktop/plasma-workspace/po/ml/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units, status/logs/start-stop controls).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; unit states in `unit.cpp`; main UX flow in `ui/main.qml`, per-entry details in `ui/entry.qml`.
- **Dependencies:** QML UI, systemd unit status/log retrieval, KDE translation context tags (`@label`, `@action`).
- **Integration role:** User-facing text for managing login/logout/pre-start scripts and app autostart.
- **Risks:** Many untranslated strings and fuzzy entries; this creates mixed-language UI and possible ambiguity in operational actions (`Start/Stop`, status, logs).
- **Study notes:** Prioritize translating action labels, warnings, and state strings first (highest usability impact).

### `sources/desktop/plasma-workspace/po/ml/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM + color scheme editor + CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper` in `colorssettings.kcfg`; install/apply error paths in `colors.cpp`; CLI messages in `plasma-apply-colorscheme.cpp`; rich editor UI strings in `editor/*.ui`.
- **Dependencies:** KColorScheme editor components, KConfigXT, QML + QWidget editor UI, CLI tooling.
- **Integration role:** Covers both end-user theme selection and advanced scheme authoring workflows.
- **Risks:** Large surface area means drift risk; some new accent-color and contrast-warning strings are untranslated/fuzzy; technical terms (accent/tint/contrast) need consistent Malayalam glossary.
- **Study notes:** Audit new accent-color pipeline strings and destructive actions (remove/overwrite) for clarity.

### `sources/desktop/plasma-workspace/po/ml/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser (browser, mail, file manager, media apps, terminal, etc.).
- **Important symbols/config:** Per-component chooser classes (`componentchooser*.cpp`), MIME capability warnings in `ui/main.qml`, override controls in `ui/ComponentOverlay.qml`.
- **Dependencies:** MIME associations, default app resolver, QML KCM pages.
- **Integration role:** Drives default-handler selection UX across document/internet/multimedia/utilities categories.
- **Risks:** Many missing translations in current strings; mismatch risk for MIME warning details and “force open” actions.
- **Study notes:** Validate terminology consistency for “default”, “open all”, and “configure manually”.

### `sources/desktop/plasma-workspace/po/ml/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM, launch-feedback dialog, and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** `cursorTheme`, `cursorSize` (`cursorthemesettings.kcfg`), launch feedback timeouts (`launchfeedbacksettings.kcfg`), theme install/remove/status messages.
- **Dependencies:** XCursor theme metadata, Plasma session settings, QML dialogs.
- **Integration role:** User-visible pointer theme management and startup animation feedback settings.
- **Risks:** Ongoing terminology migration “cursor”→“pointer”; mixed old/new wording can confuse users; some new strings remain empty.
- **Study notes:** Standardize Malayalam term for pointer/cursor and check size-availability fallback message accuracy.

### `sources/desktop/plasma-workspace/po/ml/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) selection/install/remove and CLI apply tool.
- **Important symbols/config:** Current theme name in `desktopthemesettings.kcfg`; install/remove errors in `kcm.cpp`; `plasma-apply-desktoptheme.cpp` listing/apply messages; filters/actions in `ui/main.qml`.
- **Dependencies:** Plasma theme package manager, QML KCM.
- **Integration role:** Controls visual shell style selection and package lifecycle.
- **Risks:** Multiple untranslated entries in user-critical flows (install/open/remove/tooltips); older PO revision vs newer POT indicates drift.
- **Study notes:** Focus on delete constraints (active/system themes) and filter labels (light/dark/compatible).

### `sources/desktop/plasma-workspace/po/ml/kcm_feedback.po`
- **Purpose:** Localization for user feedback/privacy settings UI.
- **Important symbols/config:** Central-disable notice, privacy explanation, “view sent data” controls in `ui/main.qml`.
- **Dependencies:** KDE telemetry framework UI bindings.
- **Integration role:** Presents consent and transparency text for Plasma feedback telemetry.
- **Risks:** Privacy copy must be precise; one link-related string newly split and partly untranslated.
- **Study notes:** Recheck privacy/legal phrasing fidelity and hyperlink label localization.

### `sources/desktop/plasma-workspace/po/ml/kcm_fonts.po`
- **Purpose:** Localization for font KCM (font roles, anti-aliasing, hinting, subpixel rendering, forced DPI).
- **Important symbols/config:** Font role keys in `fontssettings.kcfg`; DPI key in `fontsaasettingsbase.kcfg`; rendering enums in `kxftconfig.cpp`; extensive guidance/warnings in `ui/main.qml`.
- **Dependencies:** Fontconfig/Xft behavior, X11 DPI behavior, QML settings UI.
- **Integration role:** Core typography/settings UX across Plasma apps.
- **Risks:** Technical tooltips are long and nuanced; mistranslation can cause bad configuration choices; some new warning strings appear untranslated.
- **Study notes:** Validate terminology for hinting/subpixel/DPI and ensure `%1 pt` formatting preserved.

### `sources/desktop/plasma-workspace/po/ml/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM (install/get new/remove/open).
- **Important symbols/config:** Current theme key `Theme` (`iconssettingsbase.kcfg`); installer workflow/status in `main.cpp`; management UI in `ui/main.qml`.
- **Dependencies:** Icon theme archive handling and package install backend.
- **Integration role:** Provides icon theme lifecycle text in Appearance settings.
- **Risks:** Some modern tooltip/delete-protection strings untranslated; ellipsis/string style changes may need consistency pass.
- **Study notes:** Confirm removal warnings remain explicit about active/system theme restrictions.

### `sources/desktop/plasma-workspace/po/ml/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM + `lnftool` command-line manager, including day/night auto-switch and snapshot/save-current-theme flow.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching/idle interval (`lookandfeelsettings.kcfg`); apply/list/reset options in `tool/lnftool.cpp`; rich QML dialogs for apply scope and deletion.
- **Dependencies:** Global theme package metadata, time/day-night cycle settings, screenshot/preview selection.
- **Integration role:** Orchestrates multi-component appearance presets (colors, icons, fonts, layouts, etc.).
- **Risks:** Many new UI strings are untranslated; high-impact because this module touches destructive layout reset semantics.
- **Study notes:** Prioritize translation of apply-scope warnings and day/night automation controls.

### `sources/desktop/plasma-workspace/po/ml/kcm_nightlight.po`
- **Purpose:** Localization for Night Light/blue-light filter schedule and temperature controls.
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`), temperature sliders (`%1 K`), transition messages in `ui/DayNightView.qml`.
- **Dependencies:** Night color backend, day/night scheduling UI.
- **Integration role:** User-facing controls for circadian color temperature adjustments.
- **Risks:** Most strings are untranslated, especially mode labels and explanatory text, reducing feature discoverability.
- **Study notes:** Ensure day/night transition sentences remain clear with `%1/%2` times.

### `sources/desktop/plasma-workspace/po/ml/kcm_notifications.po`
- **Purpose:** Localization for notification system settings (Do Not Disturb, popups/history, per-app/per-event behavior, sounds, badges).
- **Important symbols/config:** Shortcut action (`Toggle do not disturb`), app source grouping (`Other Applications`), extensive controls in `ui/main.qml`, `ui/ApplicationConfiguration.qml`, `ui/SourcesPage.qml`.
- **Dependencies:** Plasma notification daemon/widget integration, app event metadata, sound file selection.
- **Integration role:** Central UX for notification policy and visibility behavior.
- **Risks:** Very high untranslated volume in actionable controls; mislocalized settings here can change interruption behavior unexpectedly.
- **Study notes:** Translate DND automation conditions and per-event toggles first; these are behavior-critical.

### `sources/desktop/plasma-workspace/po/ml/kcm_style.po`
- **Purpose:** Localization for application widget style KCM and GTK style bridge.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label policies (`stylesettings.kcfg`); GTK archive validation in `gtkpage.cpp`; style apply/configure errors in `kcmstyle.cpp`.
- **Dependencies:** Qt style plugins, GTK theme integration, QML + legacy `.ui` preview.
- **Integration role:** Controls widget rendering style and icon/text presentation policies.
- **Risks:** Mostly translated but some fuzzy/UI modernization strings remain; incorrect translation of style options can invert toolbar label behavior.
- **Study notes:** Verify option labels map exactly to enum semantics (`None`, `Text only`, `Beside icons`, `Below icon`).

### `sources/desktop/plasma-workspace/po/ml/kcminit.po`
- **Purpose:** Localization for `KCMInit` utility CLI/help text (startup init of control modules).
- **Important symbols/config:** Program description and options in `main.cpp` (`--list`, module target argument).
- **Dependencies:** KDE startup/control-module initialization path.
- **Integration role:** Mostly developer/admin-facing startup tooling text rather than end-user KCM UI.
- **Risks:** Low functional risk due small scope; legacy translator metadata retained.
- **Study notes:** Confirm command option phrasing remains concise and technically accurate for CLI users.

