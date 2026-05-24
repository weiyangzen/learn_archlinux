# Research: sources/desktop/kwin/po/lt/kcm_kwin_virtualdesktops.po

Source group: `group-011071-d5637fe8e6c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/lt/kcm_animations.po`
- **Purpose:** Lithuanian localization for KWin Animations KCM (global animation speed + per-effect animation selectors).
- **Important symbols/config:** `msgctxt` for UI semantics (`@label:listbox`, `@info:tooltip`, `Animation speed`), speed values (`Slow`, `Instant`), and effect labels (`Window open/close`, `Virtual desktop switching`).
- **Dependencies:** QML UI strings referenced from `ui/main.qml` and `ui/AnimationComboBox.qml`; KDE i18n tooling (`kde-format`, `kde-kuit-format`).
- **Integration role:** Supplies runtime translated labels/tooltips in Plasma System Settings for animation controls.
- **Risks:** Terminology drift vs upstream UI behavior; markup-bearing strings (`<interface>`) must remain structurally valid in translation.
- **Study notes:** Compare against English POT for changed speed-model wording and GTK caveat phrasing consistency.

## `sources/desktop/kwin/po/lt/kcm_kwin_effects.po`
- **Purpose:** Lithuanian localization for Desktop Effects KCM list/filter/configure workflow.
- **Important symbols/config:** Effect metadata display (`Author`, `License`), actions (`Configure…`, `Get New…`), filtering (`Exclude unsupported effects`).
- **Dependencies:** QML files `ui/main.qml`, `ui/Effect.qml`; KNewStuff-style “Get New” integration.
- **Integration role:** Localized UX for discovering, filtering, and configuring KWin effects.
- **Risks:** Old obsolete strings indicate UI churn; translators may keep outdated conceptual wording if not pruned.
- **Study notes:** Validate that “Get New…” matches current store branding across other KCMs.

## `sources/desktop/kwin/po/lt/kcm_kwin_scripts.po`
- **Purpose:** Lithuanian localization for KWin Scripts KCM, including script import/uninstall feedback.
- **Important symbols/config:** Import flow strings from `module.cpp` (`Import KWin Script`, file filter `*.kwinscript`, success/error placeholders `%1`), UI actions (`Install from File…`, `Delete…`).
- **Dependencies:** C++ module backend plus QML frontend; install service returns error text injected into placeholder.
- **Integration role:** User-facing text for script management lifecycle and error reporting.
- **Risks:** Placeholder handling is critical; mistranslating can obscure backend errors or script names.
- **Study notes:** Check consistency of “Importuoti/Įdiegti” verbs across script/package UX.

## `sources/desktop/kwin/po/lt/kcm_kwin_virtualdesktops.po`
- **Purpose:** Lithuanian localization for Virtual Desktops KCM (layout, naming, switching behavior).
- **Important symbols/config:** Pluralized desktop naming (`Desktop %1`), compositor error paths (`connecting/saving/requesting`), options like wrap-around navigation, per-screen switching, switching animation/OSD.
- **Dependencies:** `desktopsmodel.cpp` (backend/compositor interaction) + QML UI.
- **Integration role:** Exposes virtual desktop model/state and conflict warnings in localized form.
- **Risks:** Concurrency warning (“changed outside this app”) must be clear to prevent accidental overwrite; plural forms must stay correct.
- **Study notes:** Good file for tracing compositor sync failure UX from model to KCM.

## `sources/desktop/kwin/po/lt/kcm_kwindecoration.po`
- **Purpose:** Lithuanian localization for Window Decorations KCM and related CLI helper.
- **Important symbols/config:** Titlebar button taxonomy (`Window menu`, `Minimize`, `Hide from screenshots...`), border-size labels (`No window borders`…`Oversized`), theme apply tool messages in `kwin-applywindowdecoration.cpp`.
- **Dependencies:** Declarative plugin model (`buttonsmodel.cpp`), KCM frontend QML, theme tooling/metadata resolution.
- **Integration role:** Localized customization of decoration theme, border size, titlebar controls, plus command-line apply/list UX.
- **Risks:** One string appears semantically inconsistent (“Successfully applied the pointer theme” in window-decoration tool context), suggesting upstream/source ambiguity worth auditing.
- **Study notes:** Cross-check command-line messages against actual executable purpose; verify “Hide from screenshots and screen recordings” consistency with rules KCM.

## `sources/desktop/kwin/po/lt/kcm_kwinrules.po`
- **Purpose:** Lithuanian localization for powerful per-window/per-app rule engine KCM.
- **Important symbols/config:** Large rules surface: matching modes (`Exact`, `Substring`, `Regex`), rule application policies (`Apply initially`, `Remember`, `Force`, etc.), grouped categories (`Size & Position`, `Arrangement & Access`, `Appearance & Fixes`), many tooltips with behavior semantics.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editor components; imports/exports `.kwinrule`.
- **Integration role:** Core localized interface for persistent window policy overrides and runtime property detection.
- **Risks:** High semantic density; mistranslation can cause destructive behavior (over-broad matching, forced properties, hidden windows, shortcut blocking). Placeholder and `<nl/>/<interface>/<shortcut>` markup correctness is critical.
- **Study notes:** Prioritize verification of warning texts and policy names; this file maps closely to actual WM behavior and user support tickets.

## `sources/desktop/kwin/po/lt/kcm_kwintabbox.po`
- **Purpose:** Lithuanian localization for task/window switcher (Alt+Tab/tabbox) configuration and preview.
- **Important symbols/config:** Switching modes (`Recently used`, `Stacking order`), filtering dimensions (desktops/activities/screens/minimization), visualization options, delay values, per-shortcut labels in `shortcutsettings.cpp`.
- **Dependencies:** Qt Widgets UI (`main.ui`), C++ preview launcher (`layoutpreview.cpp`), shortcut settings backend.
- **Integration role:** Localized control of window traversal behavior and switcher style selection.
- **Risks:** Terminology must distinguish “all windows” vs “current application”; confusion here changes shortcut expectations.
- **Study notes:** Compare with KWin focus policy docs since one warning explicitly states policy limits switch functionality.

## `sources/desktop/kwin/po/lt/kcm_kwinxwayland.po`
- **Purpose:** Lithuanian localization for XWayland security/compatibility policy KCM.
- **Important symbols/config:** Graduated trust settings for keystroke listening, mouse-button listening, and pointer/keyboard control; strong risk warnings for permissive modes; “allowed apps” management strings.
- **Dependencies:** QML UI with KUIT markup and explanatory text; policy backend likely tied to XWayland permission model.
- **Integration role:** Communicates high-stakes security tradeoffs to users running legacy X11 apps under Wayland.
- **Risks:** One translated string appears truncated (`ui/main.qml:163` “Vidutiniškai saugu; XWayland naudojančios programos”), potentially losing critical warning detail.
- **Study notes:** Audit this file first for completeness/regressions; security messaging clarity is essential.

## `sources/desktop/kwin/po/lt/kcm_virtualkeyboard.po`
- **Purpose:** Lithuanian localization for virtual keyboard enablement policy KCM.
- **Important symbols/config:** Engine selector fallback (`None` / “Do not use any virtual keyboard”), show-policy modes (`Never`, touch+tablet, touch+tablet+mouse).
- **Dependencies:** `kcmvirtualkeyboard.cpp` backend + `ui/main.qml`.
- **Integration role:** Localized configuration for on-screen keyboard activation heuristics.
- **Risks:** Mode wording ambiguity could cause unintended always/never behavior for desktop users.
- **Study notes:** Verify consistency with Plasma input-device terminology (“Touch”, “Tablet”, “Mouse”).

## `sources/desktop/kwin/po/lt/kcmkwincommon.po`
- **Purpose:** Shared Lithuanian localization for common KWin KCM infrastructure, especially effects metadata/categories.
- **Important symbols/config:** Effect categories (`Accessibility`, `Appearance`, etc.), generic scripted config loader errors (missing `metadata.json`, missing files, widget load failures).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`; consumed by multiple KCMs.
- **Integration role:** Common vocabulary/error strings reused across effects-related modules.
- **Risks:** Shared strings amplify impact of mistranslation; loader errors must stay precise for debugging third-party effects.
- **Study notes:** Good anchor file for terminology normalization across effects KCMs.

## `sources/desktop/kwin/po/lt/kcmkwinscreenedges.po`
- **Purpose:** Lithuanian localization for Screen Edges/Corners and touch-edge gesture actions.
- **Important symbols/config:** Action enum labels (`No Action`, `Overview`, `Grid`, `Present Windows` variants), edge/corner behavior settings (activation delay, reactivation delay, barriers, quarter-tiling trigger ratio).
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`; ties into KWin edge-action system and compositor behavior.
- **Integration role:** Localized control plane for hot-corners, edge gestures, and multi-screen pointer barrier ergonomics.
- **Risks:** Subtle parameter labels (`corner ratio`, `edge barrier`) can be misunderstood, producing UX frustration rather than obvious errors.
- **Study notes:** Cross-reference with defaults in KWin config to understand practical effect of each threshold.

## `sources/desktop/kwin/po/lt/kcmkwm.po`
- **Purpose:** Large Lithuanian localization for Window Behavior KCM (focus, titlebar/window actions, movement/snapping, advanced policies, PiP placement).
- **Important symbols/config:** Extensive action matrices for click/middle/right/wheel with active/inactive states; focus policies and stealing prevention levels; placement policy; snapping zones; maximize-button action mapping; PiP corner/margin.
- **Dependencies:** Multiple UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) + explanatory text in `windows.cpp`.
- **Integration role:** Primary localized interface for global KWin interaction model and input semantics.
- **Risks:** Highest behavior-impact file: mistranslations can invert user intent (raise/lower, activate/pass-click, focus models). Long HTML help text and policy descriptions require semantic accuracy.
- **Study notes:** Treat as canonical for mapping user-facing wording to KWin config keys; useful for debugging “window behavior changed” reports.

