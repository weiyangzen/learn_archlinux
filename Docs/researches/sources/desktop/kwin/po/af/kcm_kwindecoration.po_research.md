# Research: sources/desktop/kwin/po/af/kcm_kwindecoration.po

Source group: `group-010947-57553a59259a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/af/kcm_kwindecoration.po`
- **Purpose:** Afrikaans localization catalog for KWin’s Window Decoration KCM (theme selection, titlebar buttons, border sizes, and `kwin-applywindowdecoration` CLI messages).
- **Important symbols/configuration:** Standard PO header (`Language: af`, `Plural-Forms: nplurals=2; plural=n != 1;`), many `#, fuzzy` entries, many empty `msgstr`, contextual entries (`msgctxt`) for UI specificity, and many obsolete `#~` legacy strings.
- **Dependencies:** GNU gettext/PO tooling, KDE i18n (`kde-format`, `kde-kuit-format`), and source message keys referenced from `declarative-plugin/*.cpp`, `ui/*.qml`, `utils.cpp`, and `kwin-applywindowdecoration.cpp`.
- **Integration role:** Supplies translated UI/runtime strings for the decoration settings module and related helper tool at runtime; keyed by exact `msgid`/context pairs.
- **Risks:** Very old translation revision date (2005) vs POT 2026; high untranslated/fuzzy count likely causes English fallbacks and inconsistent UX. Fuzzy mappings can also produce semantically wrong strings.
- **Study notes:** Prioritize translating non-obsolete active entries first (button names, accessibility/tooltip text, CLI errors). Re-run msgmerge and clear fuzzy flags only after verification.

## `sources/desktop/kwin/po/af/kcm_kwinrules.po`
- **Purpose:** Afrikaans localization for KWin Rules KCM (window matching rules, property enforcement modes, import/export UI, rule editor).
- **Important symbols/configuration:** Rich use of `msgctxt` for disambiguation, plural handling (`msgid_plural`), long explanatory tooltips in KUIT markup, and categorical property names from `rulesmodel.cpp`/`optionsmodel.cpp`.
- **Dependencies:** Gettext + KDE i18n formatting, QML UI catalogs (`ui/*.qml`), C++ model strings (`kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`).
- **Integration role:** Critical for making complex rule semantics understandable in System Settings; directly impacts user ability to configure window behavior safely.
- **Risks:** Stale 2005 translation with many empty/fuzzy entries creates high risk of partial English UI and misunderstanding of destructive/advanced options (`Force`, `Ignore requested geometry`, focus policies).
- **Study notes:** Validate terminology consistency for rule-action verbs (`Apply`, `Force`, `Remember`, `Do not affect`) across all properties; keep tooltip translations precise because they encode behavior contracts.

## `sources/desktop/kwin/po/af/kcmkwm.po`
- **Purpose:** Afrikaans localization for KWin window behavior KCM (focus policy, titlebar/window mouse actions, movement/snap, advanced placement, PiP behavior).
- **Important symbols/configuration:** Strings originate largely from `.ui` forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus `main.cpp` tab titles and `windows.cpp` policy descriptions; many fuzzy entries and mixed old/new terminology.
- **Dependencies:** Qt Designer UI string extraction, KDE i18n catalog loading, KConfig-bound keys (`kcfg_*` identifiers imply settings binding).
- **Integration role:** Drives user-visible wording for core interaction policies (focus/raise/click behavior), so translation quality directly affects desktop usability and expectation matching.
- **Risks:** Outdated translation date vs 2026 POT and many fuzzy strings can mislabel critical input actions (left/middle/right click behaviors), increasing misconfiguration risk.
- **Study notes:** Cross-check action labels for symmetry between active/inactive/titlebar/inner-window contexts; ensure “focus stealing prevention” levels match current upstream wording (`None/Low/Medium/High/Extreme`).

## `sources/desktop/kwin/po/af/kwin.po`
- **Purpose:** Main Afrikaans catalog for KWin core and plugins: compositor/runtime errors, debug console, window operations, helpers (kill dialog), Wayland/X11 backend messages, effects/plugin UIs, shortcuts, and rules schema labels.
- **Important symbols/configuration:** Very large message surface; includes runtime diagnostics, command/action names, UI forms, plugin config labels, and `rulesettings.kcfg`/`rulebooksettingsbase.kcfg` labels. Contains many untranslated modern Wayland/effects strings and many obsolete legacy entries.
- **Dependencies:** KWin core modules, plugin packages/QML/UI files, KDE frameworks i18n and KUIT, gettext key stability across C++/QML/kcfg sources.
- **Integration role:** Primary localization layer for end-user interaction and troubleshooting across the entire window manager stack; broad operational impact.
- **Risks:** Heavy drift (PO revision 2005 vs POT 2026) implies major coverage gaps for modern features (Wayland, screencast, EIS input capture, tiles editor, overview/grid). Missing translations in warnings/errors can hinder support and debugging.
- **Study notes:** Triage by operational criticality: 1) safety/error dialogs (`Not Responding`, output config failures), 2) window actions/shortcuts, 3) Wayland/runtime diagnostics, 4) plugin settings. Keep technical tokens (e.g., `Alt+Tab`, `V120`, `Xwayland`) unchanged where required.

