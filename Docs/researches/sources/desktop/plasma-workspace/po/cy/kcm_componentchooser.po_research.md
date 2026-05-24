# Research: sources/desktop/plasma-workspace/po/cy/kcm_componentchooser.po

Source group: `group-012747-bdcb7c1218fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/cy/kcm_colors.po`
- **Purpose:** Welsh localization for Plasma Color Scheme KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`); many UI strings from `ui/main.qml`, `AccentColorUI.qml`, editor dialogs, install/import flows.
- **Dependencies:** KDE i18n (`kde-format`, `msgctxt`), Qt/QML UI, KConfigXT-backed settings, filesystem/network paths for scheme install/download.
- **Integration role:** User-visible text for choosing/filtering/installing/removing schemes, accent-source selection, and editor preview labels/tooltips.
- **Risks:** Very old `PO-Revision-Date` (2004) vs POT 2026; many `fuzzy`/empty `msgstr` entries imply English fallback and mixed-language UX.
- **Study notes:** Validate placeholder integrity (`%1`), plural/context strings, and terminology consistency across KCM/editor/CLI.

### `sources/desktop/plasma-workspace/po/cy/kcm_componentchooser.po`
- **Purpose:** Welsh localization for default app/component chooser (browser, mail, terminal, media, map, etc.).
- **Important symbols/config:** Component selectors in `components/componentchooser*.cpp`; MIME-association warning/details workflow in `ui/ComponentOverlay.qml`.
- **Dependencies:** KDE/Qt QML KCM, MIME database and app-association logic.
- **Integration role:** Drives labels/warnings when picked apps do not fully advertise required MIME support; supports manual override actions.
- **Risks:** Significant untranslated/fuzzy modern strings; old legacy/obsolete translations may not match current feature set.
- **Study notes:** Re-check category names and MIME warning phrasing for clarity and safety (avoid users choosing non-capable defaults blindly).

### `sources/desktop/plasma-workspace/po/cy/kcm_cursortheme.po`
- **Purpose:** Welsh localization for pointer theme management and launch feedback UI.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeouts, install/download/overwrite flow strings, CLI `plasma-apply-cursortheme`.
- **Dependencies:** Theme archive handling (`icons` folder), Plasma session behavior, QML pages (`LaunchFeedbackDialog.qml`).
- **Integration role:** Covers selecting/applying pointer themes, size handling, and launch animation options.
- **Risks:** Terminology drift (“icon theme archive” text in cursor context), many fuzzy/untranslated entries, restart-required messaging must remain accurate.
- **Study notes:** Verify archive-type wording and consistency between KCM and CLI outputs.

### `sources/desktop/plasma-workspace/po/cy/kcm_fonts.po`
- **Purpose:** Welsh localization for system font configuration KCM.
- **Important symbols/config:** `fontssettings.kcfg` font roles (general/fixed/small/toolbar/menu/title), `fontsaasettingsbase.kcfg` force DPI, subpixel/hinting enum labels from `kxftconfig.cpp`.
- **Dependencies:** Fontconfig/Xft concepts (hinting, subpixel), Qt/QML configuration UI.
- **Integration role:** User guidance for anti-aliasing, scaling vs font size, and DPI behavior (especially X11 caveats).
- **Risks:** Old translation base; technical tooltip strings are long/complex and currently mostly untranslated, increasing misconfiguration risk.
- **Study notes:** Prioritize accurate translation of rendering warnings and scaling guidance.

### `sources/desktop/plasma-workspace/po/cy/kcm_icons.po`
- **Purpose:** Welsh localization for icon theme KCM.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), install/download/open/remove theme strings in `main.cpp` and `ui/main.qml`.
- **Dependencies:** Theme archive extraction, user/system theme permissions.
- **Integration role:** Supports icon theme lifecycle: import, fetch online, delete constraints (active/system themes).
- **Risks:** Mixed old and new wording; fuzzy/empty entries leave inconsistent UX during installation/error states.
- **Study notes:** Check progress text consistency (`Installing …`) and permission-related tooltips.

### `sources/desktop/plasma-workspace/po/cy/kcm_style.po`
- **Purpose:** Welsh localization for application widget style KCM and GTK style bridge.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icon/menu toggles, toolbar label modes), GTK page strings (`GtkStylePage.qml`), style config error/apply failure texts.
- **Dependencies:** Qt widget styles, GTK theme archive support, QML settings popups.
- **Integration role:** Controls cross-toolkit appearance (Qt style + optional GTK theme selection).
- **Risks:** Translation lag for newer GNOME/GTK integration strings; wrong wording can confuse scope (Qt vs GTK vs Plasma).
- **Study notes:** Confirm toolbar label option semantics (`None`, `Text only`, `Beside icons`, `Below icon`) are translated distinctly.

### `sources/desktop/plasma-workspace/po/cy/kfontinst.po`
- **Purpose:** Welsh localization for full font-management stack (installer, viewer, printer, KCM, backend/KIO helpers).
- **Important symbols/config:** Major classes referenced: `KCmFontInst`, `FontList`, `GroupList`, `JobRunner`, `KioFonts`, `FcEngine`; workflows for install/move/enable/disable/delete/export/duplicates/printing; Unicode block/script display labels.
- **Dependencies:** Fontconfig/Freetype-style metadata, KIO backend/daemon, filesystem permissions (personal/system), Qt dialogs and preview components.
- **Integration role:** End-user and admin-facing font operations plus diagnostic/error reporting and Unicode preview tooling.
- **Risks:** Very large surface area with many empty/fuzzy strings; placeholder/plural mistakes here can break critical confirmations and backend error clarity.
- **Study notes:** High-priority QA target: destructive-action prompts, permission/authentication errors, and status progress text.

### `sources/desktop/plasma-workspace/po/cy/kio_applications.po`
- **Purpose:** Welsh localization for `applications:/` KIO virtual directory labels.
- **Important symbols/config:** Minimal strings: “Applications”, “Programs”, unknown folder error.
- **Dependencies:** KIO slave/module for app menu hierarchy.
- **Integration role:** Affects naming/error text when browsing app entries via KIO.
- **Risks:** Small file but stale revision; untranslated “Unknown application folder” can surface in file managers.
- **Study notes:** Low effort/high completeness candidate.

### `sources/desktop/plasma-workspace/po/cy/klipper.po`
- **Purpose:** Welsh localization for Klipper clipboard manager (history, actions, regex-command automation, QML popup UI).
- **Important symbols/config:** `klipper.kcfg` keys (history size, sync selection/clipboard, ignore images, action popup timing, etc.); action/command editors (`editactiondialog`, `editcommanddialog`); QML pages for history, QR code, edit flow.
- **Dependencies:** Clipboard/selection semantics (X11/Wayland behavior), regex matching, command execution pipeline, QML frontend.
- **Integration role:** Governs key interaction text for clipboard safety, automation actions, and history management.
- **Risks:** Heavy technical/tool-tip content is largely untranslated; incorrect translation around destructive actions/history clearing or command output modes is high impact.
- **Study notes:** Validate shortcut/tooltips and `%1`/plural units (`seconds`, entries) carefully.

### `sources/desktop/plasma-workspace/po/cy/krdb.po`
- **Purpose:** Welsh localization for `krdb` generated-header text written into resource/config outputs.
- **Important symbols/config:** Template comment “created by KDE Plasma, %1”.
- **Dependencies:** Plasma runtime writing config headers (historically related to color export behavior).
- **Integration role:** Mostly metadata/comment output, not core interactive UI.
- **Risks:** Low functional risk; mostly completeness/consistency with Plasma naming.
- **Study notes:** Ensure `%1` placeholder preserved.

### `sources/desktop/plasma-workspace/po/cy/ksmserver.po`
- **Purpose:** Welsh localization for Plasma session manager (`ksmserver`) startup/logout/session-resource messages.
- **Important symbols/config:** Startup permission errors, restore/session status, XSMP description, resource exhaustion notifications (`server.cpp`), restore-failure warning for broken apps.
- **Dependencies:** X11 session protocol (XSMP), Plasma startup path, app session restoration tracking.
- **Integration role:** User-facing diagnostics during session startup/shutdown and restoration failures.
- **Risks:** Critical-path messaging is mostly untranslated; weak localization here harms troubleshooting when Plasma cannot start or restore.
- **Study notes:** Prioritize translation of fatal startup and resource-exhaustion notifications first.

