# Research: sources/desktop/kwin/po/sr@ijekavianlatin/kcm_kwin_virtualdesktops.po

Source group: `group-011171-a71c505699b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/sr@ijekavianlatin/kcm_kwin_scripts.po`
- **Purpose:** Serbian (ijekavian Latin) localization catalog for the KWin Scripts KCM (import/install/remove script UI).
- **Important symbols/configuration:** PO header (`Plural-Forms`, `Language`, `X-Text-Markup`), `module.cpp` strings for import flow (`Import KWin Script`, `%1` error/success placeholders), `ui/main.qml` actions (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** KDE i18n/KI18n gettext pipeline; source strings from `module.cpp` and QML UI.
- **Integration role:** Supplies translated UI/error text for script management in System Settings’ KWin module.
- **Risks:** `PO-Revision-Date` (2017) is much older than `POT-Creation-Date` (2025); multiple empty `msgstr`; `#, fuzzy` markers indicate uncertain/outdated mappings.
- **Study notes:** Prioritize untranslated/fuzzy action labels and uninstall error text; verify file filter string style consistency (`KWin Script (*.kwinscript)` vs older pattern).

### FILE: `sources/desktop/kwin/po/sr@ijekavianlatin/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM.
- **Important symbols/configuration:** `desktopsmodel.cpp` desktop naming/plural and compositor error messages; `ui/main.qml` controls for rows, add/rename/remove desktops, wrap navigation, per-screen switching, animations/OSD timing.
- **Dependencies:** KWin compositor-facing model (`desktopsmodel.cpp`) and QML settings UI.
- **Integration role:** Translates desktop layout/behavior configuration text exposed in KWin settings.
- **Risks:** Very old translation revision (2014) vs POT (2026); several empty/fuzzy entries, including core actions like “Add Desktop” and compositor error messages.
- **Study notes:** Check plural handling for “Desktop %1” and ensure new warnings (external change overwrite warning) are translated clearly.

### FILE: `sources/desktop/kwin/po/sr@ijekavianlatin/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration KCM, including titlebar button config and theme selection/apply tooling.
- **Important symbols/configuration:** `declarative-plugin/buttonsmodel.cpp` button names; `kwin-applywindowdecoration.cpp` CLI/help/status strings; `ui/*.qml` for titlebar-button UX; `utils.cpp` border-size labels.
- **Dependencies:** Decoration declarative plugin, KCM UI QML, and window-decoration apply utility.
- **Integration role:** Provides translated strings for decoration theme management and titlebar button customization.
- **Risks:** Translation age gap (2015 vs 2026 POT) is large; many untranslated/fuzzy newer entries (privacy/screenshot-hiding button, border-size naming); likely user-visible English fallbacks.
- **Study notes:** Review terminology consistency for new privacy-related button text and border-size labels; validate CLI success/error phrasing coverage.

### FILE: `sources/desktop/kwin/po/sr@ijekavianlatin/kcm_kwinrules.po`
- **Purpose:** Localization for KWin Window Rules editor (matching, property enforcement, import/export, detection).
- **Important symbols/configuration:** `optionsmodel.cpp` rule modes (`Apply initially`, `Remember`, `Force`, etc.); `rulesmodel.cpp` large property taxonomy (matching, size/position, arrangement, appearance/fixes); QML editor/import-export UI.
- **Dependencies:** Rules C++ models (`rulesmodel`, `optionsmodel`) plus QML editors (`RulesEditor.qml`, `ValueEditor.qml`, `main.qml`).
- **Integration role:** Critical text layer for advanced per-window behavior automation in KWin.
- **Risks:** Older revision (2017) vs POT (2026); many fuzzy/untranslated strings across new properties (adaptive sync, tearing, screenshot hiding) and editor UX; some plural strings have empty translations.
- **Study notes:** Prioritize strings that explain behavior semantics/tooltips (high impact for misconfiguration risk); verify consistency with other KWin modules for focus/placement terminology.

### FILE: `sources/desktop/kwin/po/sr@ijekavianlatin/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab/tabbox) configuration and style preview.
- **Important symbols/configuration:** `layoutpreview.cpp` preview CLI options and sample app names; `main.ui` filters/sort/shortcuts/visualization/delay/screen target; `shortcutsettings.cpp` action labels for standard/alternative switchers.
- **Dependencies:** Tabbox layout preview tool, KCM UI, and shortcut settings backend.
- **Integration role:** Translates both configuration UI and switcher-preview related text for task switching behavior.
- **Risks:** PO revision (2016) is far behind POT (2026); many new strings are empty/fuzzy (e.g., “Peek at Desktop”, new shortcut labels, delay/screen options).
- **Study notes:** Confirm terminology migration from “Show Desktop” to “Peek at Desktop” across module for consistency.

### FILE: `sources/desktop/kwin/po/sr@ijekavianlatin/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen-edge and touch-edge trigger actions.
- **Important symbols/configuration:** `main.cpp`/`touch.cpp` shared action catalog (`No Action`, `Peek at Desktop`, `Overview`, `Grid`, switcher toggles); `main.ui` timing, barrier, tiling/maximize-on-edge, fullscreen behavior; `touch.ui` swipe guidance.
- **Dependencies:** Edge-action backend (`main.cpp`, `touch.cpp`) and UI forms for mouse/touch behavior.
- **Integration role:** Supplies translated action labels and explanatory settings for edge-triggered KWin behavior.
- **Risks:** Older revision (2018) vs POT (2026); untranslated/fuzzy lines in newer options (barriers, overview/grid wording, pointer phrasing).
- **Study notes:** Align “pointer” wording across help/tooltips and verify action naming parity between mouse-edge and touch-edge lists.

### FILE: `sources/desktop/kwin/po/sr@ijekavianlatin/kcmkwm.po`
- **Purpose:** Localization for general KWin window behavior KCM (focus, titlebar/window actions, movement, advanced, picture-in-picture).
- **Important symbols/configuration:** Multiple `.ui` forms with many `kcfg_*` keys (focus policy, stealing prevention, snap zones, modifier/click bindings, placement, PiP corner/margin); `windows.cpp` policy description texts.
- **Dependencies:** KCM tabs (`main.cpp`) + UI forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) + explanatory backend text (`windows.cpp`).
- **Integration role:** Central translation surface for core window interaction behavior across KWin.
- **Risks:** Translation date (2017) lags POT (2026); many fuzzy updates in action labels and policy descriptions; stale terminology can mislead users on nuanced behavior.
- **Study notes:** Audit high-impact explanatory text first (focus/stealing policies), then interaction labels (click/wheel actions) to reduce behavior misunderstanding.

