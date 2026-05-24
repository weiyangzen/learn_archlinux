# Research: sources/desktop/kwin/po/pt/kcm_kwin_virtualdesktops.po

Source group: `group-011108-b47b5c9031d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/pt/kcm_kwin_effects.po`
- Purpose: Portuguese localization for KWin Effects KCM UI (effect metadata, configure actions, filter options, “Get New…” flow).
- Important symbols/configuration: Header metadata (`POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms`), QML-bound keys from `ui/Effect.qml` and `ui/main.qml`, plus obsolete historical strings (`#~`).
- Dependencies: KDE i18n/KI18n loading of msgid/msgstr pairs; upstream QML/C++ source keys must stay stable.
- Integration role: User-facing strings in System Settings > Desktop Effects.
- Risks: Uses ASCII `...` in some entries while others use ellipsis style elsewhere; obsolete strings indicate churn and possible terminology drift across versions.
- Study notes: Small, focused PO; good candidate for terminology consistency checks across other KWin KCMs.

## FILE: `sources/desktop/kwin/po/pt/kcm_kwin_scripts.po`
- Purpose: Portuguese localization for KWin Scripts KCM (install/import/delete script workflows).
- Important symbols/configuration: Messages tied to `module.cpp` import/uninstall status and `ui/main.qml` actions; contextual placeholders (`%1`) for errors/script names.
- Dependencies: Script installer backend and QML frontend; gettext context (`msgctxt`) for disambiguation.
- Integration role: Controls script lifecycle UX in KWin settings.
- Risks: Mix of “…” and “...”; install failure/success wording depends on correct placeholder substitution.
- Study notes: Core path coverage is good (import, uninstall, marketplace button); minimal untranslated surface in active entries.

## FILE: `sources/desktop/kwin/po/pt/kcm_kwin_virtualdesktops.po`
- Purpose: Localization for Virtual Desktops KCM (layout, naming, navigation, animation/OSD toggles).
- Important symbols/configuration: Pluralized desktop naming, compositor error messages, row/desktop controls, and conflict warning for external changes.
- Dependencies: `desktopsmodel.cpp` backend state/errors and `ui/main.qml` controls.
- Integration role: Bridges compositor desktop model with user configuration UI.
- Risks: At least one untranslated active string (`"Switch desktops independently for each screen"` has empty `msgstr`); PO revision predates POT date, so new keys may be missing/stale.
- Study notes: High-value file for concurrency/state wording because it exposes overwrite warnings and compositor failure paths.

## FILE: `sources/desktop/kwin/po/pt/kcm_kwindecoration.po`
- Purpose: Localization for Window Decoration KCM and related CLI helper (`kwin-applywindowdecoration`).
- Important symbols/configuration: Titlebar button labels, border-size names, “hide from screenshots/recordings” feature strings, and CLI diagnostics for theme resolution/apply/listing.
- Dependencies: QML UI files, decoration model/backend C++ files, and command-line utility output.
- Integration role: Covers both GUI customization and scriptable theme application UX.
- Risks: Multiple `fuzzy` entries and empty translations for newer privacy-related strings; one source string references “pointer theme” in decoration utility output, suggesting potential upstream text inconsistency.
- Study notes: Large surface area; prioritize fuzzies and privacy feature terminology normalization.

## FILE: `sources/desktop/kwin/po/pt/kcm_kwinrules.po`
- Purpose: Localization for Window Rules KCM (rule creation, matching criteria, property enforcement modes, import/export).
- Important symbols/configuration: Extensive rule taxonomy in `rulesmodel.cpp`, action semantics in `optionsmodel.cpp` (“Apply now”, “Remember”, “Force”), and editor UI strings in QML.
- Dependencies: Rule model backend, property detection tooling, and QML editors/dialogs.
- Integration role: Central advanced policy layer for per-window/per-app behavior overrides in KWin.
- Risks: Several `fuzzy` and untranslated active entries (`Match`, `Has parent window`, privacy-hide string); very large file increases regression chance when upstream adds properties.
- Study notes: Treat as high-maintenance PO; changes here directly affect advanced-user correctness and clarity.

## FILE: `sources/desktop/kwin/po/pt/kcm_kwintabbox.po`
- Purpose: Localization for Task Switcher (Alt+Tab/tabbox) KCM and preview tooling.
- Important symbols/configuration: Switching mode/filter/sort options, shortcut labels, visualization controls, preview app names (`Dolphin`, `Konqueror`, etc.), and new delay/screen-placement options.
- Dependencies: `main.ui`, `layoutpreview.cpp`, `shortcutsettings.cpp`, plus effect integration.
- Integration role: Configures window switcher behavior and presentation across desktop contexts.
- Risks: Multiple untranslated active entries (e.g., `Enable the window list effect`, `Delay`, `Show on screen`) and fuzzy screen-choice entries; PO revision predates POT.
- Study notes: Validate new UX knobs (delay and target screen) first, since they affect discoverability and behavior comprehension.

## FILE: `sources/desktop/kwin/po/pt/kcm_kwinxwayland.po`
- Purpose: Localization for XWayland legacy-app security/compatibility policy UI.
- Important symbols/configuration: Granular options for keystroke listening, mouse-button listening, and pointer/keyboard control permissions; strong risk-warning copy.
- Dependencies: QML policy UI and backend permission list/state for allowed applications.
- Integration role: User-facing control plane balancing compatibility with X11 apps vs Wayland security posture.
- Risks: Several fuzzy/untranslated entries in newly introduced “allowed apps” subflow; mistranslation here can cause unsafe choices.
- Study notes: Security-critical wording file; prioritize precision and consistency of risk severity language.

## FILE: `sources/desktop/kwin/po/pt/kcm_virtualkeyboard.po`
- Purpose: Localization for Virtual Keyboard KCM selection and auto-show behavior.
- Important symbols/configuration: Backend “None” option and QML selector with trigger modes (`Never`, touch/tablet/mouse combinations).
- Dependencies: Virtual keyboard provider enumeration in C++ and QML settings UI.
- Integration role: Controls when on-screen keyboard appears in Wayland session UX.
- Risks: Active untranslated entries and one fuzzy selector label; behavior-mode ambiguity can confuse users.
- Study notes: Small file with high usability impact on touch workflows; quick-win translation target.

## FILE: `sources/desktop/kwin/po/pt/kcmkwincommon.po`
- Purpose: Shared Portuguese strings for common KWin KCM components (effect categories, scripted config loader errors).
- Important symbols/configuration: Category headers in `effectsmodel.cpp` and metadata/file existence/error diagnostics in `genericscriptedconfig.cpp`.
- Dependencies: Shared models used by multiple KWin KCMs; package metadata (`metadata.json`) contract.
- Integration role: Reusable localization base across effects/config modules.
- Risks: One active untranslated error (`Error loading widget from %1: %2`), which may degrade troubleshooting.
- Study notes: Small but cross-cutting; errors here propagate to many modules.

## FILE: `sources/desktop/kwin/po/pt/kcmkwinscreenedges.po`
- Purpose: Localization for Screen Edges/Touch Edges KCM (hot corners/edges, gestures, barriers, delays).
- Important symbols/configuration: Action catalog (`Peek`, `Overview`, `Grid`, window switching toggles), edge behavior config, cooldown/activation timings, barrier tooltips.
- Dependencies: `main.cpp`, `touch.cpp`, and `main.ui`/`touch.ui`.
- Integration role: Maps pointer/touch edge gestures to global shell/window-manager actions.
- Risks: Some fuzzy terminology migrations (“cursor” -> “pointer”) may leave mixed wording; subtle text inaccuracies can mislead multi-monitor barrier behavior.
- Study notes: Behavior-heavy UI; translation should be validated with actual edge-trigger semantics.

## FILE: `sources/desktop/kwin/po/pt/kcmkwm.po`
- Purpose: Localization for Window Behavior KCM (focus, titlebar/window actions, movement/snap, advanced placement, PiP behavior).
- Important symbols/configuration: Large set of action enumerations across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, plus explanatory policy text in `windows.cpp`.
- Dependencies: KCM config keys (`kcfg_*`) tied to KWin behavior engine; Qt Designer `.ui` forms.
- Integration role: Primary global policy UI for window management interaction model.
- Risks: Very high complexity and density; inconsistent terminology or option mapping can cause behavioral misconfiguration; legacy obsolete block is extensive and can confuse maintenance.
- Study notes: Most active strings are translated; best audit target is consistency across repeated action verbs and focus-policy descriptions.

