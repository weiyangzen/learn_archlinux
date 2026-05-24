# Research: sources/desktop/plasma-workspace/po/ne/kcm_componentchooser.po

Source group: `group-012911-bfa17f70f4bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/ne/kcm_colors.po`
- **Purpose:** Nepali localization for Plasma’s Colors KCM, color-scheme editor, preview widgets, and `plasma-apply-colorscheme` CLI messages.
- **Important symbols/config:** `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`); many `msgctxt` namespaces like `color-kcm-preview`, `color-kcm-set-preview`, and filter/tooltips in `ui/main.qml`.
- **Dependencies:** Strings are consumed by C++ (`colors.cpp`, editor sources), Qt Designer `.ui` files, and QML (`ui/main.qml`, `ui/AccentColorUI.qml`), using KDE i18n (`kde-format`).
- **Integration role:** Provides all user-facing text for scheme install/import/remove, accent-color mode selection, preview labels, and warning/error paths.
- **Risks:** PO is very old (`PO-Revision-Date: 2007-11-05`) vs POT (`2026-04-24`); many `fuzzy`/empty `msgstr` entries mean English fallback or outdated wording in critical actions (delete/install/error).
- **Study notes:** Prioritize untranslated/fuzzy strings tied to failures and destructive actions; keep `msgctxt`-specific short labels (`link`, `visited`, `a`, `i`, `+`, `!`, `=`) consistent because they map to semantic color roles.

### FILE: `sources/desktop/plasma-workspace/po/ne/kcm_componentchooser.po`
- **Purpose:** Nepali localization for the “Default Applications” component chooser KCM.
- **Important symbols/config:** Category/role strings for browser, email, calendar, terminal, file manager, media apps; overlay texts for MIME compatibility diagnostics and “force open in app” actions.
- **Dependencies:** `components/componentchooser*.cpp`, `applicationmodel.cpp`, and QML UI (`ui/main.qml`, `ui/ComponentOverlay.qml`).
- **Integration role:** Drives labeling and warnings when assigning default handlers and MIME associations.
- **Risks:** Many new strings are untranslated while legacy obsolete block is large; potential user confusion around MIME mismatch warnings and “Force All to Open in %1”.
- **Study notes:** Validate translation clarity for safety/override actions and MIME diagnostics first; these strings affect trust in default-app changes.

### FILE: `sources/desktop/plasma-workspace/po/ne/kcm_cursortheme.po`
- **Purpose:** Nepali localization for cursor theme management and launch-feedback settings.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeout fields, CLI text for `plasma-apply-cursortheme` (theme name, listing, size override).
- **Dependencies:** C++ backend (`kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, `xcursor/xcursortheme.cpp`) plus QML (`ui/main.qml`, `ui/LaunchFeedbackDialog.qml`, `ui/Delegate.qml`).
- **Integration role:** Covers install/remove/overwrite flow, restart notices, launch animation options, and pointer-size presentation.
- **Risks:** Old PO date (`2007-11-04`) vs POT (`2026-03-21`), many untranslated entries, and some wording shifts (icon-theme archive text in cursor context) can confuse users.
- **Study notes:** Focus on restart-required notices, overwrite prompts, and pluralized seconds (`%1 second(s)`) because they are operationally important.

### FILE: `sources/desktop/plasma-workspace/po/ne/kcm_fonts.po`
- **Purpose:** Nepali localization for Plasma Fonts KCM (font roles, anti-aliasing, hinting, subpixel rendering, DPI behavior).
- **Important symbols/config:** `fontssettings.kcfg` font-role keys, `fontsaasettingsbase.kcfg` (`forceFontDPI` on X11), `kxftconfig.cpp` enumerations for subpixel/hinting presets.
- **Dependencies:** C++ font config mapping (`kxftconfig.cpp`) and QML UI (`ui/main.qml`, `ui/FontWidget.qml`) with explanatory tooltips/warnings.
- **Integration role:** Supplies guidance-heavy UI text affecting readability/scaling decisions system-wide.
- **Risks:** High-impact advisory strings are often untranslated; users may miss warnings about tiny/huge fonts, “Display” fonts, or DPI side effects.
- **Study notes:** Audit tooltip fidelity and technical terms (`Vendor default`, `Sub-pixel`, `Hinting`, `DPI`); preserve unit formatting (`%1 pt`) and minimum-size logic messaging.

### FILE: `sources/desktop/plasma-workspace/po/ne/kcm_icons.po`
- **Purpose:** Nepali localization for icon theme selection/install/remove KCM.
- **Important symbols/config:** `iconssettingsbase.kcfg` key `Theme`; install pipeline messages in `main.cpp`; QML actions/tooltips for deletion constraints.
- **Dependencies:** C++ installer/runtime status code (`main.cpp`) and QML front-end (`ui/main.qml`).
- **Integration role:** User-facing status during archive validation, install progress, and removable-theme policy.
- **Risks:** Untranslated strings in critical paths (download failure, delete restrictions) and aging translation baseline (`2007-11-04` vs POT `2026-01-31`).
- **Study notes:** Prioritize completion/error/progress messages and non-deletable-theme explanations to reduce destructive mistakes.

### FILE: `sources/desktop/plasma-workspace/po/ne/kcm_style.po`
- **Purpose:** Nepali localization for application style KCM, including Qt widget style controls and GNOME/GTK theme integration.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes); GTK theme import strings (`GtkStylePage.qml`); style apply/config errors (`kcmstyle.cpp`, `gtkpage.cpp`).
- **Dependencies:** C++ style backend and config dialogs, Qt `.ui` preview, and QML pages (`main.qml`, `EffectSettingsPopup.qml`, `GtkStylePage.qml`).
- **Integration role:** Governs wording for style selection, icon/text toolbar behavior, GTK bridge setup, and related configuration popups.
- **Risks:** Many modern strings are missing/fuzzy; nuanced option labels (“Text only” vs “Beside icons” vs “Below icon”) are easy to mistranslate and change meaning.
- **Study notes:** Verify terminology consistency across Qt/GTK sections and ensure failure messages for style application remain explicit.

### FILE: `sources/desktop/plasma-workspace/po/ne/kcminit.po`
- **Purpose:** Nepali localization for `kcminit` CLI/help output (startup initialization of control modules).
- **Important symbols/config:** `main.cpp` app description and command options: list startup modules, run specific module.
- **Dependencies:** Single C++ entrypoint (`main.cpp`) with KDE i18n formatting.
- **Integration role:** Primarily terminal/help text used in session startup tooling and diagnostics.
- **Risks:** Small file but stale translation date (`2007-11-04` vs POT `2025-12-04`); outdated or fuzzy phrasing can reduce CLI clarity.
- **Study notes:** Low volume, high leverage: finalize help/option text first for accurate operational guidance.

