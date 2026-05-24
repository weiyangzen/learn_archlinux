# Research: sources/desktop/kwin/po/gu/kcm_kwin_virtualdesktops.po

Source group: `group-011023-594e7073ef16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/gu/kcm_kwin_virtualdesktops.po`
- **Purpose:** Gujarati localization for the KWin Virtual Desktops KCM (desktop count/layout, naming, switching UX).
- **Important symbols/configuration:** Strings tied to `desktopsmodel.cpp` and `ui/main.qml` cover desktop naming (`Desktop %1` pluralized), compositor error reporting, row count, add/rename/remove, wrap-around navigation, per-screen switching, animation/OSD timing, and layout indicators.
- **Dependencies:** GNU gettext PO format, KDE i18n (`kde-format`, `msgctxt`), QML UI identifiers.
- **Integration role:** Supplies runtime UI text for the Virtual Desktops settings module in Gujarati.
- **Risks:** Very old `PO-Revision-Date` (2008) vs POT (2026) suggests drift; many untranslated entries and fuzzy markers; at least one fuzzy mapping appears semantically wrong (`Add Desktop` previously mapped to `Desktop %1`).
- **Study notes:** Prioritize translating empty/fuzzy entries in high-visibility controls and warnings about external changes/compositor save errors.

### `sources/desktop/kwin/po/gu/kcm_kwindecoration.po`
- **Purpose:** Gujarati localization for window decoration settings (themes, borders, titlebar buttons).
- **Important symbols/configuration:** `buttonsmodel.cpp` button roles (menu, minimize, close, keep above/below, hide from capture), border size labels in `utils.cpp`, titlebar button configuration QML, and CLI helper text from `kwin-applywindowdecoration.cpp`.
- **Dependencies:** KDE KCM/QML UI, gettext contexts, Aurorae/theme discovery messaging.
- **Integration role:** Localizes both GUI configuration flows and command-line theme-apply tool output.
- **Risks:** Large untranslated surface; multiple fuzzy carryovers from older wording; possible source-string oddity (“Successfully applied the pointer theme %1”) may confuse translators/users.
- **Study notes:** Keep terminology consistent with `kwin.po` and `kcm_kwm.po` for shared concepts (titlebar, keep above/below, window menu).

### `sources/desktop/kwin/po/gu/kcm_kwinrules.po`
- **Purpose:** Gujarati localization for per-window/per-application rule editor.
- **Important symbols/configuration:** Core rule semantics in `optionsmodel.cpp` (match type + enforcement mode: Apply initially/now, Remember, Force, Force temporarily, Do not affect); broad property matrix in `rulesmodel.cpp` (matching, geometry, arrangement, appearance/fixes, layering, adaptive sync, tearing, capture hiding); import/export/edit flows in QML.
- **Dependencies:** KDE rules engine concepts, gettext plurals/contexts, QML editor components.
- **Integration role:** Text layer for one of KWin’s most complex configuration modules, directly affecting rule correctness and user intent.
- **Risks:** High semantic sensitivity: mistranslating enforcement verbs changes behavior; many new advanced tooltips remain untranslated; plural placeholders (`%1 selected`, seconds) must be validated.
- **Study notes:** Review together with `rulesettings.kcfg` labels in `kwin.po` to ensure one-to-one terminology between rule schema and editor UI.

### `sources/desktop/kwin/po/gu/kcm_kwintabbox.po`
- **Purpose:** Gujarati localization for task switcher (Alt+Tab/tabbox) configuration.
- **Important symbols/configuration:** Layout preview CLI/help strings (`layoutpreview.cpp`), content/filter/sort controls in `main.ui`, visualization delay/screen targeting, and shortcut action names in `shortcutsettings.cpp`.
- **Dependencies:** Qt `.ui` forms, QML switcher layouts, KDE shortcut/action framework.
- **Integration role:** Localizes both configuration and preview tooling for primary/alternative window switchers.
- **Risks:** Outdated translation base (2010) with many untranslated modern options (activities/screens/minimization filters); inconsistent translation of “Peek at Desktop” across files can fragment UX.
- **Study notes:** Harmonize “Current application”, “All windows”, and forward/reverse shortcut wording with global KWin action names in `kwin.po`.

### `sources/desktop/kwin/po/gu/kcmkwinscreenedges.po`
- **Purpose:** Gujarati localization for screen edge/corner and touch-edge action settings.
- **Important symbols/configuration:** Action catalog (`No Action`, `Peek at Desktop`, `Present Windows` variants, `Overview`, `Grid`, switcher toggles), edge trigger behavior (activation/reactivation delay), tiling/maximize drag behaviors, corner/edge barrier options for multi-screen pointer crossing.
- **Dependencies:** Qt `.ui` for desktop/touch pages, KWin effect/action registry.
- **Integration role:** Provides localized controls for pointer- and gesture-driven workspace navigation/management.
- **Risks:** Significant untranslated explanatory text may reduce discoverability of barrier/delay tuning; legacy fuzzy entries may map old effect names to new ones.
- **Study notes:** Cross-check action labels with effects exposed in `kwin.po` to avoid duplicate but differently translated names.

### `sources/desktop/kwin/po/gu/kcmkwm.po`
- **Purpose:** Gujarati localization for the broader KWin window management behavior KCM (focus, mouse/titlebar actions, movement, advanced policies, PiP).
- **Important symbols/configuration:** Extensive click/wheel action matrices (`actions.ui`, `mouse.ui`), focus policies and stealing prevention levels (`focus.ui`), placement/desktop activation behavior (`advanced.ui`), snapping zones (`moving.ui`), PiP home corner/margins (`pip.ui`), and explanatory policy text in `windows.cpp`.
- **Dependencies:** KConfig-backed Qt UI tabs, KWin focus/action policy enums, gettext contexts.
- **Integration role:** Human-readable layer over low-level window-manager policy controls.
- **Risks:** Dense option matrices are error-prone to translate; many currently empty Gujarati strings in critical policy descriptions can cause misconfiguration; old fuzzy carryovers from deprecated labels.
- **Study notes:** Validate consistency of core verbs (“Activate”, “Raise”, “Lower”, “Move”, “Resize”) with `kwin.po` action names for shortcut/menu coherence.

### `sources/desktop/kwin/po/gu/kwin.po`
- **Purpose:** Main Gujarati localization catalog for KWin runtime, core diagnostics, effects/plugins, user actions, rule schema labels, and helper dialogs.
- **Important symbols/configuration:**  
  - Core/backend diagnostics (`wayland_output`, X11 windowed backend, ICC profile validation, output management errors).  
  - Debug console event taxonomy (pointer/keyboard/touch/gestures/tablet/hardware switches).  
  - Helper dialogs (`killer`, fullscreen/border safety prompts).  
  - Plugin strings (overview, windowview, screencast, hidecursor, night light, tiles editor, zoom, etc.).  
  - Window operations and shortcuts in `useractions.cpp`.  
  - Rules schema labels in `rulebooksettingsbase.kcfg` and `rulesettings.kcfg`.
- **Dependencies:** Full KWin codebase localization surface (C++, QML, UI, KConfigXT), gettext plural/context handling.
- **Integration role:** Primary translation source used across compositor runtime, settings integrations, and user-facing action systems.
- **Risks:** Very stale Gujarati revision (2009) vs POT 2026; massive untranslated modern Wayland/effects/security strings; terminology drift across modules likely; fuzzy legacy entries may mask removed/renamed features.
- **Study notes:** Treat this as the glossary anchor: define canonical Gujarati for shared terms (Virtual Desktop, Overview, Grid, Screen, Focus, Rule, Capture Hiding) and propagate to all KCM PO files.

