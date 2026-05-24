# Research: sources/desktop/plasma-workspace/po/si/kcm_componentchooser.po

Source group: `group-012995-f95f7b19f039`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/si/kcm_autostart.po`
- **Purpose:** Sinhala localization for Plasma’s Autostart KCM (apps/scripts/systemd units run at login/logout/startup).
- **Important symbols/configuration:** Strings reference `autostartmodel.cpp`, `unit.cpp`, and QML (`ui/main.qml`, `ui/entry.qml`) for validation errors, unit lifecycle (`Running`, `Starting`, `Failed`), log refresh, and add/remove actions.
- **Dependencies:** KDE i18n pipeline (`kde-format` PO), QML UI, systemd unit state/log integration (journal/log loading text strongly indicates this).
- **Integration role:** Supplies user-facing text for Autostart settings and runtime controls in Sinhala.
- **Risks:** Many `msgstr` empty/fuzzy; old KDE-era translations coexist with modern Plasma/systemd terminology, increasing mixed-language or outdated wording risk.
- **Study notes:** Prioritize untranslated operational strings (Start/Stop, logs, script types) because they affect core usability.

## `sources/desktop/plasma-workspace/po/si/kcm_colors.po`
- **Purpose:** Sinhala localization for Color Scheme KCM, color-scheme editor, and `plasma-apply-colorscheme`.
- **Important symbols/configuration:** `colorssettings.kcfg` keys include `colorScheme`, `accentColor`, wallpaper-derived accent flags; extensive editor UI labels for color roles/effects; CLI strings for apply/list/validate scheme and accent color.
- **Dependencies:** KConfigXT (`.kcfg`), Qt Widgets editor UIs (`.ui`), QML KCM UI, command-line tool path.
- **Integration role:** Covers both interactive settings and scriptable theme changes.
- **Risks:** Very large file with partial/legacy translation; fuzzy entries around newer accent-color and filtering features can cause inconsistent UX.
- **Study notes:** Validate terminology consistency across KCM UI and CLI (`scheme`, `accent`, `inactive/disabled`, `link/visited`).

## `sources/desktop/plasma-workspace/po/si/kcm_componentchooser.po`
- **Purpose:** Localization for default application/component chooser (browser, mail, terminal, media, map, etc.).
- **Important symbols/configuration:** Component-specific selectors (`componentchooser*.cpp`), MIME compatibility warning overlay in QML (`ComponentOverlay.qml`), and force/manual association actions.
- **Dependencies:** Plasma KCM UI + MIME/application association backend (implied by MIME strings).
- **Integration role:** Text layer for setting default handlers and explaining MIME support mismatches.
- **Risks:** Empty/fuzzy translations on warnings/details can hide important compatibility caveats.
- **Study notes:** Focus on precision for “default”, “force”, and MIME-warning phrasing to avoid user misconfiguration.

## `sources/desktop/plasma-workspace/po/si/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM, launch-feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/configuration:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), launch-feedback timeout settings (`launchfeedbacksettings.kcfg`), install/remove/open theme flow, size availability text.
- **Dependencies:** Cursor theme archive handling, Plasma session apply tool, QML dialogs for feedback animation modes.
- **Integration role:** Enables Sinhala UI for pointer theme management and launch feedback behavior.
- **Risks:** Some strings still use “icon theme archive” wording in cursor context; empty/fuzzy entries may confuse installation error handling.
- **Study notes:** Check terminology normalization: pointer/cursor/theme/archive/session restart.

## `sources/desktop/plasma-workspace/po/si/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) selection, install/remove, and `plasma-apply-desktoptheme`.
- **Important symbols/configuration:** `desktopthemesettings.kcfg` theme name key; QML filters (`All/Light/Dark/Color scheme compatible`), “Follows color scheme”, edit/remove tooltips.
- **Dependencies:** Plasma style package management and session-level apply tool.
- **Integration role:** User-facing language for choosing and managing Plasma visual style.
- **Risks:** Significant untranslated modern strings; legacy entries reference old workflows.
- **Study notes:** Align “Plasma Style” naming consistently versus older “Desktop Theme” wording.

## `sources/desktop/plasma-workspace/po/si/kcm_fonts.po`
- **Purpose:** Localization for font configuration KCM (font roles, anti-aliasing, subpixel rendering, hinting, DPI).
- **Important symbols/configuration:** `fontsaasettingsbase.kcfg` (`forceFontDPI` on X11), `fontssettings.kcfg` font-role keys, subpixel/hinting enums in `kxftconfig.cpp`, QML warnings for very small/large fonts and display fonts.
- **Dependencies:** Fontconfig/Xft-style rendering settings, QML controls, display scaling integration guidance.
- **Integration role:** Critical text for readability/accessibility tuning and rendering quality tradeoffs.
- **Risks:** Untranslated guidance/tooltips can lead to incorrect DPI/scaling choices; X11-specific DPI setting may be misunderstood in mixed sessions.
- **Study notes:** Review warning texts first; they carry behavioral constraints and recommended alternatives.

## `sources/desktop/plasma-workspace/po/si/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM (install, fetch, remove, open archive).
- **Important symbols/configuration:** `iconssettingsbase.kcfg` current icon theme key; install progress/status strings in `main.cpp`; deletion guard tooltips in QML.
- **Dependencies:** Icon theme archive parsing/installation and KCM QML frontend.
- **Integration role:** Sinhala text for global icon theme management.
- **Risks:** Mixed translated/untranslated operational messages; partial-install warning needs clear translation due to data integrity implications.
- **Study notes:** Prioritize archive validation, install-failure, and deletion-guard strings.

## `sources/desktop/plasma-workspace/po/si/kcm_style.po`
- **Purpose:** Localization for application widget style KCM, toolbar/icon behavior options, and GTK theme bridge page.
- **Important symbols/configuration:** `stylesettings.kcfg` keys (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label styles), GTK archive validation string, style config dialog errors.
- **Dependencies:** Qt style plugins, optional GTK theme integration UI, QML popup for icon/toolbar behavior.
- **Integration role:** Text for cross-toolkit appearance settings and style fine-tuning.
- **Risks:** Empty critical failure strings (“Failed to apply selected style”) reduce diagnosability; wording drift between Qt/GTK pages possible.
- **Study notes:** Ensure consistent translation of style-label modes (`None`, `Text only`, `Beside icons`, `Below icon`).

## `sources/desktop/plasma-workspace/po/si/kcminit.po`
- **Purpose:** Localization for `kcminit` utility (startup initialization of control modules).
- **Important symbols/configuration:** `main.cpp` strings for app description, list-startup-modules option, and single module execution parameter.
- **Dependencies:** CLI startup infrastructure for Plasma/KCM initialization.
- **Integration role:** Minimal but important command-line/help text localization.
- **Risks:** Very small file but mostly untranslated core help text.
- **Study notes:** Low volume, high clarity impact for command-line users; quick win for completeness.

