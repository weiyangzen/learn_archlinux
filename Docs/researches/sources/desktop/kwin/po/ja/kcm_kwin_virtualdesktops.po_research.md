# Research: sources/desktop/kwin/po/ja/kcm_kwin_virtualdesktops.po

Source group: `group-011059-0791dbbfad12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ja/kcm_animations.po`
- **Purpose:** Japanese localization for KWin “Animations” KCM (global animation speed + per-effect toggles).
- **Important symbols/config:** `Plural-Forms: nplurals=1`; QML-linked entries (`ui/main.qml`, `AnimationComboBox.qml`); tooltip documents GTK limitation for animation duration.
- **Dependencies/integration:** Loaded by KDE i18n (`kde-format`/`kde-kuit-format`) in System Settings KCM UI.
- **Risks:** POT date (2026-04-23) is newer than PO revision (2025-08-07), so possible untranslated new upstream strings not visible in this excerpt.
- **Study notes:** Check consistency of “Peek at desktop” wording across KWin modules.

## `sources/desktop/kwin/po/ja/kcm_kwin_effects.po`
- **Purpose:** Localization for KWin effects list/filter KCM.
- **Important symbols/config:** Strings for “Get New…”, filter controls, per-effect metadata (`Author`, `License`), and configure tooltip.
- **Dependencies/integration:** Used by QML (`ui/Effect.qml`, `ui/main.qml`) and KNewStuff flow.
- **Risks:** Older PO revision (2024-02-15) with newer POT (2025-11-17) suggests drift; contains obsolete (`#~`) entries.
- **Study notes:** Verify terminology for “unsupported/internal effects” if those options were reintroduced upstream.

## `sources/desktop/kwin/po/ja/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin script management KCM (install/import/remove scripts).
- **Important symbols/config:** Import flow strings in `module.cpp`; file filter updated to `KWin Script (*.kwinscript)`; success/error notifications.
- **Dependencies/integration:** Tied to script installation service and QML action buttons.
- **Risks:** Marked `fuzzy` on file filter; one error string appears to reuse `%1` for both script name and error text (“Error when uninstalling…”), likely upstream msgid issue or awkward JP rendering.
- **Study notes:** Recheck fuzzy entries and runtime-facing error clarity.

## `sources/desktop/kwin/po/ja/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for virtual desktops KCM (layout, rows, navigation behavior, switching animation/OSD).
- **Important symbols/config:** Model errors from `desktopsmodel.cpp` (compositor connection/save/request failures); UI options like per-screen switching.
- **Dependencies/integration:** Integrates with compositor-backed desktop model + QML controls.
- **Risks:** “Row %1” translated as “%1 列目” (column wording) may be semantically off depending on UI orientation.
- **Study notes:** Validate row/column terminology and warnings about external config changes.

## `sources/desktop/kwin/po/ja/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration/theme KCM + CLI helper messages.
- **Important symbols/config:** Titlebar button labels (`buttonsmodel.cpp`), border-size labels, `kwin-applywindowdecoration` CLI diagnostics.
- **Dependencies/integration:** Used by KCM QML, declarative plugin models, and command-line theme-apply tool.
- **Risks:** Several empty `msgstr` (new “Hide from screenshots…” strings), fuzzy entries, and a likely semantic mismatch (“pointer theme” string in window-decoration tool).
- **Study notes:** Prioritize filling untranslated security/privacy-related button strings and reviewing CLI success text correctness.

## `sources/desktop/kwin/po/ja/kcm_kwinrules.po`
- **Purpose:** Localization for per-window rules editor/import-export KCM.
- **Important symbols/config:** Rich rule taxonomy in `rulesmodel.cpp` and `optionsmodel.cpp` (match types, rule application modes, placement, focus, opacity, layer, adaptive sync, tearing).
- **Dependencies/integration:** Deeply integrated with rules serialization/UI (`RulesEditor.qml`, `ValueEditor.qml`) and KWin rule engine behavior.
- **Risks:** Some key list entries still `fuzzy` or empty (`Match`), and this file carries many behavior-critical explanatory tooltips where mistranslation can cause destructive configs.
- **Study notes:** High-value target for QA: mode semantics (“Apply now”, “Force temporarily”, “Do not affect”) and focus-stealing policy descriptions.

## `sources/desktop/kwin/po/ja/kcm_kwintabbox.po`
- **Purpose:** Localization for Alt+Tab/task switcher KCM and layout preview utility.
- **Important symbols/config:** `layoutpreview.cpp` demo app names and preview options; extensive `main.ui` options for filtering/sorting/screen targeting/visualization.
- **Dependencies/integration:** Hooks to tabbox backend and shortcut settings.
- **Risks:** Multiple untranslated strings (empty `msgstr`) and fuzzy entries (“Peek at Desktop”, “Get New Task Switcher Styles…”), causing mixed-language UX.
- **Study notes:** Align “Peek at Desktop” phrasing with other KWin modules.

## `sources/desktop/kwin/po/ja/kcm_kwinxwayland.po`
- **Purpose:** Localization for Legacy X11 (XWayland) security/compatibility policy KCM.
- **Important symbols/config:** Security-tier radio options for keystroke listening, mouse-button listening, and pointer/keyboard control permissions.
- **Dependencies/integration:** UI reflects XWayland trust model and app-allowlist management.
- **Risks:** At least one untranslated tooltip (`Do not allow %1...`); this is security-sensitive wording, so incompleteness is high impact.
- **Study notes:** Confirm consistency of “moderate/high/least secure” language to avoid misconfiguration.

## `sources/desktop/kwin/po/ja/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard KCM behavior.
- **Important symbols/config:** Backend “None/Do not use” in C++; QML selector for trigger policy (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies/integration:** Integrates with input method startup/visibility policy.
- **Risks:** Several untranslated strings and fuzzy label for selector; POT (2026-05-16) much newer than PO revision (2023-12-18).
- **Study notes:** Needs refresh pass; current user-facing policy options likely appear in English.

## `sources/desktop/kwin/po/ja/kcmkwincommon.po`
- **Purpose:** Shared localization for KWin effects categorization and scripted config errors.
- **Important symbols/config:** Effect category labels (`Accessibility`, `Appearance`, etc.); `genericscriptedconfig.cpp` error messages.
- **Dependencies/integration:** Reused by multiple KWin KCM/effects UIs.
- **Risks:** One untranslated error (`Error loading widget from %1: %2`), reducing diagnostics quality.
- **Study notes:** Small file, low effort/high value cleanup candidate.

## `sources/desktop/kwin/po/ja/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen-edge and touch-edge trigger KCM.
- **Important symbols/config:** Action list (`Peek at Desktop`, `Overview`, `Grid`, switchers), delays/cooldowns, barriers, tiling trigger ranges.
- **Dependencies/integration:** Uses both pointer edge and touch swipe configs (`main.ui`, `touch.ui`, `main.cpp`, `touch.cpp`).
- **Risks:** Several fuzzy updates replacing “cursor” with “pointer”; terminology drift can create inconsistency in JP docs/UI.
- **Study notes:** Verify accessibility wording and barrier explanations on multi-monitor setups.

## `sources/desktop/kwin/po/ja/kcmkwm.po`
- **Purpose:** Localization for core window behavior KCM (focus policy, mouse/titlebar actions, movement/snap, advanced, PiP).
- **Important symbols/config:** Extensive `.ui` matrices for click/wheel actions, focus stealing prevention, placement policy, snap zones, PiP corner/margin.
- **Dependencies/integration:** Central integration with KWin window management policies and shortcut/action mappings.
- **Risks:** Large surface with mixed legacy/new strings; some fuzzy entries and several untranslated PiP-related strings.
- **Study notes:** Prioritize QA on high-consequence settings text (focus policy, placement, desktop activation behavior).

## `sources/desktop/kwin/po/ja/kwin.po`
- **Purpose:** Main Japanese catalog for KWin runtime, helpers, plugins, debug console, CLI options, and rule schemas.
- **Important symbols/config:** Massive coverage across backends, compositor, input, plugins, `useractions.cpp`, rulebook `.kcfg`, Wayland/XWayland options, diagnostics.
- **Dependencies/integration:** Core catalog consumed throughout KWin process and helper binaries (`killer`, `dialoghelper`), plus many effect plugins.
- **Risks:** Many empty/untranslated strings and fuzzy entries in newly added Wayland/security/debug areas; security prompts and failure diagnostics may show English/mixed output. Also includes behavior-critical text for forced fullscreen/border warnings.
- **Study notes:** Highest-priority file for ongoing localization QA; focus first on security prompts, crash/error paths, and command/help text used in support/debug workflows.

