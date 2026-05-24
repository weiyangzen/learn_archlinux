# Research: sources/desktop/plasma-workspace/po/xh/kcm_componentchooser.po

Source group: `group-013099-790bb698ddd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/xh/kcm_colors.po`

- **Purpose:** Xhosa localization catalog for Plasma Color KCM, color-scheme editor, preview UIs, and `plasma-apply-colorscheme` CLI.
- **Important symbols/configuration:** `colorssettings.kcfg` keys like `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; many UI strings for color sets, disabled/inactive effects, titlebar accenting, install/delete scheme flows.
- **Dependencies:** KDE i18n (`kde-format`, `msgctxt`), Qt/QML UI (`ui/main.qml`, `AccentColorUI.qml`), `.colors` scheme files, and installer/error paths from `colors.cpp`.
- **Integration role:** Provides user-visible text for selecting/editing/installing schemes and for CLI feedback when applying schemes/accent colors in-session.
- **Risks:** File is very old (revision 2002) vs modern POT (2026); many `msgstr` empty and many `fuzzy` entries, so users likely see English fallback or outdated wording; context-sensitive strings (`msgctxt`) must be preserved to avoid wrong translations.
- **Study notes:** Obsolete entries (`#~`) show feature evolution (old options removed/renamed); useful for tracking UI/API churn in colors workflow.

## FILE: `sources/desktop/plasma-workspace/po/xh/kcm_componentchooser.po`

- **Purpose:** Localization for Default Applications (Component Chooser) KCM.
- **Important symbols/configuration:** Per-component selectors (`componentchooserbrowser`, `...email`, `...terminal`, `...pdfviewer`, etc.), MIME compatibility warnings, “Details / View Details / Configure Manually”.
- **Dependencies:** KDE app-model logic (`applicationmodel.cpp`), QML pages (`ui/main.qml`, `ComponentOverlay.qml`), MIME/app association infrastructure.
- **Integration role:** Text for setting default handlers across categories (Internet, Multimedia, Documents, Utilities, Map) and explaining MIME support gaps.
- **Risks:** Heavy untranslated/fuzzy coverage can confuse default-app setup and MIME override decisions.
- **Study notes:** Structure implies modern UX emphasis on “may not support all file types” rather than just picker lists.

## FILE: `sources/desktop/plasma-workspace/po/xh/kcm_cursortheme.po`

- **Purpose:** Localization for cursor theme KCM and cursor-theme apply CLI.
- **Important symbols/configuration:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), launch feedback settings (`cursorTimeout`, `taskbarTimeout`), install/archive validation and overwrite prompts.
- **Dependencies:** Theme archive handling (`*.tar.gz`, `*.tar.bz2`), QML dialogs for launch feedback, CLI `plasma-apply-cursortheme`.
- **Integration role:** Covers pointer theme selection/install/removal and launch animation preferences in Plasma session.
- **Risks:** Missing/fuzzy strings around restart requirements, installation failures, and invalid archive messages reduce troubleshooting clarity.
- **Study notes:** Explicit messaging shows partial live-apply behavior but still requires session restart for full correctness.

## FILE: `sources/desktop/plasma-workspace/po/xh/kcm_fonts.po`

- **Purpose:** Localization for Fonts KCM (font families + rendering pipeline options).
- **Important symbols/configuration:** `fontssettings.kcfg` (general/fixed/small/toolbar/menu/title fonts), `fontsaasettingsbase.kcfg` (`forceFontDPI`), subpixel/hinting enums in `kxftconfig.cpp`.
- **Dependencies:** Qt/QML UI, fontconfig/Xft concepts, X11-specific DPI forcing.
- **Integration role:** User-facing text for typography selection, anti-aliasing, hinting, subpixel rendering, DPI/scaling guidance.
- **Risks:** New usability warnings (display fonts, too small/large sizes, scaling guidance) are mostly untranslated; can impair safe configuration decisions.
- **Study notes:** Modern copy steers users toward global scaling instead of extreme font-size/DPI tweaks.

## FILE: `sources/desktop/plasma-workspace/po/xh/kcm_icons.po`

- **Purpose:** Localization for Icon Theme KCM.
- **Important symbols/configuration:** `iconssettingsbase.kcfg` `Theme`; install/get-new/open-theme/remove-theme strings and archive error paths in `main.cpp`.
- **Dependencies:** Icon theme archive installation pipeline, QML management UI.
- **Integration role:** Text shown while installing/removing icon themes and handling active/system-theme deletion constraints.
- **Risks:** Untranslated install/error states weaken user confidence during theme import and recovery from partial installs.
- **Study notes:** Legacy advanced icon-effect controls are now mostly obsolete entries, indicating a simplified modern icon KCM scope.

## FILE: `sources/desktop/plasma-workspace/po/xh/kcm_style.po`

- **Purpose:** Localization for Application Style KCM (Qt style + GTK style bridge + icon/toolbar behavior).
- **Important symbols/configuration:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes), GTK theme archive install/preview strings.
- **Dependencies:** Qt style plugins, optional GTK theme integration, QML config popups/pages.
- **Integration role:** Controls visual widget style and icon/text presentation consistency across toolbars/menus and GTK apps.
- **Risks:** Critical failure strings (`Failed to apply selected style`, invalid GTK archive) untranslated; may hide actionable errors.
- **Study notes:** Split config surfaces (“Configure Icons and Toolbars…”, “Configure GNOME/GTK Application Style…”) reflect modularized style management.

## FILE: `sources/desktop/plasma-workspace/po/xh/kfontinst.po`

- **Purpose:** Large localization domain for Plasma font management stack (installer, viewer, printer, KCM, backend/KIO/lib/viewpart).
- **Important symbols/configuration:** Major modules include `KCmFontInst`, `FontList`, `GroupList`, `DuplicatesDialog`, `JobRunner`, `KioFonts`, `FcEngine`; actions for install/delete/move/enable/disable/export/print; Unicode block/script catalogs.
- **Dependencies:** Fontconfig/Freetype stack, backend daemon, auth for system font ops, KIO virtual fonts handling, preview/viewpart components.
- **Integration role:** End-to-end UX and diagnostics for personal/system font lifecycle, grouping, duplicate cleanup, preview, and printing.
- **Risks:** Many operational/error messages untranslated (permissions, backend death, duplicate deletion confirmations) can make destructive operations riskier.
- **Study notes:** This PO is operationally dense; prioritize translation coverage for `JobRunner`/`KioFonts`/confirm dialogs first (highest user-impact paths).

## FILE: `sources/desktop/plasma-workspace/po/xh/klipper.po`

- **Purpose:** Localization for Klipper clipboard manager (history, actions, QR, edit flow, shortcuts).
- **Important symbols/configuration:** `klipper.kcfg` keys for history persistence, selection↔clipboard sync, image/text capture rules, action popup timing, history size, MIME actions; regex-based action/command editor with `%s`/`%0..%9` substitution.
- **Dependencies:** Plasma applet QML (`ClipboardMenu`, delegates, barcode page), action engine, global shortcuts, clipboard/selection behavior from X11/Wayland semantics.
- **Integration role:** Governs user interaction with clipboard history and command-trigger actions from matched content.
- **Risks:** Security/privacy-sensitive strings (history retention, command execution, clearing history) are partly untranslated/fuzzy; misunderstanding can lead to data leakage or unintended command runs.
- **Study notes:** New UX includes starred items, filtered history, QR generation, and richer explanatory tooltips; this is no longer a minimal tray utility.

## FILE: `sources/desktop/plasma-workspace/po/xh/krdb.po`

- **Purpose:** Localization for `krdb` generated-header text written into resource/config output.
- **Important symbols/configuration:** Single active message template in `krdb.cpp` (`# created by KDE Plasma, %1` header).
- **Dependencies:** Plasma runtime generating config/resource files; historically tied to cross-toolkit color propagation.
- **Integration role:** Mostly metadata/comment output rather than interactive UI.
- **Risks:** Minimal functional risk; translation incompleteness here has low user impact.
- **Study notes:** Obsolete block references old guidance about applying colors to non-Qt apps, indicating reduced/changed in-file guidance strategy.

## FILE: `sources/desktop/plasma-workspace/po/xh/ksmserver.po`

- **Purpose:** Localization for Plasma session manager (`ksmserver`) startup/shutdown/restore messages.
- **Important symbols/configuration:** Startup permission checks (`No read/write access`), fatal startup diagnostics, logout cancellation, session resource exhaustion notifications, restore-failure notices; CLI descriptions include restore session, remote connections, locked mode.
- **Dependencies:** XSMP/X11 session management protocol, Plasma startup pipeline, app restore/resource tracking.
- **Integration role:** Communicates critical session lifecycle status/errors during login, logout, and restore.
- **Risks:** Missing translations in failure paths can block non-English troubleshooting during startup failures.
- **Study notes:** New resource-exhaustion messaging suggests guardrails around misbehaving apps consuming session restoration capacity.

