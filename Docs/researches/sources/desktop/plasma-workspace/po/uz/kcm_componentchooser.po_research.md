# Research: sources/desktop/plasma-workspace/po/uz/kcm_componentchooser.po

Source group: `group-013093-bcce4f7d94a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/uz/kcm_colors.po`
- **Purpose:** Uzbek localization for Plasma’s Colors KCM, color-scheme editor dialogs, previews, and `plasma-apply-colorscheme` CLI messages.
- **Important symbols/configuration:** References to `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`), many UI labels from `ui/main.qml`, editor forms, and install/remove workflow strings.
- **Dependencies:** Tied to C++ (`colors.cpp`, `plasma-apply-colorscheme.cpp`), QML (`AccentColorUI.qml`, `main.qml`), and `.ui` forms for previews/editing.
- **Integration role:** User-visible text layer for theme selection, accent color behavior, scheme import/download/install, and editor validation/errors.
- **Risks:** Very old Uzbek revision date vs new POT; many `fuzzy`/empty translations and possible semantic drift in newer features (accent-from-wallpaper, titlebar accent, deletion constraints).
- **Study notes:** Prioritize untranslated error paths and modern feature strings; confirm terminology consistency for “scheme/theme/accent/selection”.

### FILE: `sources/desktop/plasma-workspace/po/uz/kcm_componentchooser.po`
- **Purpose:** Uzbek strings for default application chooser (browser, mail, terminal, PDF, media, maps, etc.).
- **Important symbols/configuration:** Category labels in `ui/main.qml`, detailed MIME reassignment flow in `ui/ComponentOverlay.qml`, per-component chooser prompts in `components/componentchooser*.cpp`.
- **Dependencies:** C++ component chooser backends + QML front-end with MIME compatibility warnings.
- **Integration role:** Localized UX for system default app routing and MIME conflict handling.
- **Risks:** High untranslated/fuzzy density; warning text precision matters (forced MIME association could confuse users if unclear).
- **Study notes:** Verify consistency between “default app” labels and MIME capability warnings.

### FILE: `sources/desktop/plasma-workspace/po/uz/kcm_cursortheme.po`
- **Purpose:** Uzbek localization for pointer theme KCM, pointer size, theme install flow, and launch-feedback dialog.
- **Important symbols/configuration:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeout entries, CLI `plasma-apply-cursortheme` strings.
- **Dependencies:** C++ install/apply logic (`kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`), QML pages (`ui/main.qml`, `LaunchFeedbackDialog.qml`, `Delegate.qml`), Xcursor theme size reporting.
- **Integration role:** Covers both configuration UI and command-line application of cursor themes.
- **Risks:** Some strings say “icon theme archive” in cursor context; translation clarity can degrade troubleshooting.
- **Study notes:** Check restart-required messages and deletion constraints wording carefully.

### FILE: `sources/desktop/plasma-workspace/po/uz/kcm_fonts.po`
- **Purpose:** Uzbek localization for global font configuration, anti-aliasing, hinting, subpixel rendering, and DPI controls.
- **Important symbols/configuration:** `fontsaasettingsbase.kcfg` (`forceFontDPI`), `fontssettings.kcfg` font role entries (general/fixed/small/toolbar/menu/title), subpixel/hinting enum labels from `kxftconfig.cpp`.
- **Dependencies:** QML UI (`ui/main.qml`, `FontWidget.qml`) plus fontconfig-related backend terminology.
- **Integration role:** User guidance/warnings for rendering quality, scaling strategy, and unsafe font-size choices.
- **Risks:** Technical tooltip text is long and nuanced; mistranslation can cause incorrect DPI/scaling usage.
- **Study notes:** Validate technical terms (“hinting”, “sub-pixel”, “global scale”) and warning severity phrasing.

### FILE: `sources/desktop/plasma-workspace/po/uz/kcm_icons.po`
- **Purpose:** Uzbek localization for icon theme selection, installation, and removal.
- **Important symbols/configuration:** `iconssettingsbase.kcfg` (`Theme`), install status/error strings from `main.cpp`, QML action labels/tooltips in `ui/main.qml`.
- **Dependencies:** Theme archive handling in C++ and front-end actions in QML.
- **Integration role:** Localizes primary icon-theme management flow including partial-install warnings.
- **Risks:** Old translation base; newer deletion-state tooltips and install progress strings may remain untranslated.
- **Study notes:** Ensure archive/error terminology remains consistent with cursor/style modules.

### FILE: `sources/desktop/plasma-workspace/po/uz/kcm_style.po`
- **Purpose:** Uzbek strings for application style KCM, icon/menu/toolbar presentation options, and GTK theme integration.
- **Important symbols/configuration:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label policies), GTK archive validation (`gtkpage.cpp`), style-apply errors (`kcmstyle.cpp`).
- **Dependencies:** C++ style config backend + QML pages (`ui/main.qml`, `GtkStylePage.qml`, `EffectSettingsPopup.qml`) + preview UI.
- **Integration role:** Bridges Qt/KDE styling and GNOME/GTK style choices in one control panel.
- **Risks:** Mixed legacy/new terms; wrong translation may blur difference between “application style” and “GTK theme”.
- **Study notes:** Review toolbar label mode translations (“Text only”, “Beside icons”, “Below icon”).

### FILE: `sources/desktop/plasma-workspace/po/uz/kfontinst.po`
- **Purpose:** Large Uzbek localization surface for font installation/management stack (installer, viewer, printer, KCM, KIO backend, Unicode browsing).
- **Important symbols/configuration:** Workflow strings across `KCmFontInst.cpp`, `JobRunner.cpp`, `GroupList.cpp`, `FontList.cpp`; backend errors in `kio/KioFonts.cpp`; classification constants in `lib/KfiConstants.h`; Unicode block/script names.
- **Dependencies:** Multiple executables (`Installer`, `Viewer`, `Printer`), KCM UI, KIO protocol handler, fontconfig engine.
- **Integration role:** End-to-end user/admin font lifecycle: install/move/enable/disable/delete/print/group/export plus diagnostics.
- **Risks:** Very high volume and critical prompts (delete/move/authentication). Incomplete translation can cause destructive-action misunderstandings.
- **Study notes:** Prioritize confirmation dialogs, permission errors, and backend-failure text; then normalize Unicode/script naming strategy.

### FILE: `sources/desktop/plasma-workspace/po/uz/kio_applications.po`
- **Purpose:** Uzbek localization for KIO `applications:/` virtual folder labels/errors.
- **Important symbols/configuration:** Minimal strings in `kio_applications.cpp` (“Applications”, “Programs”, unknown folder error).
- **Dependencies:** KIO slave/module exposing app menu hierarchy.
- **Integration role:** Naming and fallback error text when browsing application entries via KIO.
- **Risks:** Small file, but wrong folder/error wording affects discoverability in file managers.
- **Study notes:** Keep “Applications/Programs” terminology consistent with the rest of Plasma Uzbek locale.

### FILE: `sources/desktop/plasma-workspace/po/uz/klipper.po`
- **Purpose:** Uzbek localization for Klipper clipboard manager: history, actions, QR generation, edit flows, shortcuts, and detailed configuration.
- **Important symbols/configuration:** Rich config strings in `configdialog.cpp` and `klipper.kcfg` (`MaxClipItems`, selection/clipboard sync, action popup timeout, MIME actions, history persistence), action/command editors (`editactiondialog.cpp`, `editcommanddialog.cpp`), QML applet pages.
- **Dependencies:** C++ core/history/action engine + QML UI (`ClipboardMenu`, delegates, `BarcodePage`, `EditPage`).
- **Integration role:** Localized behavior-critical UX for clipboard privacy, automation, and history management.
- **Risks:** Many nuanced explanations/tooltips; mistranslation can alter privacy expectations (selection syncing, image capture, history persistence).
- **Study notes:** Validate policy-option wording first, then command-output semantics (`Ignore` / replace / append clipboard).

### FILE: `sources/desktop/plasma-workspace/po/uz/ksmserver.po`
- **Purpose:** Uzbek localization for Plasma session manager startup/shutdown and session restoration/resource-failure notifications.
- **Important symbols/configuration:** Startup access checks in `main.cpp`, logout/session status in `logout.cpp`, resource exhaustion diagnostics in `server.cpp`.
- **Dependencies:** Core session manager (`ksmserver`) and its notification surfaces.
- **Integration role:** Critical runtime messaging when session start/restore fails or logout is interrupted.
- **Risks:** Security/operations wording must be exact (read/write access, broken app restore, exhausted session resources).
- **Study notes:** Ensure failure messages remain clear and actionable; prioritize admin-facing startup diagnostics.

