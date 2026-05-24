# Research: sources/desktop/kwin/po/eo/kcm_kwin_virtualdesktops.po

Source group: `group-010995-9789bb5c7515`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/eo/kcm_kwin_effects.po`
- **Purpose:** Esperanto localization for the KWin Effects KCM UI (`ui/Effect.qml`, `ui/main.qml`).
- **Important symbols/config:** Metadata header (`Language: eo`, plural forms), action strings like `Configure…`, `Get New…`, filter toggles.
- **Dependencies:** KDE i18n pipeline (`kde-format`), KCM QML files, KWin effects catalog.
- **Integration role:** Supplies runtime labels/tooltips in System Settings for effect browsing/configuration.
- **Risks:** Small file but has obsolete entries (`#~`), so source/UI drift has already happened.
- **Study notes:** Compare with current QML for removed hints/videos to confirm intentional deprecation.

### `sources/desktop/kwin/po/eo/kcm_kwin_scripts.po`
- **Purpose:** Esperanto strings for KWin Scripts KCM (import/install/remove scripts).
- **Important symbols/config:** `module.cpp` import/uninstall success/error messages; file filter `*.kwinscript`; UI actions (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** KCM backend install service + QML frontend.
- **Integration role:** User-facing script lifecycle messaging in KWin settings.
- **Risks:** Error strings contain `%1`; translation must preserve placeholders exactly.
- **Study notes:** Validate consistency of “script” terminology across KCM and notifications.

### `sources/desktop/kwin/po/eo/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (layout, rename, switching behavior, animation/OSD).
- **Important symbols/config:** `desktopsmodel.cpp` compositor error strings; QML controls for rows, wrapping navigation, per-screen switching, animation timing.
- **Dependencies:** Virtual desktop model + compositor communication.
- **Integration role:** Translated UI for desktop topology and behavior configuration.
- **Risks:** Multiple `fuzzy`/empty translations (e.g., “Cancel rename”, “Switch desktops independently for each screen”).
- **Study notes:** Prioritize completion of untranslated/fuzzy entries; these are core UX actions.

### `sources/desktop/kwin/po/eo/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration KCM and `kwin-applywindowdecoration` CLI helper.
- **Important symbols/config:** Titlebar button labels, border-size names, “Hide from screenshots and screen recordings” feature strings, theme-apply CLI diagnostics.
- **Dependencies:** Declarative plugin (`buttonsmodel.cpp`), QML config pages, CLI utility.
- **Integration role:** Drives both GUI customization and command-line theme operations.
- **Risks:** Several empty/fuzzy strings; one notable semantic mismatch in source string context (“pointer theme” in window-decoration tool path) can confuse translators/users.
- **Study notes:** Cross-check new privacy-button text and tooltip flow; verify CLI wording upstream.

### `sources/desktop/kwin/po/eo/kcm_kwinrules.po`
- **Purpose:** Large Esperanto catalog for per-window/per-app rules editor.
- **Important symbols/config:** Rule match modes (`Unimportant`, `Exact match`, regex), rule actions (`Apply initially`, `Force`, `Remember`), many properties (geometry, activity, opacity, focus, layering, adaptive sync, tearing, capture exclusion).
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editors.
- **Integration role:** Primary localization for advanced KWin policy engine configuration.
- **Risks:** High complexity; many placeholders/markup (`%1`, `<nl/>`, `<interface>`, `<shortcut>`) increase breakage risk if altered; some fuzzy/empty entries remain.
- **Study notes:** Treat as high-priority QA file; validate markup safety and terminology consistency across all rule categories.

### `sources/desktop/kwin/po/eo/kcm_kwintabbox.po`
- **Purpose:** Localization for task switcher (Alt+Tab) configuration and preview tool.
- **Important symbols/config:** Switching modes, filters (desktops/activities/screens/minimization), visualization options, delay and target screen settings, shortcut labels.
- **Dependencies:** `layoutpreview.cpp`, `main.ui`, shortcut settings.
- **Integration role:** Controls translated UX for window switcher behavior/style selection.
- **Risks:** Many untranslated (`msgstr ""`) and fuzzy entries, including new “Peek at Desktop” and delay/show-screen options.
- **Study notes:** Fill missing strings first in `layoutpreview.cpp` and visualization/delay controls to avoid mixed-language UI.

### `sources/desktop/kwin/po/eo/kcm_kwinxwayland.po`
- **Purpose:** Localization for Legacy X11 app support/security settings under XWayland.
- **Important symbols/config:** Security tiers for keystroke listening, mouse-button listening, pointer/keyboard control permissions, allowed-apps management.
- **Dependencies:** QML-only KCM page with security guidance text.
- **Integration role:** Communicates security/compatibility tradeoffs to users.
- **Risks:** Many critical warning strings untranslated/fuzzy; this is high-impact because users may misconfigure security.
- **Study notes:** Prioritize full translation review for all risk-warning copy and permission labels.

### `sources/desktop/kwin/po/eo/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard KCM options.
- **Important symbols/config:** Engine selection (`None`) and visibility policy (`Never`, touch/tablet/mouse combinations).
- **Dependencies:** `kcmvirtualkeyboard.cpp` + `ui/main.qml`.
- **Integration role:** Localized controls for on-screen keyboard behavior in Wayland sessions.
- **Risks:** New policy labels are untranslated/fuzzy; can reduce discoverability.
- **Study notes:** Confirm policy wording matches behavior semantics (“Show Virtual Keyboard” modes).

### `sources/desktop/kwin/po/eo/kcmkwincommon.po`
- **Purpose:** Shared KWin KCM/common effect strings (categories, generic scripted config errors).
- **Important symbols/config:** Effect category headers, generic package metadata validation errors, widget loading error.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Reused base vocabulary/errors across multiple KWin config modules.
- **Risks:** At least one empty translation (`Error loading widget from %1: %2`), which can surface raw English in failures.
- **Study notes:** Small but foundational; complete missing error translations.

### `sources/desktop/kwin/po/eo/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen-edge and touch-edge action settings.
- **Important symbols/config:** Edge actions (overview, present windows, launcher, lock), activation/reactivation delays, corner/edge barriers, quick maximize/tile options.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Provides translated ergonomics and multi-screen behavior controls.
- **Risks:** Multiple fuzzy updates around “pointer” terminology; potential inconsistency with older “cursor” wording.
- **Study notes:** Harmonize “pointer/cursor” translation across KWin modules for clarity.

### `sources/desktop/kwin/po/eo/kcmkwm.po`
- **Purpose:** Large localization for classic KWin window-management behavior KCM (focus, titlebar/mouse actions, movement, advanced, PiP).
- **Important symbols/config:** Extensive action matrices for click/middle/right/wheel + modifier keys; focus policies and stealing prevention; snapping zones; placement policies.
- **Dependencies:** Many UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) and `windows.cpp` explanatory text.
- **Integration role:** Central translation set for global window interaction behavior.
- **Risks:** High surface area and legacy strings; mixed terminology and some fuzzy/new entries (e.g., Window menu label changes, PiP section additions).
- **Study notes:** Audit consistency between this file and `kcm_kwinrules.po` for shared concepts (focus prevention, placement, raise/lower semantics).

### `sources/desktop/kwin/po/eo/kwin.po`
- **Purpose:** Main Esperanto catalog for KWin core runtime, plugins, debug console, helpers, Wayland/Xwayland paths, user actions, rules schema labels.
- **Important symbols/config:**  
  - Core runtime/errors (`iccprofile`, output management validation, compositor restarts, Xwayland crash).  
  - Input/debug event taxonomy (`debug_console.cpp`) including pointer/keyboard/tablet gestures.  
  - Plugin UIs and actions (overview, windowview, screencast/screenshot, blur/translucency, zoom, etc.).  
  - Window action command names and shortcuts (`useractions.cpp`).  
  - Rules KConfig schema labels (`rulesettings.kcfg`, `rulebooksettingsbase.kcfg`).
- **Dependencies:** Broadly all KWin subsystems and many plugin packages/QML/UI forms.
- **Integration role:** Primary end-user/runtime localization for KWin and its effect/plugin ecosystem.
- **Risks:** Very high churn and size; many fuzzy/empty translations, security-sensitive prompts (remote control/input capture), and technical strings with placeholders/markup. Inconsistent translations here can affect diagnostics and accessibility.
- **Study notes:** Triage by impact:  
  1. Security/permission dialogs and warnings.  
  2. Crash/error diagnostics.  
  3. Core window actions and switcher labels.  
  4. Plugin config polish.

