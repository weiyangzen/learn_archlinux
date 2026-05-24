# Research: sources/desktop/kwin/po/it/kcm_kwin_virtualdesktops.po

Source group: `group-011048-3d1634fcbe4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/it/kcm_animations.po`
- **Purpose:** Italian localization for the KWin Animations KCM (global animation speed and desktop animation effect selectors).
- **Important symbols/configuration:** `ui/main.qml` strings for `Slow`/`Instant`, per-effect list labels (open/close, maximize, minimize, fullscreen, peek, virtual desktop switching), and `Configure…` tooltips; `msgctxt` is used heavily to disambiguate UI semantics.
- **Dependencies:** QML UI (`ui/AnimationComboBox.qml`, `ui/main.qml`), KDE i18n/kuit markup (`<interface>` tags in tooltips).
- **Integration role:** User-facing text layer for animation policy controls in Plasma System Settings.
- **Risks:** `PO-Revision-Date` (2025-04-28) is older than `POT-Creation-Date` (2026-04-23), so newer source strings may be untranslated; tooltip wording about GTK behavior must stay technically precise.
- **Study notes:** Check runtime rendering of KUIT-tagged tooltip text and verify no context collisions for repeated generic labels like “Configure…”.

## `sources/desktop/kwin/po/it/kcm_kwin_effects.po`
- **Purpose:** Italian localization for the Desktop Effects list/configuration KCM.
- **Important symbols/configuration:** Effect metadata display (`Author`, `License`), `Get New…`, filter controls (`Configure Filter`, `Exclude unsupported effects`).
- **Dependencies:** QML (`ui/Effect.qml`, `ui/main.qml`), likely KNewStuff flow for downloading effects.
- **Integration role:** Enables discover/configure/install workflow text for effect management.
- **Risks:** Significant staleness (`PO-Revision-Date` 2023-06-10 vs POT 2025-11-17); many obsolete `#~` entries indicate UI churn and potential missing active translations.
- **Study notes:** Prioritize diffing active POT entries against this PO for untranslated/misaligned strings.

## `sources/desktop/kwin/po/it/kcm_kwin_scripts.po`
- **Purpose:** Italian localization for KWin Scripts management/import KCM.
- **Important symbols/configuration:** File import UI (`Import KWin Script`, `KWin Script (*.kwinscript)`), success/failure notifications with `%1`, actions (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** C++ module (`module.cpp`) interacting with script install/uninstall service; QML front-end.
- **Integration role:** Localized user interaction for script package lifecycle.
- **Risks:** Placeholder correctness is critical (`%1` error text and script name); stale risk is moderate (PO 2024 vs POT 2025).
- **Study notes:** Validate newline-preserving error messages and ensure installer-service failures remain readable in Italian.

## `sources/desktop/kwin/po/it/kcm_kwin_virtualdesktops.po`
- **Purpose:** Italian localization for Virtual Desktops configuration KCM.
- **Important symbols/configuration:** Desktop naming/plurals (`Desktop %1`), compositor error messages, row/grid management, rename flow, wrap-around navigation, per-screen switching, animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp` + `ui/main.qml`; direct compositor interaction surfaced through localized errors.
- **Integration role:** User-visible layer for desktop count/layout/navigation behavior.
- **Risks:** Overwrite warning text is high-impact and must remain unambiguous; dynamic placeholders (`%1`, `%1 ms`) must match formatting.
- **Study notes:** This file is relatively current (PO 2026-04-29 vs POT 2026-04-14), so it is a good baseline for contemporary terminology.

## `sources/desktop/kwin/po/it/kcm_kwindecoration.po`
- **Purpose:** Italian localization for Window Decorations KCM plus CLI helper messages.
- **Important symbols/configuration:** Titlebar button labels (`Window menu`, `Keep above`, `Hide from screenshots...`), border size names, theme selection/configuration, `kwin-applywindowdecoration` CLI diagnostics.
- **Dependencies:** C++ (`buttonsmodel.cpp`, `kcm.cpp`, `utils.cpp`, `kwin-applywindowdecoration.cpp`) + QML UI.
- **Integration role:** Shared text for interactive KCM and command-line decoration-theme application.
- **Risks:** CLI diagnostics must stay exact for scriptability; one string mentions “pointer theme” in a window-decoration context, worth source-level verification for semantic mismatch.
- **Study notes:** Large legacy `#~` history shows long-term migration from older UI paradigms; current active set is up-to-date (POT/PO both 2026-05-14).

## `sources/desktop/kwin/po/it/kcm_kwinrules.po`
- **Purpose:** Italian localization for advanced per-window rule editor/import-export KCM.
- **Important symbols/configuration:** Matching modes (`Exact`, `Substring`, `Regex`), rule application policies (`Apply initially`, `Remember`, `Force`, etc.), extensive property taxonomy (size/position, arrangement, appearance, focus, compositing/layering), and explanatory tooltips.
- **Dependencies:** Core models (`kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`) + QML editor/dialog components.
- **Integration role:** Critical UX surface for KWin rule engine semantics and safety warnings.
- **Risks:** One active untranslated entry detected: `rulesmodel.cpp:738` (“Hide from screenshots and screen recordings”) has empty `msgstr`; broad-scope warnings (e.g., “Unimportant” window class) are safety-relevant and must be clear.
- **Study notes:** Because of complexity, this file is a key reference for understanding KWin rule behavior without reading code first.

## `sources/desktop/kwin/po/it/kcm_kwintabbox.po`
- **Purpose:** Italian localization for task/window switcher (Alt+Tab/tabbox) configuration.
- **Important symbols/configuration:** Main vs Alternative switcher profiles, content/filtering controls (desktop/activity/screen/minimization), delay/display screen options, and switcher shortcut labels.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `shortcutsettings.cpp`, and `main.ui`; integrates with desktop effects for highlighting behavior.
- **Integration role:** Text layer for controlling window navigation UX and associated shortcuts.
- **Risks:** Behavior depends on focus policy (explicit warning present), so mistranslation can cause misconfiguration; many historical `#~` entries imply prior feature reshaping.
- **Study notes:** Current and coherent (PO 2026-04-23 vs POT 2026-04-14); good file for tracing switcher terminology consistency.

## `sources/desktop/kwin/po/it/kcm_kwinxwayland.po`
- **Purpose:** Italian localization for XWayland security/compatibility policy KCM.
- **Important symbols/configuration:** Granular keystroke-listening levels, mouse-button listening, pointer/keyboard control permissions, allowed-apps list, and explicit security warnings.
- **Dependencies:** QML UI (`ui/main.qml`) and permission model for legacy X11 behavior under Wayland.
- **Integration role:** Communicates high-stakes security tradeoffs to end users.
- **Risks:** Misleading wording could cause insecure configurations; file includes strong caution text that must remain prominent and precise.
- **Study notes:** Close to current POT (PO 2026-04-30 vs POT 2026-05-05), suitable for security UX terminology review.

## `sources/desktop/kwin/po/it/kcm_virtualkeyboard.po`
- **Purpose:** Italian localization for virtual keyboard selection/activation policy KCM.
- **Important symbols/configuration:** Provider disable option (`None`, `Do not use any virtual keyboard`) and new display-trigger modes (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp` + QML selector in `ui/main.qml`.
- **Integration role:** Controls when on-screen keyboard appears across input-device contexts.
- **Risks:** This file is stale (`PO-Revision-Date` 2021-04-29 vs POT 2026-05-16); active fuzzy/untranslated content exists (new mode strings have empty Italian `msgstr`).
- **Study notes:** High-priority candidate for translation refresh due to user-visible incomplete localization.

## `sources/desktop/kwin/po/it/kcmkwincommon.po`
- **Purpose:** Shared Italian localization for common KWin effects/category infrastructure.
- **Important symbols/configuration:** Effect category headers (`Accessibility`, `Appearance`, `Focus`, etc.), generic scripted-config loader errors (`metadata.json` missing/invalid, widget load failure).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Common vocabulary and error reporting reused by multiple KWin effects-related KCM surfaces.
- **Risks:** Error strings are diagnostic-critical; placeholders `%1/%2` must remain intact.
- **Study notes:** Small but foundational file; current enough (PO 2026-03-17 vs POT 2026-03-27).

## `sources/desktop/kwin/po/it/kcmkwinscreenedges.po`
- **Purpose:** Italian localization for active screen edges/corners and touch-edge gesture actions.
- **Important symbols/configuration:** Action catalog (`No Action`, `Peek at Desktop`, `KRunner`, `Overview`, `Grid`, window switching toggles), edge-trigger delays/cooldowns, quarter-tiling ratio, corner/edge barrier controls for multi-monitor setups.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** User-facing configuration for edge-triggered workspace/navigation behavior.
- **Risks:** Poorly translated timing/barrier labels can cause accidental triggers or degraded multi-screen ergonomics.
- **Study notes:** Good source to map gesture-trigger terminology reused across KWin and Plasma shell components.

## `sources/desktop/kwin/po/it/kcmkwm.po`
- **Purpose:** Italian localization for broad Window Behavior KCM (focus, titlebar actions, window actions, movement, advanced, picture-in-picture).
- **Important symbols/configuration:** Extensive action matrices for click/middle/right/wheel with active/inactive windows, modifier-key mappings (`Meta`/`Alt`), placement/focus-stealing policies, snap-zone and PiP corner/margin settings, and detailed focus-policy descriptions from `windows.cpp`.
- **Dependencies:** Multiple UI forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) + `main.cpp` and helper logic.
- **Integration role:** Central localization for core KWin interaction model and default behavior explanations.
- **Risks:** Very high complexity and semantic density; translation drift can alter user understanding of behavior-critical options. PO (2025-08-03) lags POT (2026-05-12), so missing/changed strings are likely.
- **Study notes:** This is the primary text corpus for understanding KWin’s interaction policy surface; useful for cross-checking consistency with `kcm_kwinrules.po` and `kcm_kwintabbox.po`.

