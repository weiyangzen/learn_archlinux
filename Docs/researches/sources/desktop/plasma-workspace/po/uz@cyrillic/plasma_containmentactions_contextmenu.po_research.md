# Research: sources/desktop/plasma-workspace/po/uz@cyrillic/plasma_containmentactions_contextmenu.po

Source group: `group-013094-f13eb23e9530`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/kcm_colors.po`
- **Purpose:** Uzbek (Cyrillic) localization for Plasma Color KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `Plural-Forms: nplurals=1; plural=0;`; many `msgctxt` keys (`color-kcm-preview`, `color-sets`, tooltip contexts); strings tied to `colorssettings.kcfg` entries like `colorScheme`, `accentColor`, `accentColorFromWallpaper`.
- **Dependencies:** KDE i18n (`kde-format`), KConfigXT (`*.kcfg`), Qt Designer UI (`*.ui`), QML (`ui/main.qml`, `AccentColorUI.qml`), and C++ backends (`colors.cpp`, editor sources, CLI).
- **Integration role:** Supplies all user-visible text for color scheme install/edit/apply flows, preview labels/tooltips, accent-color logic, and error/reporting messages.
- **Risks:** Very old PO revision (2008) vs POT 2026; many empty/fuzzy translations and legacy/obsolete entries, increasing English fallback and inconsistent terminology.
- **Study notes:** Prioritize untranslated install/error/accent strings and CLI output; validate context-heavy short labels (`a`, `i`, `!`, `+`) to avoid semantic drift.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/kcm_componentchooser.po`
- **Purpose:** Localization for Default Applications (component chooser) KCM.
- **Important symbols/config:** Category and field labels in `ui/main.qml` (`Internet`, `Multimedia`, `Documents`, `Utilities`, `Map`), plus detail overlay texts for MIME support mismatch.
- **Dependencies:** QML UI, per-component C++ chooser classes (`componentchooserbrowser.cpp`, `...email.cpp`, etc.), KDE i18n contexts.
- **Integration role:** Drives UX for selecting default handlers (browser, mail, terminal, PDF viewer, etc.) and warning users about incomplete MIME coverage.
- **Risks:** PO revision is from 2006; many new strings are untranslated/fuzzy, especially diagnostics/details, which weakens guidance in default-app conflict cases.
- **Study notes:** Check translation consistency for “default”, “preferred”, and MIME-related warnings; this file is key for first-run/system setup clarity.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/kcm_cursortheme.po`
- **Purpose:** Localization for cursor theme KCM, launch-feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`) and `launchfeedbacksettings.kcfg` timeout labels; runtime notices about restart requirements.
- **Dependencies:** C++ KCM/CLI backends, QML pages (`ui/main.qml`, `LaunchFeedbackDialog.qml`, `Delegate.qml`), XCursor theme handling.
- **Integration role:** Covers theme install/remove/apply flows, size handling, and launch animation settings text.
- **Risks:** Header shows `kcminput` legacy identity and 2005 revision; many new strings unresolved, causing mixed-language settings and ambiguous error handling.
- **Study notes:** Validate wording around “icon theme archive” vs “pointer theme” in error strings to avoid user confusion.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font family roles, anti-aliasing, hinting, subpixel rendering, DPI).
- **Important symbols/config:** `fontsaasettingsbase.kcfg` and `fontssettings.kcfg` entries (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`, `forceFontDPI`); many technical tooltip strings in QML.
- **Dependencies:** `kxftconfig.cpp` rendering/hinting option names, QML UI, KDE i18n with rich-text (`kde-kuit-format`).
- **Integration role:** Delivers advanced typography and scaling guidance, including warnings about display fonts and small/large sizes.
- **Risks:** Outdated translation base (2006) and large set of new technical strings untranslated; high chance of fallback English in critical accessibility/legibility guidance.
- **Study notes:** Prioritize technical tooltip translation quality (AA, hinting, DPI), since mistranslation directly affects user display choices.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/kcm_icons.po`
- **Purpose:** Localization for Icon Theme KCM and theme installation workflow.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`); install/remove/open theme UI actions and progress messages (`Installing … theme…`).
- **Dependencies:** C++ installer logic (`main.cpp`) and QML front-end (`ui/main.qml`), KDE i18n.
- **Integration role:** Text layer for icon-theme lifecycle: import/download/install/delete with permission and active-theme constraints.
- **Risks:** 2006 revision with newer strings added later; some core operation messages remain untranslated/fuzzy, reducing trust in install error states.
- **Study notes:** Verify consistency between archive validation errors and success/progress messages to keep troubleshooting clear.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/kcm_style.po`
- **Purpose:** Localization for Application Style KCM, toolbar/icon label options, and GTK style bridge page.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label settings); QML pages `EffectSettingsPopup.qml`, `GtkStylePage.qml`.
- **Dependencies:** C++ style backend (`kcmstyle.cpp`, `gtkpage.cpp`), QML UI, KDE i18n.
- **Integration role:** Provides text for selecting Qt widget style, icon visibility behavior, toolbar label placement, and GTK theme install/configure flow.
- **Risks:** Legacy translation (2006) vs newer UX terms; potential inconsistency in “style/theme” vocabulary across Qt/GTK contexts.
- **Study notes:** Pay attention to toolbar label mode translations (“Text only”, “Beside icons”, “Below icon”) because these are concise and easily mistranslated.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/kfontinst.po`
- **Purpose:** Localization for font management suite: installer, viewer, printer, KCM, grouping, duplicate detection, and KIO font backend messages.
- **Important symbols/config:** Extensive action/status/error vocabulary across `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`; includes Unicode block/script names and font metadata categories.
- **Dependencies:** KDE fontinst stack (KCM + KIO worker + helper apps), Fontconfig-related internals, i18n contexts and plural handling.
- **Integration role:** Core text surface for font lifecycle operations (install/move/enable/disable/delete/export/print) and low-level backend failures/auth flows.
- **Risks:** Huge file with mixed old/new content; many strings still fuzzy/untranslated. High regression risk in destructive actions (delete/move) if prompts are unclear.
- **Study notes:** Audit confirmation dialogs and backend error mappings first; these are highest impact for data safety and supportability.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/kio_applications.po`
- **Purpose:** Localization for KIO `applications:/` virtual directory labels.
- **Important symbols/config:** Minimal strings: root labels (`Applications`, `Programs`) and error (`Unknown application folder`).
- **Dependencies:** `kio_applications.cpp` KIO worker translation hooks.
- **Integration role:** Affects how app-browser virtual paths are labeled in KDE file dialogs/managers.
- **Risks:** Small scope but old revision; untranslated/fuzzy error text can hurt diagnosability.
- **Study notes:** Low complexity; verify terminology alignment with other KIO modules.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager, including config dialogs, action system, QML popup UI, and history model.
- **Important symbols/config:** `klipper.kcfg` options for history retention, clipboard/selection sync, image handling, action popup timing, and action behavior; many command/action editor labels.
- **Dependencies:** C++ backend/dialogs (`configdialog.cpp`, `editactiondialog.cpp`, `historymodel.cpp`, `klipper.cpp`) and QML UI (`ClipboardMenu.qml`, `EditPage.qml`, `BarcodePage.qml`).
- **Integration role:** Governs user understanding of clipboard semantics, automation actions (regex + commands), and privacy-sensitive history controls.
- **Risks:** Old translation snapshot (2006) with large modern feature delta (QR code, starred items, richer actions); potential misunderstandings in destructive operations (clear history/remove starred).
- **Study notes:** Validate security/privacy wording and regex/command placeholder explanations (`%s`, `%0..%9`) for correctness.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/ksmserver.po`
- **Purpose:** Localization for Plasma session manager messages (startup checks, logout/session state, session restore/resource exhaustion notifications).
- **Important symbols/config:** Startup access errors in `main.cpp`; runtime notifications in `server.cpp`; logout status/cancel messages in `logout.cpp`.
- **Dependencies:** `ksmserver` C++ backend, KDE notification/i18n layers, session management protocol messaging.
- **Integration role:** User-facing diagnostics for session startup failure, restoration issues, and logout lifecycle.
- **Risks:** Many newer status/notification strings untranslated; these are critical-path messages when Plasma fails to start or restore properly.
- **Study notes:** Prioritize actionable error text quality (permissions, broken app restore, resource exhaustion), since users see these during incident scenarios.

### `sources/desktop/plasma-workspace/po/uz@cyrillic/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for Plasma desktop containment context-menu actions plugin.
- **Important symbols/config:** Action labels from `menu.cpp` (`Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, `Display Configuration`, plugin config entries, separators).
- **Dependencies:** Plasma containment-actions plugin backend and KDE i18n contexts (`plasma_containmentactions_contextmenu`).
- **Integration role:** Defines right-click desktop contextual action names and plugin-config UI text.
- **Risks:** Old revision with sparse translated modern strings; visible mixed-language entries likely in common desktop workflow.
- **Study notes:** This file is small and high-visibility; quick translation completion gives immediate UX improvement.

