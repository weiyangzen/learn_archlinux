# Research: sources/desktop/plasma-workspace/po/km/kcm_componentchooser.po

Source group: `group-012879-5d150aaf13bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/km/freespacenotifier.po`
- **Purpose:** Khmer localization for Plasma’s low-disk-space notifier (warning text, actions, and settings UI).
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; action labels like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and Qt UI form `freespacenotifier_prefs_base.ui`; localization pipeline uses KDE i18n PO tooling.
- **Integration role:** Supplies runtime strings for notifications and config module; includes `%1/%2/%3` placeholders in partition warnings.
- **Risks:** Many `msgstr` are empty/fuzzy; PO revision is very old (2010) vs POT 2025, so newer UX text is likely untranslated; placeholder/order mistakes would break message clarity.
- **Study notes:** Verify translated semantics for threshold logic (“MiB and percentage”) and ensure partition-specific messages preserve variable meaning.

### `sources/desktop/plasma-workspace/po/km/kcm_autostart.po`
- **Purpose:** Khmer strings for the Session/Autostart KCM, including app/script entries and systemd unit state/log UI.
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (“absolute url”, exists/readable/file checks); unit states in `unit.cpp` (`Running`, `Starting`, `Failed`); QML actions (`Add New`, `Login Script…`, `Logout Script…`, `Refresh`).
- **Dependencies:** C++ model/backend (`autostartmodel.cpp`, `unit.cpp`) + QML frontend (`ui/main.qml`, `ui/entry.qml`), likely systemd and journal access.
- **Integration role:** Localizes add/remove/manage autostart flows and runtime state introspection text.
- **Risks:** Heavy untranslated surface (many empty `msgstr`); fuzzy legacy translations may use old terminology (“KDE” vs “session/Plasma”); status/error strings are user-critical.
- **Study notes:** Check context-sensitive labels (`@label`, `@action`) and ensure systemd concepts (“active/inactive”, logs) are translated consistently.

### `sources/desktop/plasma-workspace/po/km/kcm_colors.po`
- **Purpose:** Khmer localization for Plasma color scheme KCM, color-scheme editor, and CLI apply tool messaging.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper` in `colorssettings.kcfg`; CLI strings from `plasma-apply-colorscheme.cpp`; extensive editor UI tokens (`scmeditor*`, `setpreview.ui`).
- **Dependencies:** C++ KCM/editor code, multiple Qt Designer `.ui` forms, QML UI, and KConfigXT; references to external color name syntax and scheme files (`*.colors`).
- **Integration role:** Enables localized management of scheme install/edit/delete, accent-color policy, previews, and command-line feedback.
- **Risks:** Very large, partially stale PO (2010 revision vs 2026 POT); many fuzzy strings and empty translations in new accent/CLI flows; high chance of terminology drift.
- **Study notes:** Prioritize untranslated install/apply/error paths and new accent-color options; verify placeholder safety in CLI outputs.

### `sources/desktop/plasma-workspace/po/km/kcm_componentchooser.po`
- **Purpose:** Khmer localization for default-application chooser (browser, mail, calendar, terminal, file manager, media apps, map, archive manager).
- **Important symbols/config:** Per-component prompts (`Select default ...`), MIME compatibility warnings (`’%1’ seems to not support ... %2`), and override actions (`Open All in %1`, `Force All to Open in %1`).
- **Dependencies:** Component chooser C++ classes under `components/`, QML UI (`ui/main.qml`, `ComponentOverlay.qml`), MIME/app association backend.
- **Integration role:** Localizes app-category UI and safety details when selected apps don’t fully advertise MIME support.
- **Risks:** Many empty/fuzzy entries; potentially sensitive wording for “force” actions and compatibility warnings; old translations include legacy window-manager content that is now obsolete.
- **Study notes:** Validate MIME-type phrasing and placeholders `%1/%2` to avoid misleading association prompts.

### `sources/desktop/plasma-workspace/po/km/kcm_cursortheme.po`
- **Purpose:** Khmer localization for pointer-theme KCM and launch-feedback dialog.
- **Important symbols/config:** `cursorTheme`, `cursorSize` in `cursorthemesettings.kcfg`; launch feedback timeouts in `launchfeedbacksettings.kcfg`; CLI text from `plasma-apply-cursortheme.cpp`.
- **Dependencies:** KCM C++ (`kcmcursortheme.cpp`), QML (`ui/main.qml`, `LaunchFeedbackDialog.qml`), xcursor backend (`xcursor/xcursortheme.cpp`), theme archive handling.
- **Integration role:** Covers install/remove/apply pointer themes, size handling, restart notices, and launch animation settings.
- **Risks:** Mixed terminology (“icon theme archive” wording appears in cursor module strings), many untranslated lines, and restart requirement messaging could confuse users if inconsistent.
- **Study notes:** Review archive-related error strings for precision and ensure pointer-size availability text remains technically accurate.

### `sources/desktop/plasma-workspace/po/km/kcm_desktoptheme.po`
- **Purpose:** Khmer localization for Plasma Style (desktop theme) KCM and CLI theme switcher.
- **Important symbols/config:** `name` in `desktopthemesettings.kcfg` (current Plasma Style); install/remove errors in `kcm.cpp`; list/apply strings in `plasma-apply-desktoptheme.cpp`; QML filters (`All/Light/Dark/Color scheme compatible`).
- **Dependencies:** KCM backend, QML frontend, theme package install/remove workflow.
- **Integration role:** Localizes style selection, file install, download, edit/remove restrictions, and command-line theme operations.
- **Risks:** Significant untranslated modern strings; old translation base may map “theme” ambiguously across Plasma style vs other theme types.
- **Study notes:** Confirm consistent term choice for “Plasma Style” vs generic “Theme” and validate delete-protection tooltips.

### `sources/desktop/plasma-workspace/po/km/kcm_fonts.po`
- **Purpose:** Khmer localization for Fonts KCM (font role selection, anti-aliasing, subpixel rendering, hinting, DPI).
- **Important symbols/config:** KConfig entries for `font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`, plus `forceFontDPI` (X11).
- **Dependencies:** `kxftconfig.cpp` enums (subpixel/hinting options), QML UI (`ui/main.qml`, `FontWidget.qml`), font rendering stack assumptions (X11/Wayland notes).
- **Integration role:** Presents typography controls and explanatory warnings/tips for rendering/scaling behavior.
- **Risks:** New advisory text is largely untranslated; incorrect translation could mislead users on DPI/scaling best practices; terminology must match rendering concepts.
- **Study notes:** Prioritize tooltip/localization quality for anti-aliasing, hinting, and DPI warnings due to high user-impact decisions.

### `sources/desktop/plasma-workspace/po/km/kcm_icons.po`
- **Purpose:** Khmer localization for icon theme KCM (install/get/remove/select icon themes).
- **Important symbols/config:** `Theme` entry in `iconssettingsbase.kcfg`; install workflow/status from `main.cpp`; QML actions and delete constraints.
- **Dependencies:** Theme archive handling in C++, QML list/manage UI, KDE icon theme infrastructure.
- **Integration role:** Localizes icon-theme lifecycle and runtime user feedback during installs.
- **Risks:** Older PO with many legacy removed strings; some modern strings still empty/fuzzy; archive error language must stay precise.
- **Study notes:** Check consistency between install progress messages and final success/partial-failure reporting.

### `sources/desktop/plasma-workspace/po/km/kcm_style.po`
- **Purpose:** Khmer localization for application widget style KCM, including icon/toolbar presentation options and GTK style page.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes in `stylesettings.kcfg`; GTK theme archive validation in `gtkpage.cpp`; style apply failure in `kcmstyle.cpp`.
- **Dependencies:** C++ backend dialogs, `stylepreview.ui`, QML pages (`main.qml`, `EffectSettingsPopup.qml`, `GtkStylePage.qml`), GTK theme integration.
- **Integration role:** Bridges Qt/KDE style settings with optional GNOME/GTK style configuration in one module.
- **Risks:** Several core strings still untranslated; ambiguous toolbar label modes if wording is inconsistent; GTK archive type errors need clear localization.
- **Study notes:** Validate option labels (`None`, `Text only`, `Beside icons`, `Below icon`) for UI compactness and clarity.

### `sources/desktop/plasma-workspace/po/km/kcminit.po`
- **Purpose:** Khmer localization for `kcminit` utility help/CLI text (startup initialization of control modules).
- **Important symbols/config:** Command descriptions in `main.cpp` for listing startup modules and selecting a configuration module to run.
- **Dependencies:** `kcminit` executable and KDE translation catalog loading.
- **Integration role:** Provides localized CLI/help output for a startup-time infrastructure tool.
- **Risks:** Small file, but very old revision; any untranslated/unclear option text can hinder troubleshooting for startup behavior.
- **Study notes:** Low volume; easy candidate for full translation completion and quick consistency pass with current Plasma terminology.

