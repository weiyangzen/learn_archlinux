# Research: sources/desktop/kwin/po/eu/kcm_kwin_virtualdesktops.po

Source group: `group-011005-f49369eed00f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/eu/kcm_animations.po`
- **Purpose:** Basque localization for KWin’s Animations KCM (global animation speed and per-effect toggles).
- **Important symbols/config:** UI keys from `ui/main.qml` and `ui/AnimationComboBox.qml` (`Global animation speed`, `Instant`, per-animation list labels, `Configure…` tooltips).
- **Dependencies:** KWin KCM QML UI, KDE i18n (`kde-format`, `kde-kuit-format`), runtime animation/effect metadata.
- **Integration role:** Supplies Basque strings for animation settings shown in System Settings.
- **Risks:** No obvious missing active translations; GTK caveat tooltip is long and semantically sensitive.
- **Study notes:** Verify terminology consistency for speed levels (`Slow`/`Instant`) across other KCMs.

### `sources/desktop/kwin/po/eu/kcm_kwin_effects.po`
- **Purpose:** Basque localization for desktop effects management KCM.
- **Important symbols/config:** `Get New…`, `Configure Filter`, `Exclude unsupported effects`, effect author/license tooltip.
- **Dependencies:** `ui/main.qml`, `ui/Effect.qml`, KNewStuff (“Get New…”) flow.
- **Integration role:** User-facing strings for browsing/configuring effect plugins.
- **Risks:** Mostly clean; many obsolete (`#~`) historical strings indicate UI churn.
- **Study notes:** Check if “Get New…” wording aligns with other KCM modules for consistency.

### `sources/desktop/kwin/po/eu/kcm_kwin_scripts.po`
- **Purpose:** Basque localization for KWin Scripts KCM (import/install/remove scripts).
- **Important symbols/config:** `module.cpp` import/uninstall success/error messages, `Install from File…`, `Get New…`, `Delete…`.
- **Dependencies:** Script package importer (`*.kwinscript`), QML frontend, KWin script manager backend.
- **Integration role:** Bridges script package operations to localized UI and error reporting.
- **Risks:** Error placeholders (`%1`) must remain intact; mistranslation can hide backend failure context.
- **Study notes:** Validate punctuation/ellipsis style consistency with other modules.

### `sources/desktop/kwin/po/eu/kcm_kwin_virtualdesktops.po`
- **Purpose:** Basque localization for virtual desktop layout/navigation KCM.
- **Important symbols/config:** desktop naming/plurals, compositor connection/save errors, rows/layout controls, switching animation/OSD options.
- **Dependencies:** `desktopsmodel.cpp`, `ui/main.qml`, compositor IPC/state sync.
- **Integration role:** Localized control surface for desktop count, naming, wrapping, per-screen behavior.
- **Risks:** One active untranslated entry (`Switch desktops independently for each screen` has empty `msgstr`).
- **Study notes:** Prioritize filling untranslated active entries; verify conflict warning wording clarity.

### `sources/desktop/kwin/po/eu/kcm_kwindecoration.po`
- **Purpose:** Basque localization for window decoration/theme and titlebar button KCM.
- **Important symbols/config:** button labels from `declarative-plugin/buttonsmodel.cpp`, border-size labels, titlebar button options, CLI helper messages (`kwin-applywindowdecoration.cpp`).
- **Dependencies:** KWin decoration themes (Aurorae), declarative plugin models, settings persistence.
- **Integration role:** Localizes both GUI KCM and command-line apply tool feedback.
- **Risks:** Active fuzzy entries and semantic mismatch (`pointer theme` string in window-decoration tool context) suggest potential upstream string or translation drift; some new privacy-button strings are unfinished.
- **Study notes:** Review fuzzy entries first; validate whether “pointer theme” source text is intentional.

### `sources/desktop/kwin/po/eu/kcm_kwinrules.po`
- **Purpose:** Basque localization for per-window/per-app rule engine KCM.
- **Important symbols/config:** match strategies (`Exact`, `Substring`, `Regex`), apply modes (`Apply initially`, `Force`, `Remember`), extensive rule property taxonomy from `rulesmodel.cpp`.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editors/import-export (`*.kwinrule`).
- **Integration role:** Critical localization for advanced policy editing and diagnostics.
- **Risks:** Multiple active fuzzy/untranslated strings (`Match`, `Has parent window`, `Hide from screenshots and screen recordings`); high-impact because these affect rule semantics.
- **Study notes:** Treat this file as high-priority QA due to dense technical wording and many placeholders/tooltips.

### `sources/desktop/kwin/po/eu/kcm_kwintabbox.po`
- **Purpose:** Basque localization for Alt+Tab/task switcher behavior and visualization KCM.
- **Important symbols/config:** switching modes, window filters, shortcut labels, visualization delay, screen selection (`Active screen`/`Primary screen`).
- **Dependencies:** `layoutpreview.cpp`, `shortcutsettings.cpp`, `main.ui`, effect integration.
- **Integration role:** Localized configuration for both primary and alternative tabbox profiles.
- **Risks:** Active untranslated/fuzzy strings around “Show on screen” and screen choice options.
- **Study notes:** Validate new multi-screen wording and ensure shortcut action names remain distinct.

### `sources/desktop/kwin/po/eu/kcm_kwinxwayland.po`
- **Purpose:** Basque localization for XWayland security/compatibility controls.
- **Important symbols/config:** keystroke-listening policy levels, mouse-button listening, pointer/keyboard control permissions, “Allowed apps” list UI.
- **Dependencies:** `ui/main.qml`, XWayland permission model, app allowlist management.
- **Integration role:** Exposes sensitive security policy tradeoffs to end users in localized form.
- **Risks:** Several active fuzzy/untranslated entries in high-stakes security text; misunderstandings here can cause unsafe configuration.
- **Study notes:** Prioritize exactness of risk language and allowed-app semantics.

### `sources/desktop/kwin/po/eu/kcm_virtualkeyboard.po`
- **Purpose:** Basque localization for virtual keyboard KCM.
- **Important symbols/config:** provider selector (`None`) and display-trigger policy (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`, virtual keyboard backend/providers.
- **Integration role:** Controls when/how virtual keyboard appears in session.
- **Risks:** PO revision is old (2021) vs POT 2026; active fuzzy and untranslated new options indicate stale translation coverage.
- **Study notes:** Full refresh needed against current POT to avoid mixed-language UI.

### `sources/desktop/kwin/po/eu/kcmkwincommon.po`
- **Purpose:** Shared Basque localization for common KWin KCM components (notably effects categories and scripted config errors).
- **Important symbols/config:** effect category headers (`Accessibility`, `Window Management`, etc.), generic scripted-config errors (`metadata.json` checks).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`, shared KCM libraries.
- **Integration role:** Reused string pool across multiple KWin modules.
- **Risks:** Low; concise but foundational strings, so terminology drift propagates widely.
- **Study notes:** Keep category naming synchronized with effect KCM and animations KCM.

### `sources/desktop/kwin/po/eu/kcmkwinscreenedges.po`
- **Purpose:** Basque localization for active screen edges/corners and touch-edge gestures.
- **Important symbols/config:** edge actions (`Peek at Desktop`, `KRunner`, `Overview`, `Grid`), activation delay/cooldown, edge/corner barrier settings.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`, KWin edge-action dispatcher.
- **Integration role:** Localized UX for edge-triggered navigation and window-management actions.
- **Risks:** Active fuzzy entries around pointer/cursor terminology; wording precision matters for accessibility/usability.
- **Study notes:** Normalize “cursor/pointer” terminology across this and other pointer-related KCMs.

### `sources/desktop/kwin/po/eu/kcmkwm.po`
- **Purpose:** Basque localization for core window behavior KCM (focus, titlebar/window actions, movement snapping, advanced placement, PiP).
- **Important symbols/config:** large action matrices (`left/middle/right click`, wheel actions), focus policies and stealing prevention levels, snap zone pixel configs, maximize-button behavior.
- **Dependencies:** Multiple UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `advanced.ui`, `moving.ui`, `pip.ui`) and explanatory logic in `windows.cpp`.
- **Integration role:** Central localized control plane for KWin interaction model.
- **Risks:** Very high complexity and dense explanatory text; even small translation ambiguity can alter user understanding of behavior/security/focus interactions.
- **Study notes:** Do targeted review of policy descriptions (`focus`, `activation`, `stealing prevention`) and ensure option labels match backend behavior exactly.

