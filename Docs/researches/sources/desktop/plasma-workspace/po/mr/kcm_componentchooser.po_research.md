# Research: sources/desktop/plasma-workspace/po/mr/kcm_componentchooser.po

Source group: `group-012903-d6912f34eb9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/mr/freespacenotifier.po`
- **Purpose:** Marathi localization for Plasma free-space notifier UI, config labels, and warning notifications.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `freespacenotifier.kcfg`); actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies visible from strings:** `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier_prefs_base.ui`, KConfigXT (`.kcfg`) and Qt UI forms.
- **Integration role:** Supplies translated runtime text for low-disk-space alerts and settings module; affects user-facing warnings for root/home/partition thresholds.
- **Risks:** Many `msgstr` are empty and some entries are marked `fuzzy`; Marathi users will see English fallback or outdated wording.
- **Study notes:** Header metadata is old (`PO-Revision-Date: 2013`) while template date is recent (`2025-11-17`), indicating translation lag against newer features (dual MiB + percentage logic).

### `sources/desktop/plasma-workspace/po/mr/kcm_autostart.po`
- **Purpose:** Marathi localization for Autostart KCM, including app/script autostart management and systemd unit status controls.
- **Important symbols/config:** Validation errors from `autostartmodel.cpp` (absolute URL/file/readability checks); status labels in `unit.cpp` (`Running`, `Starting`, `Failed`); QML actions in `ui/main.qml` and `ui/entry.qml` (add/remove/start/stop, login/logout script flows).
- **Dependencies visible from strings:** systemd unit management, journal/log loading, QML UI layer, model/backend (`autostartmodel.cpp`, `unit.cpp`).
- **Integration role:** Localized control surface for session startup items and systemd-backed autostart entries.
- **Risks:** Heavy untranslated surface (many empty `msgstr`) and fuzzy legacy translations; state/status clarity may degrade for Marathi users.
- **Study notes:** File reflects evolution from older “KDE autostart manager” to newer session/systemd model; obsolete entries are retained as historical `#~` strings.

### `sources/desktop/plasma-workspace/po/mr/kcm_colors.po`
- **Purpose:** Marathi localization for Colors KCM, color-scheme editor, accent-color options, and CLI color scheme apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper` (`colorssettings.kcfg`); install/import error messages in `colors.cpp`; editor UI strings (`scmeditor*`, `preview.ui`, `setpreview.ui`); CLI in `plasma-apply-colorscheme.cpp`.
- **Dependencies visible from strings:** KCM + standalone editor, KConfigXT, QML and `.ui` forms, command-line utility, possible online scheme download/install path.
- **Integration role:** Provides translated text for selecting/editing schemes, accent behavior, and importing/removing schemes across Plasma appearance stack.
- **Risks:** Very large catalog with mixed completeness; many new accent/wallpaper and modern UI strings are untranslated, increasing English fallback incidence.
- **Study notes:** POT is very recent (`2026-04-24`) vs old revision (`2013`), so this file is a high-priority i18n debt area.

### `sources/desktop/plasma-workspace/po/mr/kcm_componentchooser.po`
- **Purpose:** Marathi localization for default-application/component chooser (browser, mail, calendar, phone, media, file manager, terminal, map, etc.).
- **Important symbols/config:** Component-specific selectors (`componentchooser*.cpp`), MIME capability warnings and override actions in `ui/ComponentOverlay.qml`, category/group labels in `ui/main.qml`.
- **Dependencies visible from strings:** MIME association logic, per-component chooser classes, QML UI.
- **Integration role:** Drives localized UX for setting default handlers and inspecting MIME compatibility gaps.
- **Risks:** Many current strings are untranslated; Marathi users likely get mixed-language dialogs, especially in details/override flows.
- **Study notes:** Obsolete block shows transition from older KDE component chooser wording to modern Plasma default app taxonomy.

### `sources/desktop/plasma-workspace/po/mr/kcm_cursortheme.po`
- **Purpose:** Marathi localization for cursor theme selection, install/remove, cursor size, and launch-feedback options.
- **Important symbols/config:** `cursorTheme`, `cursorSize` (`cursorthemesettings.kcfg`); launch feedback timeouts (`launchfeedbacksettings.kcfg`); apply CLI messages in `plasma-apply-cursortheme.cpp`; install/download validation in `kcmcursortheme.cpp`.
- **Dependencies visible from strings:** theme archive handling, QML delegates/dialogs, XCursor theme size reporting (`xcursortheme.cpp`), Plasma session restart requirement.
- **Integration role:** Localized interaction for pointer theme lifecycle and startup animation feedback settings.
- **Risks:** Translation mix includes outdated “KDE restart” wording alongside newer Plasma wording; some modern strings remain untranslated/fuzzy.
- **Study notes:** Historic mouse-settings legacy entries remain in `#~`, useful for tracing scope reduction to cursor-only KCM.

### `sources/desktop/plasma-workspace/po/mr/kcm_desktoptheme.po`
- **Purpose:** Marathi localization for Plasma Style (desktop theme) KCM and CLI theme application utility.
- **Important symbols/config:** Current style name in `desktopthemesettings.kcfg`; install/remove status in `kcm.cpp`; filtering and management actions in `ui/main.qml`; CLI list/apply in `plasma-apply-desktoptheme.cpp`.
- **Dependencies visible from strings:** KCM backend install/remove pipeline, QML UI, command-line apply tool.
- **Integration role:** Exposes localized theme discovery, filtering (light/dark/color-scheme-compatible), install/remove, and apply operations.
- **Risks:** Newer strings (filters/tooltips/errors) mostly untranslated; likely inconsistent Marathi experience in the modern UI.
- **Study notes:** Shows naming shift toward “Plasma Style” terminology; old “Desktop Theme Details” workflow is preserved only in obsolete entries.

### `sources/desktop/plasma-workspace/po/mr/kcm_fonts.po`
- **Purpose:** Marathi localization for Fonts KCM covering font role selection, anti-aliasing, hinting, subpixel rendering, and DPI behavior.
- **Important symbols/config:** `forceFontDPI` (X11), role fonts (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`) from `.kcfg`; rendering enums in `kxftconfig.cpp`; extensive guidance/warnings in `ui/main.qml`.
- **Dependencies visible from strings:** fontconfig/Xft-style rendering options, QML UI logic for validation/warnings, scaling integration with Display & Monitor settings.
- **Integration role:** Localized configuration for typography and rendering quality across Plasma apps.
- **Risks:** Guidance text is substantial and many entries are untranslated; this is risky because misread rendering/DPI advice can cause usability regressions.
- **Study notes:** POT date (`2026-05-21`) is very recent, and text indicates explicit distinction between font sizing and global screen scaling best practices.

### `sources/desktop/plasma-workspace/po/mr/kcm_icons.po`
- **Purpose:** Marathi localization for icon theme KCM (install/get/remove/select icon themes).
- **Important symbols/config:** `Theme` key in `iconssettingsbase.kcfg`; install pipeline/status in `main.cpp`; theme management UI in `ui/main.qml`.
- **Dependencies visible from strings:** archive extraction/validation, theme installer, QML-based management UI.
- **Integration role:** User-facing localization for icon theme lifecycle and active-theme protection rules.
- **Risks:** Core flow partially translated, but many modern tooltips/actions are untranslated; mixed UX likely.
- **Study notes:** Obsolete section contains legacy advanced icon effects UI (default/active/disabled effects), suggesting functional simplification in current module.

### `sources/desktop/plasma-workspace/po/mr/kcm_style.po`
- **Purpose:** Marathi localization for application widget style KCM, toolbar/menu icon behavior, and GTK style integration.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, `toolButtonStyle`, `toolButtonStyleOtherToolbars` (`stylesettings.kcfg`); GTK theme archive validation (`gtkpage.cpp`); style apply errors (`kcmstyle.cpp`); QML pages for icon/toolbar and GTK configuration.
- **Dependencies visible from strings:** Qt widget style backend, GTK theme bridge, QML popup/pages, preview form (`stylepreview.ui`).
- **Integration role:** Central localized control for Qt app style plus GNOME/GTK theme alignment in Plasma settings.
- **Risks:** Numerous fuzzy/empty translations in key labels and actions can confuse style and toolbar behavior configuration.
- **Study notes:** File reflects migration from older tabbed QWidget UI to modern QML-based configuration surfaces.

### `sources/desktop/plasma-workspace/po/mr/kcminit.po`
- **Purpose:** Marathi localization for `kcminit`, the startup initializer that runs Control Module init routines.
- **Important symbols/config:** CLI/help strings in `main.cpp` for listing startup modules and selecting module to run.
- **Dependencies visible from strings:** command-line startup infrastructure for KCM initialization.
- **Integration role:** Mostly non-GUI operational text; appears in help/diagnostic contexts during session startup tooling.
- **Risks:** Low surface area; translation appears mostly complete for active entries.
- **Study notes:** Minimal file with stable scope; little evidence of recent feature churn compared to other KCM PO files.

