# Research: sources/desktop/kwin/po/de/kcm_kwin_virtualdesktops.po

Source group: `group-010980-9d2f8b2a6a83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/de/kcm_animations.po`
- **Purpose:** German localization for the KWin Animations KCM (global animation speed + per-effect animation selectors).
- **Important symbols/config:** Strings for `ui/main.qml` and `AnimationComboBox.qml`; key options include `None`, `Slow`, `Instant`, grouped effect labels, and GTK limitation tooltip.
- **Dependencies:** KDE i18n (`kde-format`, `kde-kuit-format`), QML UI IDs referenced in source comments.
- **Integration role:** Supplies user-facing labels/tooltips in System Settings for animation behavior and effect configuration entry points.
- **Risks/study notes:** Cross-toolkit behavior caveat is explicitly exposed (GTK duration mismatch); translation quality here directly affects user expectation of performance/animation behavior.

### `sources/desktop/kwin/po/de/kcm_kwin_effects.po`
- **Purpose:** German strings for desktop effects management KCM.
- **Important symbols/config:** Effect metadata display (`Author`, `License`), `Configure…`, `Get New…`, filter options like “Exclude unsupported effects”.
- **Dependencies:** QML files (`ui/Effect.qml`, `ui/main.qml`), KDE formatting contexts.
- **Integration role:** Localizes browsing/filtering/configuration flow for installed/downloadable KWin effects.
- **Risks/study notes:** Contains many obsolete (`#~`) entries; active vs obsolete drift should be monitored during upstream string churn.

### `sources/desktop/kwin/po/de/kcm_kwin_scripts.po`
- **Purpose:** Localization for KWin Scripts KCM and script import/uninstall status messages.
- **Important symbols/config:** `module.cpp` strings for import dialog filter (`*.kwinscript`), success/failure notifications, delete/install/get-new actions in QML.
- **Dependencies:** C++ backend messaging + QML buttons/actions.
- **Integration role:** User feedback for script lifecycle operations (import/remove/install from file/store).
- **Risks/study notes:** Error placeholders (`%1`) must stay intact; mistranslation here can obscure operational errors.

### `sources/desktop/kwin/po/de/kcm_kwin_virtualdesktops.po`
- **Purpose:** German localization for virtual desktop layout/navigation KCM.
- **Important symbols/config:** Desktop naming plural forms, compositor error messages, rows/add/rename/remove controls, wrap-around navigation, per-screen switching, animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp` runtime errors + `ui/main.qml` controls.
- **Integration role:** Localizes both configuration UI and backend failure states when talking to compositor.
- **Risks/study notes:** Concurrency warning (“changed outside this settings app”) is critical UX text; clarity is important to avoid accidental overwrite.

### `sources/desktop/kwin/po/de/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration/theme and titlebar button configuration.
- **Important symbols/config:** Button model names (minimize/maximize/close/keep above/below/etc.), border size labels, “Configure Titlebar Buttons…”, CLI tool (`kwin-applywindowdecoration.cpp`) status/errors.
- **Dependencies:** C++ models/tools (`buttonsmodel.cpp`, `utils.cpp`, CLI helper) + QML pages.
- **Integration role:** Covers both GUI customization and command-line application of decoration themes in active session.
- **Risks/study notes:** Includes sensitive UI wording for privacy-related button (“Hide from screenshots and screen recordings”); consistency with other KCMs matters.

### `sources/desktop/kwin/po/de/kcm_kwinrules.po`
- **Purpose:** Localization for advanced per-window/per-app rule engine KCM.
- **Important symbols/config:** Extensive rule property taxonomy in `rulesmodel.cpp` (matching, size/position, arrangement/access, appearance/fixes), apply modes in `optionsmodel.cpp` (`Apply initially`, `Force`, `Remember`, etc.), import/export workflow.
- **Dependencies:** C++ models + QML editors (`RulesEditor.qml`, `ValueEditor.qml`, `OptionsComboBox.qml`).
- **Integration role:** Provides language layer for complex policy authoring and window property detection.
- **Risks/study notes:** High semantic density and many tooltips; small translation errors can alter perceived rule semantics. Placeholder integrity and category consistency are critical.

### `sources/desktop/kwin/po/de/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) configuration and preview.
- **Important symbols/config:** Switching modes (recent/stacking), filters (desktop/activity/screen/minimization), shortcuts, visualization options, preview helper CLI text.
- **Dependencies:** `main.ui`, `main.cpp`, `layoutpreview.cpp`, `shortcutsettings.cpp`.
- **Integration role:** Localizes behavior, filtering, and effect/layout selection for primary and alternative switchers.
- **Risks/study notes:** Depends on focus policy interactions (warning text in `main.cpp`); misleading translation could cause user confusion about disabled behavior.

### `sources/desktop/kwin/po/de/kcm_kwinxwayland.po`
- **Purpose:** Localization for XWayland security/compatibility policy KCM.
- **Important symbols/config:** Security-level radio options for keystroke listening, mouse button listening, pointer/keyboard control permissions, allowed-app management UI.
- **Dependencies:** QML-only UI (`ui/main.qml`) with rich `kde-kuit-format` usage tips.
- **Integration role:** Communicates security trade-offs for legacy X11 app compatibility under Wayland.
- **Risks/study notes:** High-stakes wording (password theft/control takeover warnings). Accuracy and tone are security-relevant.

### `sources/desktop/kwin/po/de/kcm_virtualkeyboard.po`
- **Purpose:** Localization for selecting virtual keyboard and activation mode.
- **Important symbols/config:** `None`, “Do not use any virtual keyboard”, display policy selector (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp` backend options + QML selector.
- **Integration role:** User-facing policy text for when on-screen keyboard appears.
- **Risks/study notes:** One active string has empty German translation (`With Touch, Tablet, and Mouse`), indicating a likely untranslated entry in current PO.

### `sources/desktop/kwin/po/de/kcmkwincommon.po`
- **Purpose:** Shared localization for common KWin KCM pieces, especially desktop effects categorization and scripted config errors.
- **Important symbols/config:** Effect category headers (Accessibility, Appearance, etc.), generic scripted config failures (`metadata.json` missing, widget load errors).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Central vocabulary reused across multiple KWin settings modules/effects UIs.
- **Risks/study notes:** Shared file means regressions propagate broadly; consistency with module-specific wording is important.

### `sources/desktop/kwin/po/de/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen edges/corners and touch-edge gesture actions.
- **Important symbols/config:** Action catalog (`No Action`, `Peek at Desktop`, `Overview`, `Grid`, window switching variants), edge behavior toggles (activation delay, cooldown, corner/edge barriers, desktop switching policy).
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Localizes both mouse-corner triggers and touch swipe edge actions in KWin behavior settings.
- **Risks/study notes:** Terms describing edge/corner barriers directly impact discoverability in multi-monitor setups; precise wording needed for spatial concepts.

### `sources/desktop/kwin/po/de/kcmkwm.po`
- **Purpose:** Large localization catalog for general window behavior KCM (focus, titlebar actions, mouse actions, movement/snapping, advanced placement, PiP behavior).
- **Important symbols/config:**  
  - Focus policies and prevention levels (`Click to focus`, `Focus follows mouse`, `Extreme`, etc.).  
  - Mouse/button action matrices for active/inactive/titlebar/frame and modifier combinations.  
  - Snap zones (`BorderSnapZone`, `WindowSnapZone`, `CenterSnapZone`), placement modes, desktop activation policy, PiP corner/margin.
- **Dependencies:** Multiple UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `advanced.ui`, `moving.ui`, `pip.ui`) + explanatory runtime text in `windows.cpp`.
- **Integration role:** Core user-visible language for most window-manager interaction behavior in Plasma.
- **Risks/study notes:** Very high complexity and legacy baggage (`#~` obsolete blocks). Semantics-heavy help text means mistranslation can effectively change user mental model of focus/raise policies.

