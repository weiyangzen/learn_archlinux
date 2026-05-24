# Research: sources/desktop/kwin/po/ia/kcm_kwin_virtualdesktops.po

Source group: `group-011035-5acdbf80c7fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ia/kcm_animations.po`
- **Purpose:** Interlingua localization for the KWin Animations KCM UI (global animation speed + per-effect toggles).
- **Important symbols/config:** `msgctxt` is used heavily (`@info:tooltip`, `@label:listbox`, `Animation speed`) to disambiguate reused source strings; includes HTML-like KUIT tags (`<interface>`).
- **Dependencies:** References QML UI keys from `ui/AnimationComboBox.qml` and `ui/main.qml`; depends on KDE i18n/gettext PO loading.
- **Integration role:** Supplies user-visible labels/tooltips for animation controls in System Settings.
- **Risks:** Tag/spacing fidelity issues in translated KUIT-rich strings can break formatting or look inconsistent; several wording/typo artifacts suggest QA need.
- **Study notes:** Check plural/header health and verify consistency of terms for “Instant”, “Configure…”, and desktop-effect labels across other KWin KCM POs.

## `sources/desktop/kwin/po/ia/kcm_kwin_effects.po`
- **Purpose:** Interlingua translations for KWin Desktop Effects KCM list/filter/config UI.
- **Important symbols/config:** Contains effect metadata string (`Author: %1\nLicense: %2`), “Get New…” action, and unsupported-effect filter label; many legacy entries are obsolete (`#~`).
- **Dependencies:** `ui/Effect.qml`, `ui/main.qml`; KDE formatting contexts.
- **Integration role:** Localizes effect browsing/configuration workflow and KNewStuff entry-point label.
- **Risks:** `PO-Revision-Date` (2023) lags POT (2025), increasing chance of stale/missing quality updates.
- **Study notes:** Compare active entries vs obsolete block to identify UI/feature churn in effects KCM.

## `sources/desktop/kwin/po/ia/kcm_kwin_scripts.po`
- **Purpose:** Interlingua localization for KWin Scripts KCM (import/install/remove scripts).
- **Important symbols/config:** C++-sourced operational messages include file filter `*.kwinscript`, import success/failure placeholders `%1`, uninstall error text.
- **Dependencies:** `module.cpp` + `ui/main.qml`; runtime install service error propagation into `%1`.
- **Integration role:** Localizes script management UX and actionable error messages.
- **Risks:** Error strings are user-critical; mistranslation/ambiguity can hinder troubleshooting.
- **Study notes:** Validate placeholder safety and punctuation around multiline error text.

## `sources/desktop/kwin/po/ia/kcm_kwin_virtualdesktops.po`
- **Purpose:** Interlingua translations for Virtual Desktops KCM (rows, naming, switching behavior, animation/OSD).
- **Important symbols/config:** Includes pluralized desktop naming (`Desktop %1`), compositor error messages, conflict warning for out-of-band changes.
- **Dependencies:** `desktopsmodel.cpp` and `ui/main.qml`; plural forms and KWin compositor communication status.
- **Integration role:** User-facing text for desktop layout editing and behavior toggles.
- **Risks:** Operational warnings/errors must remain precise; mistranslation can mislead when compositor sync fails.
- **Study notes:** Good candidate to track behavior evolution (many obsolete historical entries retained as `#~`).

## `sources/desktop/kwin/po/ia/kcm_kwindecoration.po`
- **Purpose:** Interlingua localization for Window Decorations KCM and `kwin-applywindowdecoration` CLI text.
- **Important symbols/config:** Broad surface: titlebar button names, border-size labels, “Get New…”, titlebar button configuration, and CLI status/errors for theme resolution/application.
- **Dependencies:** Mixed C++/QML sources: `buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, `ui/*.qml`, `utils.cpp`.
- **Integration role:** Central translation layer for both GUI decoration settings and command-line theme application feedback.
- **Risks:** High string volume + mixed contexts increase consistency risk; several apparent typos/casing artifacts in translated text.
- **Study notes:** Review translation consistency for security/privacy-facing button (“Hide from screenshots and screen recordings”) across this and rules/XWayland modules.

## `sources/desktop/kwin/po/ia/kcm_kwinrules.po`
- **Purpose:** Interlingua localization for the Window Rules KCM (matching rules, properties, import/export, editor UI).
- **Important symbols/config:** Large taxonomy of rule properties and enforcement modes (`Apply initially`, `Force`, `Remember`, etc.), detailed KUIT tooltips, placeholders and plural strings.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editors/dialog loaders.
- **Integration role:** Provides language for advanced per-window behavior policy authoring and diagnostics.
- **Risks:** Semantics-heavy strings: small translation drift can change perceived rule behavior; many technical tooltips require exactness.
- **Study notes:** Map property groups (“Window matching”, “Size & Position”, “Appearance & Fixes”) to underlying rules engine behavior during deeper source study.

## `sources/desktop/kwin/po/ia/kcm_kwintabbox.po`
- **Purpose:** Interlingua translations for Task Switcher/Tabbox configuration and preview tooling.
- **Important symbols/config:** Covers preview tool arguments, filtering/sorting settings, shortcuts, visualization and delay controls; includes named example apps/desktops.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Localizes both KCM settings and preview utility UX around Alt+Tab behavior.
- **Risks:** Dense settings matrix can confuse users if labels are inconsistent; some strings have minor orthographic issues.
- **Study notes:** Distinguish “Main” vs “Alternative” profiles and corresponding shortcut groups during follow-up code review.

## `sources/desktop/kwin/po/ia/kcm_kwinxwayland.po`
- **Purpose:** Interlingua localization for XWayland security/compatibility policy KCM.
- **Important symbols/config:** Security-tiered options for keystroke listening, mouse button listening, and pointer/keyboard control permissions; strong risk warnings.
- **Dependencies:** `ui/main.qml`, KUIT-rich explanatory text, allowed-apps list UI.
- **Integration role:** Communicates security tradeoffs for legacy X11 behavior under Wayland.
- **Risks:** High-stakes wording; any ambiguity can cause unsafe user choices. Translation currently shows spacing/word-join artifacts in warning text.
- **Study notes:** Prioritize linguistic QA of warning severity and option gradation (“Prohibited” -> “Always allowed”).

## `sources/desktop/kwin/po/ia/kcm_virtualkeyboard.po`
- **Purpose:** Interlingua localization for Virtual Keyboard KCM selection/auto-show behavior.
- **Important symbols/config:** Minimal set: keyboard provider “None”, disable description, and display trigger modes (`Never`, touch/tablet/mouse combinations).
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`.
- **Integration role:** Text for virtual keyboard policy selector in KWin settings.
- **Risks:** Small file but UX-critical mode labels; mistranslation could invert expected behavior.
- **Study notes:** Verify consistency of “None/Never” terminology with other modules.

## `sources/desktop/kwin/po/ia/kcmkwincommon.po`
- **Purpose:** Shared Interlingua strings for common KWin KCM components (effect categories, generic scripted config errors).
- **Important symbols/config:** Effect category headers and generic package/widget loading error messages (`metadata.json` validation, missing path errors).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Reused localization substrate across multiple KWin settings modules.
- **Risks:** Shared file magnifies impact of translation defects; error text clarity is important for plugin/debug flows.
- **Study notes:** Track where these categories/errors are surfaced in downstream KCMs for consistency checks.

## `sources/desktop/kwin/po/ia/kcmkwinscreenedges.po`
- **Purpose:** Interlingua localization for Screen Edges/Corners actions (mouse + touch triggers, delays, barriers, desktop switching).
- **Important symbols/config:** Action list enum-like labels (`No Action`, `Peek at Desktop`, `Overview`, etc.), edge/corner behavior settings, cooldown/delay units, barrier controls.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Provides text for mapping edge gestures/corners to KWin actions and tuning trigger behavior.
- **Risks:** Terminology consistency matters across mouse/touch paths; repeated strings must remain aligned.
- **Study notes:** Compare available action set with tabbox/overview modules to understand cross-KCM feature exposure.

## `sources/desktop/kwin/po/ia/kcmkwm.po`
- **Purpose:** Interlingua localization for core Window Behavior KCM (focus policy, titlebar/window mouse actions, movement/snap, advanced placement, PiP).
- **Important symbols/config:** Very large configuration vocabulary: focus models, raise/lower semantics, modifier-key action maps, snap zones (`px`), multi-tab KCM labels, descriptive policy help text.
- **Dependencies:** Multiple UI forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) and `main.cpp`, `windows.cpp`.
- **Integration role:** Primary localization for fundamental KWin interaction behavior settings.
- **Risks:** High complexity and many near-duplicate action labels increase inconsistency risk; policy descriptions are long and semantically dense.
- **Study notes:** For deeper study, build a matrix of action enums shared between `actions.ui` and `mouse.ui` to verify translation parity and user mental model coherence.

