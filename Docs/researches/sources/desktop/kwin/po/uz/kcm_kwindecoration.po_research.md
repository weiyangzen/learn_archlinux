# Research: sources/desktop/kwin/po/uz/kcm_kwindecoration.po

Source group: `group-011218-cce005185d1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [kcm_kwindecoration.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/uz/kcm_kwindecoration.po)
- **Purpose:** Uzbek localization catalog for KWin Window Decoration KCM (theme selection, titlebar buttons, border size, and `kwin-applywindowdecoration` CLI/help text).
- **Important symbols/config:** Standard PO header fields, `Language: uz`, `Plural-Forms: nplurals=1; plural=0;`, many `#, fuzzy` entries, and numerous empty `msgstr ""` (untranslated).
- **Dependencies:** Extracted strings come from C++ (`kcm.cpp`, `utils.cpp`, `kwin-applywindowdecoration.cpp`), QML UI (`ui/*.qml`), and plugin model code (`declarative-plugin/buttonsmodel.cpp`); runtime depends on KDE i18n loading this catalog.
- **Integration role:** Supplies user-facing text for decoration settings UI and related helper tool output; missing entries will fall back to source language (English).
- **Risks:** Very old translation revision date vs 2026 POT date implies staleness; fuzzy/outdated terminology can cause inconsistent UX; help/error text accuracy matters because it affects CLI guidance.
- **Study notes:** Legacy `#~` blocks show historical UI/actions and can help migration audits, but they are inactive; prioritize resolving fuzzy + empty current entries first.

## [kcm_kwinrules.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/uz/kcm_kwinrules.po)
- **Purpose:** Uzbek localization for KWin Rules KCM (window matching criteria, rule application modes, property editors, import/export flows).
- **Important symbols/config:** Rich use of contexts (`msgctxt`) for disambiguation, plural message (`%1 selected`), many untranslated strings in rules model/tooltips, and `Plural-Forms` fixed to single plural form for Uzbek.
- **Dependencies:** Strings sourced from `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, plus QML editor UIs (`ui/RulesEditor.qml`, `ui/main.qml`, etc.); tied to rule schema semantics in KWin.
- **Integration role:** Critical for advanced per-window behavior configuration; directly maps to KWin rule concepts (match type, force/apply/remember, geometry/focus/stacking/capture flags).
- **Risks:** Incomplete localization on high-complexity tooltips can reduce operator correctness (users may misconfigure rules); mistranslation of enforcement modes (`Force`, `Apply initially`, `Do not affect`) can cause behavior surprises.
- **Study notes:** This file is a good semantic map of KWin rule capabilities; useful for understanding rulebook surface area even without reading C++ implementation.

## [kcmkwm.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/uz/kcmkwm.po)
- **Purpose:** Uzbek localization for KWin window behavior options KCM (focus policy, titlebar/window actions, movement/snap zones, advanced virtual desktop behavior, picture-in-picture settings).
- **Important symbols/config:** UI-heavy catalog with many strings from `.ui` forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), mixed translated/fuzzy/new untranslated text.
- **Dependencies:** Qt Designer UI forms + KConfigXT keys (`kcfg_*`) exposed by KCM backend; explanatory text from `windows.cpp` for focus policy descriptions.
- **Integration role:** Localizes foundational desktop interaction settings; impacts discoverability of mouse/keyboard behavior customization.
- **Risks:** Outdated translation can misstate nuanced behavior differences (e.g., focus policies, focus stealing prevention levels); inconsistencies across tabs may lead to incorrect user mental model.
- **Study notes:** Presence of both older and newer terminology indicates long-lived module evolution; compare fuzzy entries around activation/raise/pass-click for semantic drift.

## [kwin.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/uz/kwin.po)
- **Purpose:** Main Uzbek localization domain for KWin runtime and plugins, covering compositor/backend errors, debug console, user actions, shortcuts, effects, Wayland/X11 messaging, and rule schema labels.
- **Important symbols/config:** Very large cross-component catalog with many modern strings untranslated; includes runtime-critical diagnostics (`outputmanagement_v2`, `iccprofile`, `screencast`, `xwayland`, helper dialogs) and command/action names.
- **Dependencies:** Wide source footprint across core (`main_wayland.cpp`, `workspace.cpp`, `useractions.cpp`), plugins (`overview`, `windowview`, `zoom`, etc.), helper utilities, UI `.ui/.qml`, and `.kcfg` schema labels.
- **Integration role:** Central localization layer for both end-user workflows and support/debug flows; also defines text seen in shortcuts/actions and rule settings metadata.
- **Risks:** Stale/incomplete localization in operational warnings/errors can hinder troubleshooting; untranslated security/permission prompts (e.g., remote input control) can affect user decisions; shortcut/action naming inconsistency can impact accessibility and documentation alignment.
- **Study notes:** This file is effectively a high-level index of KWin features present in the branch; use it to identify newly added subsystems (Wayland output mgmt, EIS remote control, tiles editor, screencast) and prioritize localization by risk (errors/prompts first, cosmetic labels later).

