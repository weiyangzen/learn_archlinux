# Research: sources/desktop/kwin/po/uz@cyrillic/kcm_kwindecoration.po

Source group: `group-011219-f929786cbf81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/uz@cyrillic/kcm_kwindecoration.po`
- **Purpose:** Uzbek Cyrillic localization catalog for the KWin Window Decoration KCM (theme selection, titlebar buttons, border size, apply tool messaging).
- **Important symbols/config:** Standard PO header (`Language: uz@cyrillic`, `Plural-Forms: nplurals=1; plural=0;`), many `msgctxt` entries, `#, fuzzy` flags, and many empty `msgstr` values for newer strings.
- **Dependencies:** Extracted from C++/QML sources like `declarative-plugin/buttonsmodel.cpp`, `ui/*.qml`, `kwin-applywindowdecoration.cpp`, `utils.cpp`; consumed by KDE i18n runtime (KI18n/Gettext pipeline).
- **Integration role:** Drives text shown in the Decoration settings UI and CLI helper output; affects user-visible controls for titlebar actions, borders, and theme discovery/application.
- **Risks:** PO revision is from 2005 while POT is 2026, so coverage is stale; fuzzy/empty translations can cause mixed-language UI and potentially misleading action text.
- **Study notes:** Prioritize untranslated security/privacy-adjacent strings (e.g., screenshot-hiding button), CLI status/error strings, and all fuzzy entries that changed semantic meaning.

## `sources/desktop/kwin/po/uz@cyrillic/kcm_kwinrules.po`
- **Purpose:** Localization for KWin Rules KCM (matching windows and forcing/applying per-window behavior).
- **Important symbols/config:** Dense rule taxonomy appears via `rulesmodel.cpp` and `optionsmodel.cpp` strings (match modes, apply modes, geometry/focus/stacking properties); pluralized selection strings in QML; many `msgctxt` tooltips.
- **Dependencies:** References C++ model code (`kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`) plus QML editor screens (`ui/RulesEditor.qml`, `ui/main.qml`, etc.).
- **Integration role:** Provides operator-facing language for rule authoring/import/export; directly affects correctness of user interpretation of powerful window-policy controls.
- **Risks:** Large untranslated surface and fuzzy legacy mappings increase risk of misconfiguring rules (especially “Force”, “Do not affect”, focus-stealing/protection semantics).
- **Study notes:** Validate high-impact explanatory tooltips first, then match/apply mode labels, then import/export/editor workflow text.

## `sources/desktop/kwin/po/uz@cyrillic/kcmkwm.po`
- **Purpose:** Localization for KWin window behavior/options KCM (focus policy, titlebar/window actions, movement/snap zones, advanced desktop behavior, PiP settings).
- **Important symbols/config:** UI-heavy catalog tied to `.ui` forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) and tab names in `main.cpp`; contains many action enumerations and behavior descriptions.
- **Dependencies:** Qt Designer UI forms + KConfig-bound keys (`kcfg_*` widgets); consumed by KCM UI at runtime.
- **Integration role:** Labels and explains low-level interaction policies (click/raise/focus, modifier+mouse behaviors), so translation quality directly impacts desktop interaction tuning.
- **Risks:** PO revision (2008) is far behind POT (2026); fuzzy or outdated wording in input-action semantics can cause accidental behavior changes by users.
- **Study notes:** Audit action verbs consistency (`activate/raise/lower/move/resize`), focus policy descriptions, and newly added multiscreen/PiP settings for completeness.

## `sources/desktop/kwin/po/uz@cyrillic/kwin.po`
- **Purpose:** Main KWin runtime localization catalog, covering compositor/backend messages, debug console, helpers/dialogs, plugins/effects, window actions, desktop/screen switching, and rule schema labels.
- **Important symbols/config:** Very broad source coverage (`backends/*`, `debug_console.*`, `helpers/*`, `plugins/*`, `useractions.cpp`, `virtualdesktops.cpp`, `rulesettings.kcfg`); many `msgctxt` disambiguations; many untranslated modern Wayland/plugin strings.
- **Dependencies:** KWin core, Wayland/X11 backends, effect plugins, KRunner integration, and KConfig schemas; localization consumed throughout runtime UI and notifications.
- **Integration role:** Central language layer for both UX and diagnostics; affects end-user menus, warnings, recovery prompts, and developer/support-facing debug outputs.
- **Risks:** PO revision (2006) vs POT (2026) implies major drift; untranslated crash/error/help text reduces operability and support quality; fuzzy old terms may mismatch modern concepts (Wayland, EIS, adaptive sync, screencast).
- **Study notes:** Triage by impact: 1) safety/termination dialogs, 2) window action/menu entries, 3) backend error diagnostics, 4) plugin configuration labels, 5) debug console terminology.

