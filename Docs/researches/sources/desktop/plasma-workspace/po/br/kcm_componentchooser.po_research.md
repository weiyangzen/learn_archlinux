# Research: sources/desktop/plasma-workspace/po/br/kcm_componentchooser.po

Source group: `group-012720-8b470ef2e503`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/br/kcm_colors.po`

- **Purpose:** Breton localization catalog for Plasma’s Colors KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:**  
  - Header: `Project-Id-Version: kcmcolors`, `Plural-Forms: nplurals=2; plural=(n > 1);`.  
  - KConfig-facing strings from `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent options).  
  - UI/preview contexts: `color-kcm-preview`, `color-kcm-set-preview`.  
  - CLI/help and error messages for applying/listing schemes and accent colors.
- **Dependencies visible from refs:** `colors.cpp`, `editor/*`, QML (`ui/main.qml`, `ui/AccentColorUI.qml`), CLI tool source (`plasma-apply-colorscheme.cpp`), and `.kcfg` settings.
- **Integration role:** User-facing text for color scheme install/edit/apply flows across KCM UI, editor dialogs, and command-line tooling.
- **Risks:** Large untranslated/fuzzy surface; very old `PO-Revision-Date` vs recent `POT-Creation-Date`; high chance of mixed-language UX and potential placeholder/context mistakes.
- **Study notes:** Prioritize fuzzy entries touching errors, destructive actions (delete/remove), and accent-color modes; verify `%1` substitutions and context-specific short labels (`link`, `visited`, symbols like `+`, `!`, `=`).

---

## FILE: `sources/desktop/plasma-workspace/po/br/kcm_componentchooser.po`

- **Purpose:** Breton localization for default application/component chooser KCM (browser, mail, calendar, media apps, file manager, terminal, map, etc.).
- **Important symbols/config:**  
  - Component selectors (`Select default ...`).  
  - Overlay diagnostics for MIME support mismatches (`Open All in %1`, force-open actions).  
  - Categorized labels in QML (`Internet`, `Multimedia`, `Documents`, `Utilities`, `Map`).
- **Dependencies visible from refs:** `components/componentchooser*.cpp`, `applicationmodel.cpp`, `ui/main.qml`, `ui/ComponentOverlay.qml`.
- **Integration role:** Text layer for assigning default handlers and showing capability warnings/details for associated MIME types.
- **Risks:** Many new strings appear untranslated/fuzzy; mismatch warnings are nuanced and need precise phrasing to avoid user confusion.
- **Study notes:** Validate MIME-related `%1/%2` placeholders and imperative buttons (“Open All”, “Force All”) for clarity and safety implications.

---

## FILE: `sources/desktop/plasma-workspace/po/br/kcm_cursortheme.po`

- **Purpose:** Breton localization for cursor theme management KCM, launch-feedback dialog, and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:**  
  - Settings labels from `cursorthemesettings.kcfg` and `launchfeedbacksettings.kcfg` (theme name, size, timeout).  
  - Restart-required notifications for theme application.  
  - CLI messages for list/apply/size fallback behavior.
- **Dependencies visible from refs:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, QML (`ui/main.qml`, `ui/Delegate.qml`, `ui/LaunchFeedbackDialog.qml`), `xcursor/xcursortheme.cpp`.
- **Integration role:** End-user text for installing/removing pointer themes, choosing sizes, and configuring launch animations.
- **Risks:** Old translation baseline with many newer strings empty; restart warnings are critical and must stay explicit; deletion tooltips need accurate constraint wording (active/system-installed).
- **Study notes:** Review plural handling for seconds and size listings; confirm terminology consistency between “cursor/pointer/theme” across UI and CLI.

---

## FILE: `sources/desktop/plasma-workspace/po/br/kcm_fonts.po`

- **Purpose:** Breton localization for Fonts KCM (font families, anti-aliasing, hinting, sub-pixel rendering, DPI, global scale guidance).
- **Important symbols/config:**  
  - KConfig labels from `fontssettings.kcfg` and `fontsaasettingsbase.kcfg`.  
  - Rendering option enums from `kxftconfig.cpp` (`Vendor default`, `RGB/BGR`, hinting levels).  
  - UX guidance/warnings in `ui/main.qml` (display fonts, min size reset, DPI caveats).
- **Dependencies visible from refs:** `kxftconfig.cpp`, QML UI (`ui/main.qml`, `ui/FontWidget.qml`), `.kcfg` definitions.
- **Integration role:** Localization for typography/rendering controls that affect platform-wide visual readability.
- **Risks:** Technical tooltip text is dense; mistranslation can cause misconfiguration. Some warnings are safety/quality critical (tiny/huge fonts, DPI conflicts).
- **Study notes:** Verify unit strings (`pt`, `%`) and semantic distinctions (`Enable` vs explanatory tooltip text); ensure “Display” font warning remains clear.

---

## FILE: `sources/desktop/plasma-workspace/po/br/kcm_icons.po`

- **Purpose:** Breton localization for icon theme KCM, including theme installation/removal and archive import workflow.
- **Important symbols/config:**  
  - KConfig label `iconssettingsbase.kcfg: Theme`.  
  - Install pipeline/error strings in `main.cpp` (temp file, download, archive validity, partial success).  
  - QML actions (`Install from File…`, `Get New…`, deletion constraints).
- **Dependencies visible from refs:** `main.cpp`, `ui/main.qml`, `.kcfg`.
- **Integration role:** Textual UX for managing icon themes and communicating installation outcomes.
- **Risks:** Error-path strings need complete translation; partial-install warning is important and easy to under-translate.
- **Study notes:** Check consistency between “theme” vs “icon theme” in buttons/tooltips; verify ellipsis style and file filter strings.

---

## FILE: `sources/desktop/plasma-workspace/po/br/kcm_style.po`

- **Purpose:** Breton localization for application style KCM (Qt widget style), toolbar/icon label behavior, and GTK theme integration.
- **Important symbols/config:**  
  - `stylesettings.kcfg` keys (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes).  
  - Error strings for style config loading/apply failure (`kcmstyle.cpp`).  
  - GTK page actions (preview/install/get new/import archive).
- **Dependencies visible from refs:** `kcmstyle.cpp`, `gtkpage.cpp`, `styleconfdialog.cpp`, QML (`ui/main.qml`, `ui/GtkStylePage.qml`, `ui/EffectSettingsPopup.qml`), `stylepreview.ui`.
- **Integration role:** Bridges style configuration across Qt/KDE UI and GNOME/GTK app appearance settings.
- **Risks:** Cross-toolkit terminology must be precise; untranslated failure messages reduce debuggability when style apply fails.
- **Study notes:** Validate option labels for toolbar text placement (`None`, `Text only`, `Beside icons`, `Below icon`) and GTK archive format wording.

---

## FILE: `sources/desktop/plasma-workspace/po/br/kfontinst.po`

- **Purpose:** Breton localization for KDE Font Management stack: installer, viewer, printer, duplicates scanner, group management, backend/KIO error reporting.
- **Important symbols/config:**  
  - Multi-component strings across `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`.  
  - Action verbs/statuses (`Installing`, `Moving`, `Enabling`, `Disabling`, `Canceling…`).  
  - Rich technical vocab: font metadata, Unicode block/script names, backend/auth errors, group operations.
- **Dependencies visible from refs:** KCM UI logic, KIO worker, fontconfig/Fc engine integration, viewer part (preview/select actions), daemon/backend interaction.
- **Integration role:** Primary localization for end-to-end font lifecycle (discover/install/manage/preview/print/remove) and low-level failure surfaces.
- **Risks:** Very large catalog with many placeholders/plurals and HTML/KUIT markup; translation drift can break clarity in destructive ops (delete/move/enable/disable) and backend diagnostics.
- **Study notes:** High-priority QA on plural forms and confirmation dialogs; verify markup integrity (`<p>`, `<i>`, `<b>`) and technical terms (weight/slant/width categories, Unicode labels).

---

## FILE: `sources/desktop/plasma-workspace/po/br/kio_applications.po`

- **Purpose:** Breton localization for KIO “applications:/” virtual directory naming and error text.
- **Important symbols/config:** Core labels `Applications`, `Programs`, and error `Unknown application folder`.
- **Dependencies visible from refs:** `kio_applications.cpp`.
- **Integration role:** Provides display names/errors for browsing application entries via KIO.
- **Risks:** Small file but high visibility in file dialogs and virtual paths; untranslated error degrades UX quickly.
- **Study notes:** Keep terms consistent with other Breton catalogs for app/program naming.

---

## FILE: `sources/desktop/plasma-workspace/po/br/klipper.po`

- **Purpose:** Breton localization for Klipper clipboard manager: history, actions, popup behavior, edit/QR workflows, and shortcuts/configuration.
- **Important symbols/config:**  
  - Config labels and behavior text in `klipper.kcfg` (history size, sync selection/clipboard, ignore images, action timeout).  
  - UI/QML strings for menu/filter/edit/QR actions.  
  - Action engine dialogs (`editactiondialog.cpp`, `editcommanddialog.cpp`) with regex and command substitution semantics (`%s`, `%0..%9`).
- **Dependencies visible from refs:** core (`klipper.cpp`, `historymodel.cpp`, `urlgrabber.cpp`, `configdialog.cpp`) and declarative QML (`ClipboardMenu`, delegates, barcode/edit pages).
- **Integration role:** User-facing localization for both everyday clipboard interactions and advanced rule-based command execution.
- **Risks:** Security/usability sensitivity: command/action wording must be unambiguous; many new strings vs very old translation baseline increase mixed-language probability.
- **Study notes:** Validate technical help text (selection vs clipboard distinction), confirmation prompts for clear/delete, and shortcut placeholders.

---

## FILE: `sources/desktop/plasma-workspace/po/br/ksmserver.po`

- **Purpose:** Breton localization for Plasma session manager (startup checks, logout/session status, resource exhaustion notifications).
- **Important symbols/config:**  
  - Startup permission failures (`No write/read access to '%1'`).  
  - Session lifecycle strings (`Session is exiting`, logout canceled).  
  - Resource exhaustion diagnostics in `server.cpp` with executable lists and restoration failures.
- **Dependencies visible from refs:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Integration role:** Critical messaging for session start/restore/terminate reliability and system-level troubleshooting.
- **Risks:** Failure and recovery messages are operationally important; unclear translation may hinder incident diagnosis.
- **Study notes:** Prioritize `%1` list/application placeholders and notification tone; ensure broken-app restoration warning remains explicit and actionable.

