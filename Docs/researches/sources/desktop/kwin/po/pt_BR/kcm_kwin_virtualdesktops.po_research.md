# Research: sources/desktop/kwin/po/pt_BR/kcm_kwin_virtualdesktops.po

Source group: `group-011117-e92215217124`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/pt_BR/kcm_animations.po`
- **Purpose:** Brazilian Portuguese localization for KWin’s Animations KCM (global animation speed + per-effect animation selectors).
- **Important symbols/config:** `msgctxt` usage is significant (`"Animation speed"`, tooltip contexts, listbox labels). Includes technical UI strings like GTK limitation note and `Instant` behavior.
- **Dependencies:** Referenced by QML UI (`ui/main.qml`, `ui/AnimationComboBox.qml`), KDE i18n stack (`kde-format`, `kde-kuit-format`), and runtime KCM keys/options.
- **Integration role:** Supplies localized labels/tooltips for animation controls exposed in System Settings.
- **Risks:** Terminology consistency risk (`Instant` vs translated “Instantânea”); long technical tooltip can drift from source semantics.
- **Study notes:** Good file to track context-sensitive translation patterns (`@title:group`, `@label:listbox`, `@info:tooltip`).

### `sources/desktop/kwin/po/pt_BR/kcm_kwin_effects.po`
- **Purpose:** pt_BR localization for Desktop Effects KCM list/filter/config UI.
- **Important symbols/config:** Strings for `Get New…`, filter config, unsupported effect exclusion, and effect metadata (`Author`, `License`).
- **Dependencies:** QML files (`ui/main.qml`, `ui/Effect.qml`) and KDE Get Hot New Stuff entry points.
- **Integration role:** Localizes effects discovery/configuration flow in KWin settings.
- **Risks:** Archived/obsolete translations (`#~`) indicate historical UI churn; maintainers must avoid reviving stale wording.
- **Study notes:** Minimal active string set; useful as a compact example of active vs obsolete PO content.

### `sources/desktop/kwin/po/pt_BR/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM, especially import/uninstall workflows.
- **Important symbols/config:** Error/success message placeholders `%1` are critical; file filter `KWin Script (*.kwinscript)`; actions `Install from File…`, `Delete…`.
- **Dependencies:** C++ backend (`module.cpp`) plus QML (`ui/main.qml`), package installer service.
- **Integration role:** User-facing text for script lifecycle management in System Settings.
- **Risks:** Placeholder safety and newline-preserving error formatting; mistranslation can obscure install failure causes.
- **Study notes:** Strong example of translation tied to transactional operations and exception messaging.

### `sources/desktop/kwin/po/pt_BR/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for virtual desktop layout/behavior configuration.
- **Important symbols/config:** Pluralized desktop naming (`Desktop %1`), compositor error messages, rows/layout, navigation wrap, per-screen switching, animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp` backend state and `ui/main.qml` controls.
- **Integration role:** Bridges compositor-backed desktop model to localized configuration UX.
- **Risks:** Concurrency warning text (“changed outside this settings application”) is semantically important; mistranslation can cause accidental overwrite confusion.
- **Study notes:** Includes both operational errors and high-frequency UI labels; useful for studying plural forms and state warnings.

### `sources/desktop/kwin/po/pt_BR/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration KCM (themes, border sizes, titlebar buttons) and related CLI utility messages.
- **Important symbols/config:** Button names from `buttonsmodel.cpp`; border size names from `utils.cpp`; `kwin-applywindowdecoration.cpp` CLI help/status/errors with `%1/%2`.
- **Dependencies:** QML UI (`Buttons.qml`, `ConfigureTitlebar.qml`, `Themes.qml`, `main.qml`), C++ models/utilities, Aurorae theme resolution.
- **Integration role:** Serves both GUI configuration and command-line apply tool messaging in pt_BR.
- **Risks:** One suspicious source/translation mismatch: success text says “pointer theme” in a window decoration tool context (likely upstream string issue, but translators may propagate confusion).
- **Study notes:** Rich cross-surface localization file (GUI + CLI), high value for end-to-end terminology consistency audits.

### `sources/desktop/kwin/po/pt_BR/kcm_kwinrules.po`
- **Purpose:** Localization for Window Rules KCM (matching, property enforcement, import/export/editing).
- **Important symbols/config:** Extensive rule mode vocabulary (`Apply initially`, `Remember`, `Force temporarily`, etc.), match types (`Exact`, `Regex`), categories (`Size & Position`, `Appearance & Fixes`), and many tooltips with `<nl/>`, `<interface>`, `<shortcut>`.
- **Dependencies:** Backend models (`kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`) and QML editors (`RulesEditor.qml`, `ValueEditor.qml`, `main.qml`).
- **Integration role:** Core localization surface for advanced per-window policy engine.
- **Risks:** Highest placeholder/markup risk in this group due to many rich-text tooltips and policy semantics; mistranslation can change behavioral interpretation.
- **Study notes:** Priority file for QA automation on placeholder parity, HTML/KUIT tag integrity, and policy-term consistency across modules.

### `sources/desktop/kwin/po/pt_BR/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) configuration and preview tooling.
- **Important symbols/config:** Switching modes, window filters (desktop/activity/screen/minimization), shortcut labels, visualization controls, delay/screen targeting.
- **Dependencies:** C++ (`layoutpreview.cpp`, `main.cpp`, `shortcutsettings.cpp`) and Qt Designer UI (`main.ui`).
- **Integration role:** Localized control plane for task switcher behavior and style selection.
- **Risks:** Dense shortcut/action terminology can become inconsistent with global shortcut docs; typo in translation (“A configurações”) suggests minor quality issue.
- **Study notes:** Good candidate for consistency checks against `kcmkwm.po` and `kcm_kwinrules.po` where focus and switching semantics overlap.

### `sources/desktop/kwin/po/pt_BR/kcm_kwinxwayland.po`
- **Purpose:** Localization for XWayland security/compatibility controls (keystroke listening, mouse-button listening, pointer/keyboard control).
- **Important symbols/config:** Security-level option ladders (`Prohibited` → `Always allowed`), explicit risk warnings, “Allowed apps” management, permission-related tooltip text.
- **Dependencies:** QML-only UI (`ui/main.qml`), XWayland permission/control backend.
- **Integration role:** Critical user-facing guidance for high-stakes security settings in mixed Wayland/X11 environments.
- **Risks:** Security wording accuracy is crucial; softened/ambiguous translation could lead to unsafe configuration choices.
- **Study notes:** Treat as high-priority for security language review and plain-language comprehension testing.

### `sources/desktop/kwin/po/pt_BR/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard selection and trigger behavior.
- **Important symbols/config:** Provider choice (`None`) and show policy options (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** C++ (`kcmvirtualkeyboard.cpp`) + QML (`ui/main.qml`).
- **Integration role:** Localizes input-method behavior controls in KWin settings.
- **Risks:** Low complexity; main risk is terminology consistency for touch/tablet phrasing across Plasma modules.
- **Study notes:** Small, clean file useful for baseline PO health checks.

### `sources/desktop/kwin/po/pt_BR/kcmkwincommon.po`
- **Purpose:** Shared localization for common KWin KCM components, especially effects categorization and scripted config errors.
- **Important symbols/config:** Effect category headers (`Accessibility`, `Window Management`, etc.), fallback author string, metadata/packaging load errors.
- **Dependencies:** Shared C++ components (`effectsmodel.cpp`, `genericscriptedconfig.cpp`) reused by multiple KCMs.
- **Integration role:** Foundational string pool that propagates into several KWin configuration modules.
- **Risks:** Because it is shared, wording regressions have broad blast radius; metadata error clarity matters for troubleshooting third-party packages.
- **Study notes:** Central file for cross-module glossary normalization.

### `sources/desktop/kwin/po/pt_BR/kcmkwinscreenedges.po`
- **Purpose:** Localization for active screen edges/corners and touch-edge gesture actions.
- **Important symbols/config:** Action catalog (`No Action`, `KRunner`, `Overview`, `Grid`, window switching toggles), edge/activation delays, corner/edge barrier settings, desktop switching modes.
- **Dependencies:** C++ action mapping (`main.cpp`, `touch.cpp`) and UI forms (`main.ui`, `touch.ui`).
- **Integration role:** Maps localized action names to edge/touch trigger configuration UI.
- **Risks:** Action-label ambiguity can cause user misconfiguration; timing labels must be clear to avoid perceived feature bugs.
- **Study notes:** Useful for studying hardware/multi-screen interaction terminology in pt_BR.

### `sources/desktop/kwin/po/pt_BR/kcmkwm.po`
- **Purpose:** Large localization for general window behavior KCM (focus, titlebar/window actions, movement snapping, advanced placement, PiP).
- **Important symbols/config:** Extensive command matrices for click/middle/right/wheel across active/inactive/titlebar/frame; focus policies; focus stealing levels; placement strategies; snap zones in `px`; virtual desktop activation behavior.
- **Dependencies:** Multiple UI forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus backend description generator (`windows.cpp`, `main.cpp`).
- **Integration role:** Primary UX text layer for KWin behavioral policy controls.
- **Risks:** Very high semantic complexity; many closely related options increase mistranslation risk (especially raise/lower/activate variants and focus policy explanations).
- **Study notes:** Best candidate for structured glossary enforcement and UI screenshot-based linguistic QA due to density and potential user-impact of subtle wording differences.

