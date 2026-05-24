# Research: sources/desktop/plasma-workspace/po/nds/kcm_componentchooser.po

Source group: `group-012909-b64ff6304487`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/nds/freespacenotifier.po`
- **Purpose:** Low Saxon localization for Plasma free-space warning module (notification text + settings UI text).
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `freespacenotifier.kcfg`); actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and `.ui` forms; integrates with Filelight and file manager actions.
- **Integration role:** User-facing strings for low disk-space detection and warning configuration in Plasma settings/notifications.
- **Risks:** Many `fuzzy` entries and empty `msgstr` values; `PO-Revision-Date` (2014) is much older than `POT-Creation-Date` (2025) => likely incomplete/obsolete translation quality.
- **Study notes:** Check plural/placeholder correctness for `%1/%2/%3` partition warnings and consistency between MiB + percentage threshold messaging.

### `sources/desktop/plasma-workspace/po/nds/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM UI (apps/scripts/systemd units lifecycle, logs, add/remove entries).
- **Important symbols/config:** Strings tied to `autostartmodel.cpp`, `unit.cpp`, QML pages (`ui/main.qml`, `ui/entry.qml`); states `Running/Not running/Starting/Stopping/Failed`.
- **Dependencies:** Systemd unit control/status, journal log retrieval, script executability checks.
- **Integration role:** Plasma System Settings module for startup/logout scripts and autostart apps.
- **Risks:** Large untranslated surface (many empty `msgstr`), fuzzy legacy strings, and terminology drift (“startup/session/systemd”) can confuse users.
- **Study notes:** Validate accessibility-context strings (`@label`, `@action`) and error paths (“Unable to load logs”, GetAll call failures).

### `sources/desktop/plasma-workspace/po/nds/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM + color scheme editor + CLI apply tool strings.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`; editor dialogs/tabs (“Options”, “Colors”, “Disabled”); CLI messages from `plasma-apply-colorscheme.cpp`.
- **Dependencies:** KConfig (`colorssettings.kcfg`), editor UI files, scheme import/install logic, accent-color parsing (SVG/hex mention).
- **Integration role:** Core appearance stack: selecting/installing/editing/applying color schemes for Plasma session.
- **Risks:** File is very large with mixed-era strings and many fuzzy/untranslated entries; stale PO date (2014) vs POT 2026 implies high regression risk in new features (accent-from-wallpaper, scheme filters).
- **Study notes:** Prioritize modern paths: install-from-file, dark/light filters, delete restrictions, and CLI error messaging consistency.

### `sources/desktop/plasma-workspace/po/nds/kcm_componentchooser.po`
- **Purpose:** Localization for default application chooser (browser, mail, calendar, terminal, media, maps, etc.).
- **Important symbols/config:** Component chooser classes (`componentchooser*.cpp`) and QML overlay for MIME-type compatibility details and forced associations.
- **Dependencies:** MIME association framework, application model, category UI in `ui/main.qml`.
- **Integration role:** System-wide default app selection and MIME behavior transparency.
- **Risks:** Many empty/fuzzy strings in critical warnings (“may not open all file types”); incorrect localization here can mislead default-handler decisions.
- **Study notes:** Verify wording around “force open” vs “open all in” semantics and MIME mismatch warnings.

### `sources/desktop/plasma-workspace/po/nds/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM + launch feedback dialog + CLI apply tool.
- **Important symbols/config:** `cursorTheme`, `cursorSize`; launch feedback timeout settings; apply-tool messages for theme/size fallback.
- **Dependencies:** Theme archive install logic, icon folder operations, launch feedback settings, QML dialogs.
- **Integration role:** Pointer visual configuration and startup feedback behavior in Plasma.
- **Risks:** Message mismatch (“icon theme archive” wording in cursor context) may indicate source-side terminology inconsistency; many untranslated strings.
- **Study notes:** Recheck restart-required messaging consistency across KCM and CLI tool; validate delete-protection tooltips for active/system themes.

### `sources/desktop/plasma-workspace/po/nds/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme` CLI.
- **Important symbols/config:** Current theme key (`desktopthemesettings.kcfg`), theme install/remove/apply/list messages, QML filters (all/light/dark/color-scheme compatible).
- **Dependencies:** Theme package install/remove backend, QML management UI.
- **Integration role:** Controls Plasma visual shell style separate from broader global look-and-feel.
- **Risks:** Old translation baseline with newer feature strings likely untranslated; potential user confusion between “theme”, “style”, and “Plasma style”.
- **Study notes:** Confirm terminology normalization and failure-path translations (“Removing theme failed: %1”).

### `sources/desktop/plasma-workspace/po/nds/kcm_fonts.po`
- **Purpose:** Localization for font settings KCM (font roles, anti-aliasing, hinting, subpixel rendering, DPI forcing).
- **Important symbols/config:** `forceFontDPI` (X11), role keys (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`), AA exclusion range.
- **Dependencies:** `kxftconfig.cpp` (hinting/subpixel enums), QML-based UI warnings and tooltips.
- **Integration role:** Core typography/rendering controls for Plasma and Qt apps.
- **Risks:** High-impact warnings/tooltips are partly untranslated; mislocalization could cause harmful DPI/hinting choices.
- **Study notes:** Focus review on modern guidance text (global scaling vs DPI forcing, Display-font warning, minimum 4pt enforcement).

### `sources/desktop/plasma-workspace/po/nds/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM (install/get/remove icon themes).
- **Important symbols/config:** Current icon theme key (`iconssettingsbase.kcfg`), install progress/status messages from `main.cpp`, deletion restrictions in QML.
- **Dependencies:** Theme archive downloader/installer, QML theme list management.
- **Integration role:** System icon theme management and user feedback during install.
- **Risks:** Some core success/failure strings untranslated; old removed strings dominate historical tail, increasing maintenance noise.
- **Study notes:** Validate archive-type and progress messages for multi-theme archives (“most themes installed” partial success case).

### `sources/desktop/plasma-workspace/po/nds/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme (Look and Feel) KCM + `lnftool` CLI.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching by time/idle + idle interval.
- **Dependencies:** QML flows for apply scope, theme snapshot/save, preview image selection, day/night cycle configuration.
- **Integration role:** Top-level “global theme” orchestrator applying multiple appearance/layout subsystems at once.
- **Risks:** Many key strings untranslated; this module contains destructive warnings (layout reset) where clarity is critical.
- **Study notes:** Audit wording for “what gets applied” checklists and irreversible delete/reset prompts.

### `sources/desktop/plasma-workspace/po/nds/kcm_style.po`
- **Purpose:** Localization for application widget style KCM, toolbar/icon visibility options, GTK style integration.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes for main/secondary toolbars.
- **Dependencies:** Style plugin config dialog loading, GTK theme archive validation, QML pages for style/GTK/effects popup.
- **Integration role:** Bridges Qt widget style choices and optional GTK theme alignment.
- **Risks:** Untranslated GTK/style configuration strings can block usability; failure message for selected style apply is important and currently untranslated.
- **Study notes:** Verify enum mappings (“None/Text only/Beside icons/Below icon”) and consistency between KDE/GTK wording.

### `sources/desktop/plasma-workspace/po/nds/kcminit.po`
- **Purpose:** Localization for `kcminit` utility that runs startup initialization of control modules.
- **Important symbols/config:** CLI descriptions for listing startup modules and selecting a module to run.
- **Dependencies:** `main.cpp` only (small surface).
- **Integration role:** Boot/session init glue for KCM-related startup actions.
- **Risks:** Minimal; file is small and mostly translated, but very old revision date indicates low active maintenance.
- **Study notes:** Confirm whether deprecated/removed messages (e.g., “Module %1 not found”) still match current codepaths.

### `sources/desktop/plasma-workspace/po/nds/kfontinst.po`
- **Purpose:** Large localization file for font management suite (installer, printer, viewer, KCM, backend KIO/fontconfig interactions).
- **Important symbols/config:** Core classes in strings: `KCmFontInst`, `FontList`, `GroupList`, `JobRunner`, `KioFonts`, `FcEngine`, Unicode block/script labels.
- **Dependencies:** Fontconfig, KIO font ioslave, privilege/escalation flows, file/archive operations, print/view tools.
- **Integration role:** End-to-end font lifecycle management (install/move/enable/disable/delete/group/export/preview/print).
- **Risks:** Very large and operationally sensitive; untranslated or fuzzy error messages affect destructive actions and auth flows. Also contains localization-heavy technical catalogs (Unicode blocks/scripts) where precision matters.
- **Study notes:** Prioritize transactional UX paths (confirm dialogs, backend failure causes, privilege errors) and placeholders/HTML-rich messages.

### `sources/desktop/plasma-workspace/po/nds/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO slave labels.
- **Important symbols/config:** Root labels “Applications/Programs” and unknown-folder error string.
- **Dependencies:** `kio_applications.cpp` only.
- **Integration role:** Virtual filesystem/category naming in file dialogs/browsers for application entries.
- **Risks:** Small scope, but mislabeling impacts discoverability/navigation.
- **Study notes:** Ensure consistency of “Applications” vs “Programs” in Low Saxon style guide across Plasma.

