# Research: sources/desktop/plasma-workspace/po/kk/kcm_componentchooser.po

Source group: `group-012877-d11c5bdb3c65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/kk/freespacenotifier.po`
- **Purpose:** Kazakh localization for Plasma’s low-disk-space notifier module and its settings UI.
- **Important symbols/configuration:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and `freespacenotifier_prefs_base.ui`.
- **Integration role:** Supplies user-facing text for notifications and KCM settings; tied directly to disk-space warning behavior messaging.
- **Risks:** Many untranslated `msgstr ""` and `#, fuzzy` entries; old `PO-Revision-Date` (2010) vs POT (2025) suggests localization lag and mixed old/new wording.
- **Study notes:** Verify threshold explanation consistency (MiB + % combined condition) and newly added action labels.

### FILE: `sources/desktop/plasma-workspace/po/kk/kcm_autostart.po`
- **Purpose:** Kazakh localization for Autostart KCM (apps/scripts/systemd unit lifecycle at login/logout/startup).
- **Important symbols/configuration:** Validation errors in `autostartmodel.cpp`; systemd unit status labels in `unit.cpp`; add-entry flows in `ui/main.qml`.
- **Dependencies:** QML UI (`ui/main.qml`, `ui/entry.qml`), model/backend (`autostartmodel.cpp`, `unit.cpp`), systemd/journal integration text.
- **Integration role:** Localizes management UI for autostart items, runtime state, logs, and add/remove operations.
- **Risks:** High untranslated volume for new QML/systemd strings; multiple fuzzy translations from older KDE wording (“Startup”, “Add Script...”) may be semantically stale.
- **Study notes:** Prioritize translating status/action pairs (`Start/Stop`, `Running/Failed`) and new accessibility context strings.

### FILE: `sources/desktop/plasma-workspace/po/kk/kcm_colors.po`
- **Purpose:** Kazakh localization for Colors KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/configuration:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; extensive editor UI roles and previews.
- **Dependencies:** Core logic (`colors.cpp`), settings schema (`colorssettings.kcfg`), editor sources/UI (`editor/*`), CLI (`plasma-apply-colorscheme.cpp`), QML (`ui/main.qml`, `ui/AccentColorUI.qml`).
- **Integration role:** Covers full lifecycle: install/import schemes, edit/save, apply scheme/accent, and preview semantics across color roles.
- **Risks:** Very large catalog with many fuzzy/empty strings; old translation base may mismatch newer accent-color and wallpaper-derived workflows.
- **Study notes:** Check terminology consistency for “accent”, “highlighted/disabled text”, and filter categories (all/light/dark schemes).

### FILE: `sources/desktop/plasma-workspace/po/kk/kcm_componentchooser.po`
- **Purpose:** Kazakh localization for default-application chooser (browser, mail, terminal, media, docs, map, etc.).
- **Important symbols/configuration:** Component-specific selectors (`componentchooser*.cpp`), MIME support warning/detail overlay in QML.
- **Dependencies:** Multiple chooser backends (`components/componentchooser*.cpp`) and QML UI (`ui/main.qml`, `ui/ComponentOverlay.qml`).
- **Integration role:** Localizes system default app assignment UX and MIME-coverage diagnostics.
- **Risks:** Many new strings untranslated; older translations were from legacy component chooser and may not fit current MIME/detail UX.
- **Study notes:** Validate “force open” wording for potentially unsafe override actions.

### FILE: `sources/desktop/plasma-workspace/po/kk/kcm_cursortheme.po`
- **Purpose:** Kazakh localization for pointer theme KCM, launch-feedback dialog, and cursor-theme apply CLI.
- **Important symbols/configuration:** `cursorTheme`, `cursorSize` (`cursorthemesettings.kcfg`); launch feedback timeouts in `launchfeedbacksettings.kcfg`; restart-session notice.
- **Dependencies:** KCM backend (`kcmcursortheme.cpp`), CLI (`plasma-apply-cursortheme.cpp`), QML (`ui/main.qml`, `ui/Delegate.qml`, `ui/LaunchFeedbackDialog.qml`), theme parser (`xcursor/xcursortheme.cpp`).
- **Integration role:** Localizes theme install/remove/apply flow and launch animation controls.
- **Risks:** Several strings still mention “icon theme archive” in cursor context, suggesting upstream text reuse that can confuse translation accuracy; many untranslated new strings.
- **Study notes:** Ensure consistent distinction between pointer theme vs icon theme in Kazakh phrasing.

### FILE: `sources/desktop/plasma-workspace/po/kk/kcm_desktoptheme.po`
- **Purpose:** Kazakh localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme` CLI.
- **Important symbols/configuration:** Current style name in `desktopthemesettings.kcfg`; theme filters (`all/light/dark/color-scheme compatible`) and “Follows color scheme”.
- **Dependencies:** Backend (`kcm.cpp`), CLI (`plasma-apply-desktoptheme.cpp`), QML UI (`ui/main.qml`).
- **Integration role:** Localizes install/get/remove/apply desktop style workflow.
- **Risks:** Old translation revision (2013) with many untranslated modern strings; likely inconsistent “theme/style” terminology across legacy and current Plasma wording.
- **Study notes:** Standardize “Plasma Style” naming to avoid confusion with color scheme and widget style modules.

### FILE: `sources/desktop/plasma-workspace/po/kk/kcm_fonts.po`
- **Purpose:** Kazakh localization for Fonts KCM (font roles, anti-aliasing, hinting, subpixel rendering, DPI).
- **Important symbols/configuration:** Font-role keys in `fontssettings.kcfg`; `forceFontDPI` in `fontsaasettingsbase.kcfg`; rendering modes from `kxftconfig.cpp`.
- **Dependencies:** Backend enums (`kxftconfig.cpp`) and comprehensive QML UI (`ui/main.qml`, `ui/FontWidget.qml`).
- **Integration role:** Provides text for typography and rendering tuning in Plasma session.
- **Risks:** New guidance-heavy strings (Display-font warnings, DPI/tooltips) mostly untranslated; potential UX gap in safety warnings.
- **Study notes:** Review technical term consistency for “hinting”, “sub-pixel”, and X11-specific DPI forcing.

### FILE: `sources/desktop/plasma-workspace/po/kk/kcm_icons.po`
- **Purpose:** Kazakh localization for icon theme KCM.
- **Important symbols/configuration:** Current theme key `Theme` in `iconssettingsbase.kcfg`; install/get/remove/open theme flows.
- **Dependencies:** Backend install logic (`main.cpp`) and QML UI (`ui/main.qml`).
- **Integration role:** Localizes icon theme management including archive validation and installation status.
- **Risks:** Core modern UI strings are still untranslated; older removed strings indicate substantial UI evolution since last full localization pass.
- **Study notes:** Confirm deletion-tooltips semantics (active/system themes cannot be removed) are clearly translated.

### FILE: `sources/desktop/plasma-workspace/po/kk/kcm_style.po`
- **Purpose:** Kazakh localization for Application Style KCM, GTK style page, and icon/toolbar effect settings popup.
- **Important symbols/configuration:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, `toolButtonStyle`, `toolButtonStyleOtherToolbars` in `stylesettings.kcfg`.
- **Dependencies:** Backend (`kcmstyle.cpp`, `gtkpage.cpp`, `styleconfdialog.cpp`), preview UI (`stylepreview.ui`), QML pages (`ui/main.qml`, `ui/GtkStylePage.qml`, `ui/EffectSettingsPopup.qml`).
- **Integration role:** Bridges Qt widget style and GTK theme configuration in one module.
- **Risks:** Mixed old/new terminology; many fuzzy and untranslated entries for new GNOME/GTK and toolbar-label flows.
- **Study notes:** Verify consistency between “application style”, “Plasma style”, and “GTK theme” to reduce cross-KCM ambiguity.

### FILE: `sources/desktop/plasma-workspace/po/kk/kcminit.po`
- **Purpose:** Kazakh localization for `kcminit` startup initializer CLI/help text.
- **Important symbols/configuration:** Startup module listing and module selection options from `main.cpp`.
- **Dependencies:** Single C++ entrypoint (`main.cpp`), no large UI surface.
- **Integration role:** Localizes diagnostics/help for startup-time KCM initialization.
- **Risks:** Small file but very old revision (2008); likely low impact yet potentially outdated phrasing.
- **Study notes:** Minimal maintenance burden; mostly stable operational strings.

### FILE: `sources/desktop/plasma-workspace/po/kk/kfontinst.po`
- **Purpose:** Kazakh localization for full font management stack: installer, viewer, printer, KCM, KIO backend, and font metadata utilities.
- **Important symbols/configuration:** Personal/system scope choices, duplicate scanning, group operations, enable/disable/move/delete flows, backend error taxonomy.
- **Dependencies:** Broad surface across `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`; includes Unicode block/script names and preview samples.
- **Integration role:** Central localization for font lifecycle and browsing infrastructure used by KDE/Plasma font tooling.
- **Risks:** Very large and complex catalog increases drift risk; some newer strings are untranslated while many legacy strings are retained as obsolete, complicating maintenance.
- **Study notes:** Prioritize operational/error strings first (job runner/backend failures), then high-volume taxonomy entries (Unicode/script/category labels).

### FILE: `sources/desktop/plasma-workspace/po/kk/kio_applications.po`
- **Purpose:** Kazakh localization for `applications:/` KIO slave labels/errors.
- **Important symbols/configuration:** Root labels “Applications/Programs” and unknown-folder error.
- **Dependencies:** `kio_applications.cpp` only.
- **Integration role:** Localizes virtual applications directory browsing in KDE file/dialog contexts.
- **Risks:** Small, stable surface; old revision date suggests low churn but should still be checked against current phrasing standards.
- **Study notes:** Straightforward; likely no complex plural/context issues.

