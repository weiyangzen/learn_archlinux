# Research: sources/desktop/plasma-workspace/po/ru/kcm_componentchooser.po

Source group: `group-012973-d67eb2f94080`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/ru/freespacenotifier.po`
- **Purpose:** Russian localization for Plasma’s low-disk-space notifier (warnings, actions, and settings UI text).
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions like “Open in Filelight”, “Configure Warning…”.
- **Dependencies:** Tied to `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and Qt `.ui`; integrates with Filelight and file manager actions.
- **Integration role:** Provides runtime-facing warning strings and KCM labels used by notifier logic and config module.
- **Risks/study notes:** Uses both absolute MiB and percentage semantics (“and” condition); verify message intent matches logic in code. Historical obsolete strings show prior UX wording evolution.

## `sources/desktop/plasma-workspace/po/ru/kcm_autostart.po`
- **Purpose:** Russian translations for the Autostart KCM (apps/scripts/systemd units at login/logout).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (URL/file/readability checks); lifecycle/status labels from `unit.cpp`; add-entry flows in `ui/main.qml`.
- **Dependencies:** QML UI, model/backend C++ (`autostartmodel.cpp`, `unit.cpp`), systemd/journal integration.
- **Integration role:** Covers entry creation, status display, start/stop controls, logs refresh, and executable permission prompts.
- **Risks/study notes:** Heavy systemd terminology; translation accuracy must preserve state distinctions (`Running` vs `Starting` etc.). Check nuanced typo/wording quality in Russian for user trust in failure messages.

## `sources/desktop/plasma-workspace/po/ru/kcm_colors.po`
- **Purpose:** Localization for color scheme management/editor and CLI application of schemes/accent colors.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, editor tabs/options/effects, `plasma-apply-colorscheme` CLI strings.
- **Dependencies:** C++ KCM/editor code, many `.ui` previews, QML front-end, CLI helper.
- **Integration role:** Bridges theme install/import/edit/delete workflows and accent-color behavior across Plasma session.
- **Risks/study notes:** Header appears malformed (`Plural-Forms` duplicated/truncated), which can break tooling. Very large string surface increases regression risk when upstream UI changes.

## `sources/desktop/plasma-workspace/po/ru/kcm_componentchooser.po`
- **Purpose:** Translations for default application chooser (browser, email, calendar, phone, media, utilities).
- **Important symbols/config:** Component chooser classes (`componentchooser*.cpp`), MIME-association detail overlay (`ComponentOverlay.qml`), category labels in `ui/main.qml`.
- **Dependencies:** Backend component models + QML UI for default-handler selection and MIME override controls.
- **Integration role:** User-facing text for app-default assignment and warning/details when app MIME support is incomplete.
- **Risks/study notes:** Contains fuzzy/untranslated content (e.g., `Calendar:` empty `msgstr`, fuzzy calendar selector line), indicating incomplete localization that will surface in UI.

## `sources/desktop/plasma-workspace/po/ru/kcm_cursortheme.po`
- **Purpose:** Localization for cursor-theme KCM and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeouts (`launchfeedbacksettings.kcfg`), install/remove flow strings.
- **Dependencies:** C++ KCM/CLI backend, QML list/detail views, XCursor theme support.
- **Integration role:** Manages pointer theme selection, size handling, archive install, and launch-feedback UI in the same module scope.
- **Risks/study notes:** Several historic BUGME notes indicate terminology drift (“icon theme” vs cursor theme). Ensure current strings are consistently cursor-specific.

## `sources/desktop/plasma-workspace/po/ru/kcm_desktoptheme.po`
- **Purpose:** Russian translations for Plasma Style (desktop theme) KCM and CLI apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name`; install/remove errors; filter labels (light/dark/color-scheme-compatible).
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, QML main UI.
- **Integration role:** Exposes theme browsing, installation, deletion constraints (active/system themes), and session application.
- **Risks/study notes:** Straightforward module, but deletion/installation error paths should be reviewed for clarity because they’re high-friction user actions.

## `sources/desktop/plasma-workspace/po/ru/kcm_feedback.po`
- **Purpose:** Localization for Plasma user-feedback/privacy settings page.
- **Important symbols/config:** Central-disable notice, privacy explanation, sent-data view labels.
- **Dependencies:** QML-only surface in snippet (`ui/main.qml`), likely backed by KDE telemetry framework.
- **Integration role:** Communicates consent/privacy posture and controls feedback level visibility.
- **Risks/study notes:** PO revision is old (2022) while POT is 2026; at least one untranslated string (`Read more about our privacy policy`) and fuzzy block likely produce mixed-language UI.

## `sources/desktop/plasma-workspace/po/ru/kcm_fonts.po`
- **Purpose:** Translations for system font settings, anti-aliasing/hinting/subpixel controls, DPI forcing.
- **Important symbols/config:** font roles in `fontssettings.kcfg`; `forceFontDPI` in `fontsaasettingsbase.kcfg`; rendering enums from `kxftconfig.cpp`.
- **Dependencies:** C++ config backend (`kxftconfig.cpp`) and QML UI sliders/tooltips.
- **Integration role:** User guidance-heavy module; strings explain rendering tradeoffs and scaling interactions.
- **Risks/study notes:** Technical tooltip text is dense; translation precision matters for avoiding misconfiguration (especially DPI forcing and anti-aliasing exclusions). Minor typo present (“шрфит”).

## `sources/desktop/plasma-workspace/po/ru/kcm_icons.po`
- **Purpose:** Localization for icon-theme KCM install/select/remove workflows.
- **Important symbols/config:** `iconssettingsbase.kcfg` `Theme`; install progress/errors in `main.cpp`; deletion restrictions in QML.
- **Dependencies:** C++ installer/backend plus QML UI.
- **Integration role:** Handles archive validation, theme installation pipeline, and user-facing theme management actions.
- **Risks/study notes:** Header shows duplicated/malformed `Plural-Forms` line similar to `kcm_colors.po`; verify parsing in localization toolchain.

## `sources/desktop/plasma-workspace/po/ru/kcm_lookandfeel.po`
- **Purpose:** Translations for Global Theme KCM and `lnftool` CLI.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching flags (`automaticLookAndFeel*`), idle interval.
- **Dependencies:** CLI tool (`tool/lnftool.cpp`), multiple QML components for theme application/snapshot/day-night behavior.
- **Integration role:** Cross-module orchestrator affecting colors, styles, icons, cursors, fonts, layouts, splash/task switcher.
- **Risks/study notes:** High impact text: warnings about layout reset/deletion must remain explicit. Broad scope means terminology consistency across related KCMs is critical.

## `sources/desktop/plasma-workspace/po/ru/kcm_nightlight.po`
- **Purpose:** Localization for Night Light blue-light filter controls.
- **Important symbols/config:** Switching modes (always off/on/sunrise-sunset), day/night temperature sliders in Kelvin.
- **Dependencies:** QML views (`DayNightView.qml`, `main.qml`) and shared day/night timing settings from nighttime subsystem.
- **Integration role:** Front-end for per-session color-temperature behavior.
- **Risks/study notes:** Prior modes/custom-time strings are now obsolete, signaling recent UX simplification. Verify wording “increases color temperature” vs perceived warm/cool semantics.

## `sources/desktop/plasma-workspace/po/ru/kcm_nighttime.po`
- **Purpose:** Translations for shared day/night cycle configuration used by time-based features.
- **Important symbols/config:** Sunrise/sunset source mode, manual times, transition duration, geolocation options, map interactions.
- **Dependencies:** QML (`main.qml`, `SunPath.qml`, `WorldMap.qml`) and GeoClue2/location service integration.
- **Integration role:** Foundational scheduling settings consumed by Night Light and dynamic wallpaper-style features.
- **Risks/study notes:** Polar day/night edge-case messaging is present and important; geolocation privacy explanation must stay accurate and visible.

## `sources/desktop/plasma-workspace/po/ru/kcm_notifications.po`
- **Purpose:** Russian localization for notification system KCM (global and per-application behavior).
- **Important symbols/config:** Do Not Disturb triggers, popup placement/timeout, history/badges/progress-job settings, per-event sound/popup toggles.
- **Dependencies:** C++ (`kcm.cpp`, `sourcesmodel.cpp`) + QML pages (`ApplicationConfiguration.qml`, `SourcesPage.qml`, `PopupPositionDialog.qml`).
- **Integration role:** Central control plane for notification UX and policy (system + app-level overrides).
- **Risks/study notes:** Large policy surface with subtle conditionals (critical vs low priority, DND exemptions). String clarity directly affects user expectations and interruption control.

