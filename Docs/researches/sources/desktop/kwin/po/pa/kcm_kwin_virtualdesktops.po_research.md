# Research: sources/desktop/kwin/po/pa/kcm_kwin_virtualdesktops.po

Source group: `group-011104-198ea0fbea24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/pa/kcm_kwin_effects.po`
- **Purpose:** Punjabi localization for the KWin Desktop Effects KCM UI.
- **Important symbols/configuration:** PO header metadata (`Language: pa`, plural rule `nplurals=2; plural=n != 1;`), strings tied to `ui/Effect.qml` and `ui/main.qml` (configure action, “Get New…”, filter toggles).
- **Dependencies:** KDE i18n pipeline (`kde-format`), KWin effects KCM QML files, Lokalize-generated PO workflow.
- **Integration role:** Supplies runtime translations for effects management UI labels/tooltips.
- **Risks:** Some obsolete entries (`#~`) indicate UI churn; possible terminology inconsistency (“ਲਸੰਸ” typo-like rendering) and untranslated modern strings may appear in English if missing.
- **Study notes:** Compare against current POT and check whether removed strings map to renamed controls vs deleted features.

### FILE: `sources/desktop/kwin/po/pa/kcm_kwin_scripts.po`
- **Purpose:** Punjabi translations for KWin Scripts KCM (install/import/delete script UI and errors).
- **Important symbols/configuration:** `module.cpp` messages for import/uninstall status, file filter `KWin Script (*.kwinscript)`, QML actions (“Install from File…”, “Get New…”).
- **Dependencies:** KCM backend in `module.cpp`, QML frontend, KDE translation extraction.
- **Integration role:** Localizes script lifecycle feedback (success/failure) in settings UI.
- **Risks:** Multiple empty `msgstr` entries for error paths; one `fuzzy` marker on file filter text; errors may fall back to English.
- **Study notes:** Prioritize filling untranslated operational/error strings first (high user-impact for troubleshooting).

### FILE: `sources/desktop/kwin/po/pa/kcm_kwin_virtualdesktops.po`
- **Purpose:** Punjabi localization for Virtual Desktops KCM, including layout, naming, switching options.
- **Important symbols/configuration:** Pluralized “Desktop %1”, compositor error messages (`desktopsmodel.cpp`), many QML controls (`Rows`, add/remove/rename, wraparound, per-screen behavior, animation/OSD toggles).
- **Dependencies:** `desktopsmodel.cpp` backend + `ui/main.qml`; compositor communication paths.
- **Integration role:** Enables localized desktop-management workflow and warnings about external changes.
- **Risks:** Several empty/fuzzy translations in newer options (rename workflow, per-screen switching, animation/OSD text), increasing mixed-language UI risk.
- **Study notes:** Review recently added Wayland-era options first; they likely postdate last PO revision.

### FILE: `sources/desktop/kwin/po/pa/kcm_kwindecoration.po`
- **Purpose:** Punjabi translations for Window Decoration KCM and related CLI helper messages.
- **Important symbols/configuration:** Button role names (`buttonsmodel.cpp`), border-size labels (`utils.cpp`), titlebar configuration QML, and `kwin-applywindowdecoration.cpp` command-line/status texts.
- **Dependencies:** Decoration KCM QML/C++ backend, Aurorae/theme resolution logic, KDE i18n context markers (`msgctxt`).
- **Integration role:** Localizes theme selection, titlebar button configuration, and apply-tool diagnostics.
- **Risks:** Many newly added operational strings are untranslated (path resolution, apply failures, “hide from screenshots” feature); one message says “pointer theme” in decoration tool context (possible source-string bug worth upstream check).
- **Study notes:** Verify consistency of “window menu”/button naming and audit untranslated security/privacy-related controls.

### FILE: `sources/desktop/kwin/po/pa/kcm_kwinrules.po`
- **Purpose:** Punjabi localization for the Window Rules KCM (matching rules, property policies, import/export).
- **Important symbols/configuration:** Rich rule policy vocabulary in `optionsmodel.cpp` (“Apply initially”, “Force temporarily”, etc.), extensive rule-property taxonomy in `rulesmodel.cpp`, QML editor/import-export UI strings.
- **Dependencies:** `kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`, QML editor components (`RulesEditor.qml`, `ValueEditor.qml`), KWin rule serialization (`*.kwinrule`).
- **Integration role:** Critical localization layer for advanced per-window behavior tuning and warnings/tooltips.
- **Risks:** Numerous empty/fuzzy entries in explanatory tooltips and new properties (adaptive sync, tearing, screenshot hiding, unmanaged-window diagnostics), creating comprehension gaps for advanced settings.
- **Study notes:** High-priority file for translation completeness because ambiguity here can cause misconfiguration.

### FILE: `sources/desktop/kwin/po/pa/kcm_kwintabbox.po`
- **Purpose:** Punjabi translations for Task Switcher (Alt+Tab/tabbox) KCM and layout preview tool.
- **Important symbols/configuration:** `layoutpreview.cpp` CLI/help text, main config UI sections (`Content`, filters, shortcuts, visualization, delay/show-screen options), shortcut action names in `shortcutsettings.cpp`.
- **Dependencies:** Qt `.ui` forms, tabbox layout preview backend, shortcut registration layer.
- **Integration role:** Localizes window-switching behavior controls and shortcut descriptions.
- **Risks:** Several key strings untranslated/fuzzy (“Peek at Desktop”, delay/show-screen labels, preview app names), likely producing partial English UI.
- **Study notes:** Check terminology consistency between “Show Desktop” legacy and newer “Peek at Desktop” naming.

### FILE: `sources/desktop/kwin/po/pa/kcm_kwinxwayland.po`
- **Purpose:** Punjabi localization for XWayland compatibility/security KCM.
- **Important symbols/configuration:** Policy text for keystroke listening levels, mouse-button listening, pointer/keyboard control permissions, and allowed-app management UI.
- **Dependencies:** `ui/main.qml` security policy controls; Wayland/XWayland permission model.
- **Integration role:** Presents security-vs-compatibility tradeoffs for legacy X11 apps under Wayland.
- **Risks:** Almost all strings shown are untranslated; this is a high-impact security UX area where untranslated warnings can reduce safe configuration decisions.
- **Study notes:** Prioritize translating warning/usagetip paragraphs and radio labels before cosmetic strings.

### FILE: `sources/desktop/kwin/po/pa/kcm_virtualkeyboard.po`
- **Purpose:** Punjabi localization for Virtual Keyboard KCM.
- **Important symbols/configuration:** Backend “None / Do not use any virtual keyboard”, selector label and activation modes (“Never”, “With Touch and Tablet”, etc.).
- **Dependencies:** `kcmvirtualkeyboard.cpp` plus `ui/main.qml`.
- **Integration role:** Localizes input-method visibility behavior configuration.
- **Risks:** New mode strings are untranslated/fuzzy; likely mixed Punjabi/English in a small but user-visible settings page.
- **Study notes:** Straightforward file; low volume, quick to complete.

### FILE: `sources/desktop/kwin/po/pa/kcmkwincommon.po`
- **Purpose:** Shared Punjabi translations for common KWin KCM components (notably effects categories and scripted-config errors).
- **Important symbols/configuration:** Effect category headers in `effectsmodel.cpp`; `genericscriptedconfig.cpp` error strings for metadata/path/widget loading.
- **Dependencies:** Shared KWin KCM libraries/components reused by multiple modules.
- **Integration role:** Centralized localization source used across effect/script-related KCMs.
- **Risks:** Error strings in `genericscriptedconfig.cpp` are untranslated; debugging UX may degrade broadly across modules.
- **Study notes:** Because this file is shared, improving it has cross-module payoff.

### FILE: `sources/desktop/kwin/po/pa/kcmkwinscreenedges.po`
- **Purpose:** Punjabi localization for Screen Edges/Corners and touch-edge gesture actions.
- **Important symbols/configuration:** Action names in `main.cpp`/`touch.cpp` (present windows, overview, grid, task switchers), edge-trigger behavior/delay/barrier settings in `main.ui` and `touch.ui`.
- **Dependencies:** Edge action backend, `.ui` config forms, multi-screen pointer barrier logic.
- **Integration role:** Localizes hot-corner/edge-triggered action configuration.
- **Risks:** Very old PO revision (2012) versus recent POT date; many modern strings untranslated, implying substantial localization drift.
- **Study notes:** Treat as stale baseline; needs broad refresh rather than incremental fixes.

### FILE: `sources/desktop/kwin/po/pa/kcmkwm.po`
- **Purpose:** Punjabi localization for core KWin window behavior KCM (focus, titlebar/window actions, movement, advanced, PiP).
- **Important symbols/configuration:** Large set of action enums in `actions.ui`/`mouse.ui`, focus policy descriptions in `windows.cpp`, placement/snap/focus-stealing settings in `advanced.ui`, `focus.ui`, `moving.ui`, `pip.ui`.
- **Dependencies:** Multiple legacy Qt UI forms + backend `main.cpp`/`windows.cpp`; tightly coupled to KWin behavior settings.
- **Integration role:** Primary localization for fundamental window-manager interaction policies.
- **Risks:** PO revision is very old (2013) with many fuzzy entries against 2026 POT; high probability of incomplete/incorrect wording across critical behavior settings.
- **Study notes:** Highest maintenance burden in this group; recommend systematic fuzzy cleanup plus terminology harmonization with newer KWin modules.

