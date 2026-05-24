# Research: sources/desktop/plasma-workspace/po/fy/kcm_componentchooser.po

Source group: `group-012808-5e07d723caa8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/fy/kcm_autostart.po`
- **Purpose:** Frysk localization catalog for Plasma’s Autostart KCM (apps/scripts/systemd units at login/logout/pre-startup).
- **Important symbols/config:** Strings map to `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`; includes validation errors (`not absolute url`, `not readable`), systemd unit state labels (`Running/Starting/Failed`), and add/remove script actions.
- **Dependencies:** KCM UI (QML), systemd unit control/log retrieval, autostart model backend.
- **Integration role:** Supplies end-user text for autostart management UI and runtime status/error surfaces.
- **Risks:** Many empty `msgstr` and `fuzzy` markers; old `PO-Revision-Date` (2009) vs recent POT (2025) suggests partial/outdated translation coverage.
- **Study notes:** Prioritize untranslated runtime/error/status strings first (they affect operability more than static labels).

### FILE: `sources/desktop/plasma-workspace/po/fy/kcm_colors.po`
- **Purpose:** Frysk localization for Color Scheme KCM + color scheme editor + CLI (`plasma-apply-colorscheme`).
- **Important symbols/config:** `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, wallpaper accent toggle); editor dialogs (`scmeditor*`), preview labels, and CLI messages for apply/list/invalid theme/accent.
- **Dependencies:** Plasma color-scheme infrastructure (`*.colors` files), QML KCM UI, editor widgets, optional online scheme download/install path.
- **Integration role:** Localizes both interactive theme editing and command-line color scheme application flows.
- **Risks:** Very large catalog with many untranslated/fuzzy entries; mixed legacy/new terminology (KDE→Plasma, inactive/disabled effects) may cause inconsistent UX wording.
- **Study notes:** Verify accent-color related strings and new filter labels (“Light/Dark schemes”) for completeness, since these are newer feature surfaces.

### FILE: `sources/desktop/plasma-workspace/po/fy/kcm_componentchooser.po`
- **Purpose:** Frysk translation for default app/component chooser (browser, mail, calendar, terminal, file manager, media apps, map, etc.).
- **Important symbols/config:** Per-component chooser classes (`componentchooser*.cpp`), MIME support warning/detail overlay (`ComponentOverlay.qml`), category groupings (`Internet`, `Multimedia`, `Documents`, `Utilities`).
- **Dependencies:** MIME/app association layer, QML KCM UI, per-service chooser backends.
- **Integration role:** User-facing labels/warnings while setting system default applications.
- **Risks:** Many new strings untranslated; mismatch risk around MIME capability warnings (“may not open all file types”) leading to unclear failure hints.
- **Study notes:** Focus on untranslated warnings and action buttons (“View Details”, “Force All to Open in %1”) because they impact recovery workflows.

### FILE: `sources/desktop/plasma-workspace/po/fy/kcm_cursortheme.po`
- **Purpose:** Frysk localization for pointer theme KCM and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), launch feedback settings UI (`LaunchFeedbackDialog.qml`), install/remove theme prompts, CLI apply/list/size fallback messaging.
- **Dependencies:** Cursor/icon theme archives, Plasma session state, launch-feedback config, QML UI.
- **Integration role:** Localizes pointer theme selection, installation, deletion safeguards, and launch animation preferences.
- **Risks:** Terminology drift (“icon theme archive” text inside cursor module), many untranslated strings, and restart-required notices may be missed by users if not localized.
- **Study notes:** Audit archive-validation/error strings for correctness (cursor vs icon wording) and translation completeness.

### FILE: `sources/desktop/plasma-workspace/po/fy/kcm_desktoptheme.po`
- **Purpose:** Frysk translation for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), install/remove/apply/list messages, QML filters (“All/Light/Dark/Color scheme compatible”), edit/remove guard tooltips.
- **Dependencies:** Plasma theme packages (`zip/tar.*`), KCM backend (`kcm.cpp`), CLI apply tool.
- **Integration role:** Provides localized UX for browsing, applying, installing, and removing Plasma styles.
- **Risks:** Numerous untranslated strings and old PO revision; could expose English fallback in critical actions (install/remove failure).
- **Study notes:** Check destructive-action prompts and compatibility filter text first for usability clarity.

### FILE: `sources/desktop/plasma-workspace/po/fy/kcm_fonts.po`
- **Purpose:** Frysk localization for Fonts KCM (font roles, AA, subpixel, hinting, DPI).
- **Important symbols/config:** `fontsaasettingsbase.kcfg` (`forceFontDPI`), `fontssettings.kcfg` font-role keys, `kxftconfig.cpp` option enums (subpixel/hinting), QML warnings about scaling and display fonts.
- **Dependencies:** Qt/KDE font config stack, X11-specific DPI forcing, global display scaling interaction.
- **Integration role:** Localizes configuration UI and guidance text that affects rendering quality/system legibility.
- **Risks:** New explanatory tooltips and safety warnings mostly untranslated; can reduce user understanding of risky settings (small fonts, forced DPI).
- **Study notes:** Prioritize long-form guidance strings and anti-aliasing/hinting labels for functional comprehension.

### FILE: `sources/desktop/plasma-workspace/po/fy/kcm_icons.po`
- **Purpose:** Frysk localization for icon theme KCM.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), install/download/open/remove flows in `main.cpp` and `ui/main.qml`, system/active theme delete restrictions.
- **Dependencies:** Icon theme archive handling, KCM QML UI, potentially KNewStuff (“Get New…”).
- **Integration role:** Localized management of icon theme lifecycle (install/select/remove).
- **Risks:** Multiple untranslated modern strings; partial legacy translations may produce mixed-language UI.
- **Study notes:** Check install failure/success and deletion guard messages first, then browse/filter UI labels.

### FILE: `sources/desktop/plasma-workspace/po/fy/kcm_style.po`
- **Purpose:** Frysk translation for application widget style KCM (Qt style, GTK style integration, toolbar/icon display options).
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes), GTK page strings (`GtkStylePage.qml`), style config errors (`kcmstyle.cpp`).
- **Dependencies:** Qt widget styles, GTK theme archive import, style plugin config dialogs.
- **Integration role:** Localizes appearance controls bridging Qt app style and GNOME/GTK style settings.
- **Risks:** Critical failures (“Failed to apply selected style”) are untranslated; possible user confusion when style apply/config fails.
- **Study notes:** Validate translated enums for toolbar label modes and GTK install flow terminology consistency.

### FILE: `sources/desktop/plasma-workspace/po/fy/kcminit.po`
- **Purpose:** Frysk localization for `KCMInit` startup initializer tool.
- **Important symbols/config:** CLI strings for listing startup modules and selecting a module (`main.cpp` options).
- **Dependencies:** KCM startup infrastructure.
- **Integration role:** Mostly low-surface CLI/help text during startup module initialization tooling.
- **Risks:** Small file but old translation metadata; likely minor impact compared to UI-heavy modules.
- **Study notes:** Minimal; verify command-line help accuracy with current options.

### FILE: `sources/desktop/plasma-workspace/po/fy/kfontinst.po`
- **Purpose:** Large Frysk catalog for font management suite (installer, printer, viewer, KCM, KIO slave, preview components).
- **Important symbols/config:** Core classes include `KCmFontInst`, `FontList`, `GroupList`, `JobRunner`, `KioFonts`, `FcEngine`, Unicode block/script labels; includes install scope prompt (personal/system), enable/disable/move/delete flows, duplicate scan, preview/print dialogs.
- **Dependencies:** Fontconfig stack, backend daemon, KIO `fonts:/`, UI actions, authorization paths for system-wide changes.
- **Integration role:** End-to-end localization for font lifecycle management and inspection tools.
- **Risks:** Very broad surface with mixed language-team metadata (`Language-Team: Nederlands` while `Language: fy`), many strings and states increase inconsistency risk; operational errors must be clear but many may be stale/fuzzy.
- **Study notes:** High-priority audit target: backend error strings, destructive confirmations, and status/progress text used during install/remove/enable operations.

### FILE: `sources/desktop/plasma-workspace/po/fy/kio_applications.po`
- **Purpose:** Frysk localization for `kio_applications` virtual directory worker.
- **Important symbols/config:** Folder labels (`Applications`, `Programs`) and unknown-folder error.
- **Dependencies:** KIO worker for application entries.
- **Integration role:** Provides localized names/errors for browsing applications through KIO.
- **Risks:** Small, low complexity; limited impact.
- **Study notes:** Quick consistency check with other locales for “Applications/Programs” naming conventions.

### FILE: `sources/desktop/plasma-workspace/po/fy/klipper.po`
- **Purpose:** Frysk localization for Klipper clipboard manager (history, actions, QR/barcode, edit UI, shortcuts, settings).
- **Important symbols/config:** `klipper.kcfg` keys for history retention, clipboard-selection sync, action popup behavior, MIME actions, whitespace trimming; dialogs for action/command regex rules; QML menu/delegate/editor pages.
- **Dependencies:** Clipboard/history model, regex-based action engine (`urlgrabber`), QML plasmoid UI, shortcut integration.
- **Integration role:** Localizes both runtime clipboard interaction UI and advanced action automation configuration.
- **Risks:** Many modern strings untranslated; complex explanations/tooltips (selection vs clipboard semantics) are crucial and currently likely fallback to English; destructive history-clear and starred-item removal confirmations must stay clear.
- **Study notes:** Prioritize localization of semantic help text and action-rule editing strings (`match pattern`, command output modes).

### FILE: `sources/desktop/plasma-workspace/po/fy/krdb.po`
- **Purpose:** Frysk translation for `krdb` resource database sync messages (notably generated header comment text).
- **Important symbols/config:** Template header line generated by Plasma (`# created by KDE Plasma, %1`).
- **Dependencies:** Plasma settings export path to X resources/GTK bridge contexts.
- **Integration role:** Minor localized text in generated config comments.
- **Risks:** Very small scope; mostly harmless if untranslated, but indicates ongoing KDE→Plasma wording migration.
- **Study notes:** Low priority; keep terminology aligned with current Plasma branding.

