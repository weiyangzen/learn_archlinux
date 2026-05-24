# Research: sources/desktop/plasma-workspace/po/af/kcm_componentchooser.po

Source group: `group-012701-fadaaf47dc18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/af/kcm_colors.po`
- **Purpose:** Afrikaans localization for Plasma’s Colors KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorssettings.kcfg` keys like `colorScheme`, `accentColor`, `accentColorFromWallpaper`; many UI strings for `editor/*.ui`, `ui/main.qml`, `ui/AccentColorUI.qml`.
- **Dependencies (inferred):** Qt/QML UI, KDE KCM framework, KConfigXT (`*.kcfg`), color scheme file format (`*.colors`), and CLI integration.
- **Integration role:** Provides user-visible text for scheme install/import/remove flows, preview labels/tooltips, accent-color modes, and command-line success/error output.
- **Risks:** Large number of `fuzzy` and empty translations; old `PO-Revision-Date` (2005) vs recent POT date suggests high drift and mixed-quality UX in Afrikaans.
- **Study notes:** Prioritize untranslated runtime/error messages and new accent-color/wallpaper-related strings; validate consistency of “scheme/theme/accent” terminology.

## `sources/desktop/plasma-workspace/po/af/kcm_componentchooser.po`
- **Purpose:** Afrikaans localization for default-application chooser (browser, mail, calendar, terminal, media apps, etc.).
- **Important symbols/config:** `componentchooser*.cpp` selectors per app category; QML strings for MIME compatibility warnings and “View Details/Configure Manually”.
- **Dependencies (inferred):** MIME association stack, desktop entry metadata, KDE component chooser backend, QML frontend.
- **Integration role:** Text for selecting defaults and handling cases where chosen app doesn’t advertise all required MIME types.
- **Risks:** Many untranslated/fuzzy strings in critical warning paths can obscure MIME mismatch behavior for users.
- **Study notes:** Focus on warnings/actions around forced MIME reassignment; those are high-impact comprehension points.

## `sources/desktop/plasma-workspace/po/af/kcm_cursortheme.po`
- **Purpose:** Afrikaans localization for pointer-theme KCM and `plasma-apply-cursortheme` CLI, including launch-feedback settings.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeouts, `ui/LaunchFeedbackDialog.qml`.
- **Dependencies (inferred):** Cursor theme archives, icon/theme install paths, Plasma session state, QML UI.
- **Integration role:** Covers install/overwrite flows, restart-required notices, size handling, and feedback animation options.
- **Risks:** Mixed cursor/icon wording in some messages; fuzzy/untranslated errors may confuse archive validation/install failures.
- **Study notes:** Verify terminology consistency (`pointer`, `cursor`, `icon theme archive`) and restart messaging.

## `sources/desktop/plasma-workspace/po/af/kcm_fonts.po`
- **Purpose:** Afrikaans localization for Fonts KCM (font families, anti-aliasing, hinting, subpixel, DPI).
- **Important symbols/config:** `fontssettings.kcfg` and `fontsaasettingsbase.kcfg`; `kxftconfig.cpp` option labels (`RGB/BGR`, hinting levels); QML warnings/tooltips.
- **Dependencies (inferred):** Fontconfig/Xft pipeline, X11 DPI behavior, Qt/QML controls, KDE settings backend.
- **Integration role:** User guidance for typography quality/performance tradeoffs and scaling best practices.
- **Risks:** Complex explanatory text mostly untranslated; users may misconfigure DPI/scaling due to missing localized warnings.
- **Study notes:** Highest priority is long-form tooltip/info translations about DPI and anti-aliasing side effects.

## `sources/desktop/plasma-workspace/po/af/kcm_icons.po`
- **Purpose:** Afrikaans localization for icon-theme management KCM.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), install/remove/open theme actions in `ui/main.qml`, archive validation/install progress in `main.cpp`.
- **Dependencies (inferred):** Icon theme archive handling, filesystem install locations, QML frontend.
- **Integration role:** Messaging for theme import/download/delete constraints (active/system-installed protections).
- **Risks:** Untranslated install errors and progress strings reduce operability during failure/recovery.
- **Study notes:** Ensure all install lifecycle strings are translated and consistent with pointer/theme modules.

## `sources/desktop/plasma-workspace/po/af/kcm_style.po`
- **Purpose:** Afrikaans localization for application style KCM, toolbar/icon label options, and GTK theme bridge.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `toolButtonStyle*`); GTK page strings for archive install and preview.
- **Dependencies (inferred):** Qt widget style plugins, GTK theme integration layer, QML dialogs/popups.
- **Integration role:** Controls cross-toolkit visual consistency (Qt style + GNOME/GTK app style).
- **Risks:** Key configuration/error strings partly untranslated, especially around GTK archive validation and style apply failures.
- **Study notes:** Validate “main vs secondary toolbar label” terminology and GTK wording clarity.

## `sources/desktop/plasma-workspace/po/af/kfontinst.po`
- **Purpose:** Afrikaans localization for full font-management stack (installer, viewer, printer, KCM, KIO fonts backend).
- **Important symbols/config:** Major classes referenced: `Installer`, `Printer`, `Viewer`, `KCmFontInst`, `JobRunner`, `FontList`, `GroupList`, `KioFonts`, `FcEngine`, Unicode block/script labels.
- **Dependencies (inferred):** Fontconfig, filesystem/system daemon backend, KIO slave, printing path, privilege boundary (personal vs system fonts).
- **Integration role:** End-user flows for install/move/delete/enable/disable fonts, duplicate scanning, group management, preview/print, backend errors.
- **Risks:** Very large surface with many untranslated operational/error strings; high chance of broken UX in critical destructive actions.
- **Study notes:** Prioritize confirmation/error dialogs and backend-failure messages; then review high-frequency list/action labels.

## `sources/desktop/plasma-workspace/po/af/kio_applications.po`
- **Purpose:** Afrikaans localization for KIO `applications:/` virtual location labels/errors.
- **Important symbols/config:** Minimal strings: “Applications”, “Programs”, and unknown-folder error.
- **Dependencies (inferred):** KIO worker for application menu hierarchy.
- **Integration role:** Naming and error text in file-dialog/navigation contexts.
- **Risks:** Small file but untranslated error can hurt troubleshooting.
- **Study notes:** Low volume; easy quick win for full translation coverage.

## `sources/desktop/plasma-workspace/po/af/klipper.po`
- **Purpose:** Afrikaans localization for Klipper clipboard manager (history, actions, regex commands, QML applet UI).
- **Important symbols/config:** `klipper.kcfg` options (`SyncClipboards`, `MaxClipItems`, action popup timeout, image/text selection behavior); dialogs for action/command editing.
- **Dependencies (inferred):** Clipboard/selection semantics (X11/Wayland behavior layer), QML applet, command execution, regex engine.
- **Integration role:** Core UX text for clipboard history management, action automation, QR-code generation/copy, and safety prompts.
- **Risks:** Extensive untranslated modern strings; misunderstandings likely in privacy/data-retention and action-execution settings.
- **Study notes:** Prioritize configuration tooltips and destructive prompts (“clear history”, starred item removal), then action editor guidance.

## `sources/desktop/plasma-workspace/po/af/krdb.po`
- **Purpose:** Afrikaans localization for `krdb` generated header text (resource/config export comments).
- **Important symbols/config:** Header template string created by Plasma with timestamp/version placeholder.
- **Dependencies (inferred):** Plasma-to-Xresources/GTK bridge tooling.
- **Integration role:** Mostly informational comments in generated config outputs.
- **Risks:** Very small scope; limited runtime impact.
- **Study notes:** Keep wording aligned with current Plasma terminology.

## `sources/desktop/plasma-workspace/po/af/ksmserver.po`
- **Purpose:** Afrikaans localization for Plasma session manager (`ksmserver`) startup, logout, restore, and resource-exhaustion notifications.
- **Important symbols/config:** `main.cpp` startup checks (read/write access, lock mode flags), `logout.cpp` status, `server.cpp` session-resource exhaustion messages.
- **Dependencies (inferred):** XSMP/X11 session management protocol, app restore infrastructure, notification system.
- **Integration role:** Critical lifecycle messaging during login/logout/session restore failure paths.
- **Risks:** Untranslated failure notifications can block user diagnosis of startup/restore issues.
- **Study notes:** High-priority translation targets are startup-failure blocks and resource-exhaustion warnings.

