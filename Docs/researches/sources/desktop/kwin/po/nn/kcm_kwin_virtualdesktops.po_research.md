# Research: sources/desktop/kwin/po/nn/kcm_kwin_virtualdesktops.po

Source group: `group-011101-1aaa96bd77d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/nn/kcm_animations.po`
- **Purpose:** Norwegian Nynorsk localization for the KWin Animations KCM (global animation speed and per-event desktop animation choices).
- **Important symbols/config:** Strings for speed modes (`Slow`, `Instant`), effect slots (open/close, maximize, minimize, fullscreen, peek, virtual desktop switching), and `Configure…` actions. Tooltip explicitly documents GTK limitation behavior.
- **Dependencies:** `ui/main.qml`, `ui/AnimationComboBox.qml`; KDE i18n context tags (`@info:tooltip`, `@label:listbox`, etc.).
- **Integration role:** Supplies user-facing text for animation controls in System Settings.
- **Risks:** GTK compatibility warning text is nuanced; mistranslation can mislead behavior expectations.
- **Study notes:** Header dates are recent (POT 2026-04-23, PO 2026-04-18), suggesting active maintenance.

## `sources/desktop/kwin/po/nn/kcm_kwin_effects.po`
- **Purpose:** Localization for the Desktop Effects KCM list/filter UI.
- **Important symbols/config:** `Get New…`, `Configure Filter`, `Exclude unsupported effects`, author/license info block, per-effect `Configure…`.
- **Dependencies:** `ui/main.qml`, `ui/Effect.qml`.
- **Integration role:** Enables browsing/installing/configuring KWin effects in NN locale.
- **Risks:** PO is older than POT (PO 2023 vs POT 2025), so likely missing newer strings.
- **Study notes:** Small file footprint implies this KCM’s core UI text may live in shared/common catalogs too.

## `sources/desktop/kwin/po/nn/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM, including import/install/uninstall flows.
- **Important symbols/config:** Import dialog filters (`*.kwinscript`), success/error messages with `%1` placeholders, `Install from File…`, `Get New…`, `Delete…`.
- **Dependencies:** `module.cpp` backend messages + `ui/main.qml`.
- **Integration role:** Covers both UI actions and backend operation feedback.
- **Risks:** Placeholder-bearing errors are operationally critical; translation must preserve line breaks and `%1`.
- **Study notes:** PO (2024-09) is newer than many other files, likely fairly complete for this module.

## `sources/desktop/kwin/po/nn/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM.
- **Important symbols/config:** Desktop naming/plural forms, row layout, add/remove/rename flows, wrap-around navigation, per-screen desktop switching, animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp`, `ui/main.qml`; compositor interaction error messages.
- **Integration role:** Bridges UI with compositor-backed desktop model and save/request error handling.
- **Risks:** Contains `fuzzy` and empty translations (`Cancel rename`, per-screen switching), so partial NN coverage remains.
- **Study notes:** Conflict warning string (“changed outside this settings app”) indicates concurrent state-management concerns worth tracing in model logic.

## `sources/desktop/kwin/po/nn/kcm_kwindecoration.po`
- **Purpose:** Localization for Window Decorations KCM and `kwin-applywindowdecoration` CLI tool.
- **Important symbols/config:** Titlebar button names, border-size labels, theme apply/list/resolve errors, titlebar button configuration options including screenshot-hiding button.
- **Dependencies:** `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, `ui/*.qml`, `utils.cpp`.
- **Integration role:** Covers both settings UI and command-line theme application workflow.
- **Risks:** Several new privacy-related strings are untranslated; one string appears semantically inconsistent in source (“pointer theme” in window decoration tool message), potentially upstream issue.
- **Study notes:** Useful file for mapping decoration UX + CLI behavior together.

## `sources/desktop/kwin/po/nn/kcm_kwinrules.po`
- **Purpose:** Localization for per-window/per-app rules editor (matching + policy enforcement).
- **Important symbols/config:** Match modes (`Unimportant`, `Exact match`, regex), apply modes (`Apply initially/now`, `Remember`, `Force`, etc.), large property matrix (geometry, focus, stacking, shortcuts, compositing, adaptive sync, tearing, capture hiding).
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, `ui/*.qml`.
- **Integration role:** Textual layer for KWin’s most complex policy engine UI.
- **Risks:** High semantic density; mistranslation can change user understanding of rule precedence and scope. Some fuzzy/untranslated entries (`Window tag`, `Has parent window`, etc.).
- **Study notes:** Strong companion to `rulesettings.kcfg` entries in `kwin.po` for end-to-end rule semantics.

## `sources/desktop/kwin/po/nn/kcm_kwintabbox.po`
- **Purpose:** Localization for Alt+Tab/task switcher KCM and preview utility.
- **Important symbols/config:** Switching mode/scope filters, shortcuts labels, visualization options, delay, screen selection (`Active screen`, `Primary screen`), “Peek at Desktop” entry.
- **Dependencies:** `main.ui`, `main.cpp`, `layoutpreview.cpp`, `shortcutsettings.cpp`.
- **Integration role:** Configures both main and alternative tabbox profiles and their keybindings.
- **Risks:** Many untranslated/fuzzy strings in newer options; incomplete NN experience likely in newer UI areas.
- **Study notes:** Includes test/preview-oriented strings (“interactive preview”), indicating standalone preview path worth examining.

## `sources/desktop/kwin/po/nn/kcm_kwinxwayland.po`
- **Purpose:** Localization for Legacy X11 app support/security policy page under Wayland.
- **Important symbols/config:** Keystroke listening levels, mouse-button listening, pointer/keyboard control permissions, allowed-app list UI, explicit security tradeoff warnings.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** User-facing policy surface for XWayland trust and capability restrictions.
- **Risks:** Many currently untranslated NN strings; this is high-impact security messaging where clarity is critical.
- **Study notes:** This file is a key source for understanding KWin’s X11 compatibility vs security model in UI terms.

## `sources/desktop/kwin/po/nn/kcm_virtualkeyboard.po`
- **Purpose:** Localization for Virtual Keyboard KCM.
- **Important symbols/config:** “None” backend option, “Do not use any virtual keyboard,” visibility policy selector (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`.
- **Integration role:** Controls invocation policy for on-screen keyboard in session UX.
- **Risks:** PO revision is very old (2022) vs POT 2026; multiple new strings untranslated/fuzzy.
- **Study notes:** Good indicator of UI evolution toward modality-based auto-show policies.

## `sources/desktop/kwin/po/nn/kcmkwincommon.po`
- **Purpose:** Shared/common KWin KCM localization (notably effect categories and scripted config loader errors).
- **Important symbols/config:** Effect category headers (Accessibility, Appearance, Focus, etc.), package metadata/file existence errors, widget load failure.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Common string pool reused by multiple effect/config modules.
- **Risks:** Critical diagnostics (`metadata.json` missing/invalid) must remain precise; one untranslated load-error string remains.
- **Study notes:** Useful “glue” catalog to map shared effect taxonomy.

## `sources/desktop/kwin/po/nn/kcmkwinscreenedges.po`
- **Purpose:** Localization for Screen Edges and touch-edge gesture KCM.
- **Important symbols/config:** Edge/corner actions (`Peek at Desktop`, `Present Windows`, `Overview`, etc.), activation/reactivation delays, desktop-switch-on-edge modes, corner/edge barrier settings, quarter-tiling trigger zone.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** User controls for hot corners, edge triggers, and multi-monitor pointer barriers.
- **Risks:** Several fuzzy updates (`pointer` wording shifts) and nuanced explanatory tooltips could drift from behavior.
- **Study notes:** Comments reference KDE feature context, useful for historical behavior rationale.

## `sources/desktop/kwin/po/nn/kcmkwm.po`
- **Purpose:** Localization for classic Window Behavior KCM (focus, actions, movement/snap, advanced, PiP).
- **Important symbols/config:** Large action matrix for clicks/wheel/modifier combinations, focus policy/prevention levels, snap zones, maximize button behaviors, virtual desktop activation behavior, PiP corner/margin.
- **Dependencies:** `actions.ui`, `mouse.ui`, `focus.ui`, `advanced.ui`, `moving.ui`, `pip.ui`, `main.cpp`, `windows.cpp`.
- **Integration role:** Central UX configuration surface for window interaction policy.
- **Risks:** Dense option set; translation inaccuracies can alter user mental model. Some newly added strings untranslated/fuzzy.
- **Study notes:** `windows.cpp` explanatory prose is effectively embedded documentation for focus policies.

## `sources/desktop/kwin/po/nn/kwin.po`
- **Purpose:** Main Norwegian Nynorsk catalog for core KWin runtime, plugins, helper tools, debug console, rule schema labels, and many KCM/plugin UIs.
- **Important symbols/config:**  
  - Core runtime/status/errors (Wayland/X11 backends, compositor resets, ICC profile validation, output management validation).  
  - Input/debug console event taxonomy (pointer, keyboard, touch, tablet, gestures, hardware switches).  
  - User actions and shortcuts (window menu operations, tiling, desktop/screen moves).  
  - Plugin config strings (blur, overview, screencast, translucency, trackmouse, etc.).  
  - Rulebook schema labels (`rulesettings.kcfg`, `rulebooksettingsbase.kcfg`).
- **Dependencies:** Broad coverage across `core/*`, `wayland/*`, `plugins/*`, `tabbox/*`, `helpers/*`, `useractions.cpp`, `virtualdesktops.cpp`, and `.ui/.qml/.kcfg` files.
- **Integration role:** Primary localization layer spanning both runtime behavior and configuration surfaces.
- **Risks:** Very large attack surface for localization drift; contains many fuzzy/untranslated newer strings (notably security/output-management/tablet updates). Placeholder correctness and technical terminology are high-risk areas.
- **Study notes:** Best anchor file for cross-cutting source research; pair with module-specific `.po` files to separate shared/core vs KCM-local strings.

