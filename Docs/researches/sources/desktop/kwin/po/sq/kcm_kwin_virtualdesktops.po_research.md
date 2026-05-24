# Research: sources/desktop/kwin/po/sq/kcm_kwin_virtualdesktops.po

Source group: `group-011165-3aaa52c1ca0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/sq/kcm_kwin_virtualdesktops.po`
- **Purpose:** Albanian (`sq`) localization catalog for the KWin Virtual Desktops KCM (settings module).
- **Important symbols/configuration:** Standard PO header (`Language: sq`, `Plural-Forms: nplurals=2; plural=n != 1;`), translator metadata, many `msgctxt` UI contexts, pluralized `Desktop %1`, and strings tied to `desktopsmodel.cpp` plus `ui/main.qml`.
- **Dependencies:** KDE i18n/gettext pipeline; source strings from C++/QML in KWin’s virtual desktop settings UI.
- **Integration role:** Provides end-user labels/tooltips/errors for virtual desktop layout, rename/add/remove, wrap navigation, per-screen switching, switching animation/OSD, and compositor error reporting.
- **Risks:** Very old revision date vs recent POT; many empty `msgstr` and fuzzy entries imply English fallback and inconsistent Albanian UX; compositor error strings are untranslated, weakening troubleshooting clarity.
- **Study notes:** Prioritize completion of empty strings and fuzzy entries, then validate plural handling for numbered desktop labels and terminology consistency (`Desktop` vs localized equivalents).

## FILE: `sources/desktop/kwin/po/sq/kcm_kwindecoration.po`
- **Purpose:** Albanian localization for KWin window decoration configuration and related helper CLI messaging.
- **Important symbols/configuration:** Strings cover titlebar buttons (`buttonsmodel.cpp`), border-size labels (`utils.cpp`), KCM/QML UI (`ui/*.qml`), and `kwin-applywindowdecoration.cpp` command/help/error text.
- **Dependencies:** KWin decoration subsystem, Aurorae theme resolution flow, KCM UI components, and KDE localization runtime.
- **Integration role:** Localizes decoration theme selection, titlebar button editing, border sizing, and “Get New…”/theme management flows.
- **Risks:** Many untranslated/fuzzy strings; stale translation metadata; high chance of mixed-language UI in core personalization paths. Some long operational/error messages remain untranslated, reducing CLI usability.
- **Study notes:** Audit action labels first (button names/options), then CLI diagnostics. Keep terminology consistent across “window menu/application menu/on all desktops/keep above-below/hide from screenshots.”

## FILE: `sources/desktop/kwin/po/sq/kcm_kwinrules.po`
- **Purpose:** Albanian localization for KWin Window Rules editor (per-window/per-app behavior rules).
- **Important symbols/configuration:** Extensive rule semantics in `optionsmodel.cpp` (`Apply initially`, `Force`, `Remember`, `Do not affect`, etc.), `rulesmodel.cpp` property taxonomy (matching, size/position, arrangement, appearance), and QML editor/import/export UI.
- **Dependencies:** KWin rules engine models (`kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`) and QML front-end (`ui/*.qml`).
- **Integration role:** Supplies all user-facing text for creating, matching, applying, exporting/importing, and validating rules that alter window behavior.
- **Risks:** High semantic risk: mistranslation of policy verbs can change user intent (e.g., `Force` vs `Apply now`). Many empty/fuzzy entries and old revision increase chance of incorrect or fallback behavior descriptions.
- **Study notes:** Validate correctness of policy-mode wording before completeness; prioritize warnings/tooltips explaining geometry/focus/opacity side effects; verify pluralized selection messages.

## FILE: `sources/desktop/kwin/po/sq/kcmkwinscreenedges.po`
- **Purpose:** Albanian localization for screen-edge/corner and touch-edge gesture actions in KWin.
- **Important symbols/configuration:** Action list in `main.cpp`/`touch.cpp` (`No Action`, `Peek at Desktop`, `Present Windows`, `Overview`, switcher toggles), plus `main.ui`/`touch.ui` settings for delays, edge behavior, tiling triggers, and corner/edge barriers.
- **Dependencies:** KWin edge activation and gesture handling plus UI forms (`.ui`) for settings.
- **Integration role:** Localizes how users configure hot-corners, edge-triggered desktop switching, activation/reactivation delays, and multi-screen pointer barriers.
- **Risks:** Many untranslated strings; stale translator metadata (`FULL NAME <EMAIL@ADDRESS>` placeholder) suggests low maintenance. Misunderstood timing/distance settings (`ms`, `px`, `%`) can lead to poor UX.
- **Study notes:** Prioritize translation of action names and behavior toggles, then tooltip text explaining barriers and trigger timing.

## FILE: `sources/desktop/kwin/po/sq/kcmkwm.po`
- **Purpose:** Albanian localization for KWin window behavior/options KCM (focus, titlebar/window actions, movement, advanced, PiP).
- **Important symbols/configuration:** Large `.ui`-driven option surface (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) and tab labels from `main.cpp`; includes focus policies, focus-stealing levels, click/wheel bindings, snapping zones, and desktop activation behavior.
- **Dependencies:** KWin configuration keys (`kcfg_*`) bound to UI controls and policy descriptions (`windows.cpp` explanations).
- **Integration role:** Translates core window-management behavior settings users tune globally.
- **Risks:** Old revision vs new POT; many fuzzy/blank items can produce mixed-language controls and potentially confusing policy descriptions; some legacy translations appear semantically weak for technical terms.
- **Study notes:** Verify consistency of action verbs (`Activate`, `Raise`, `Lower`, `Move`, `Resize`) and focus-policy descriptions, because these directly affect user mental model.

## FILE: `sources/desktop/kwin/po/sq/kwin.po`
- **Purpose:** Main Albanian translation catalog for KWin runtime, helpers, debug UI, effects/plugins, command-line options, user actions, and rule schema labels.
- **Important symbols/configuration:** Very broad coverage: backend/runtime errors, `debug_console.*`, helper dialogs (`killer`, `dialoghelper`), Wayland/Xwayland options (`main_wayland.cpp`), plugins (overview/windowview/screencast/etc.), user action menu/shortcuts (`useractions.cpp`), virtual desktop actions, and rule config labels (`rulesettings.kcfg`, `rulebooksettingsbase.kcfg`).
- **Dependencies:** Nearly all KWin subsystems (compositor/backends/input/effects/plugins/session/rules) and KDE i18n infrastructure.
- **Integration role:** Primary localization layer for KWin UX and diagnostics; affects both interactive UI and operational error/reporting text.
- **Risks:** Extremely stale translation date relative to POT; many untranslated new strings imply heavy English fallback; broad scope means translation gaps impact debugging, accessibility prompts, privacy/screenshot controls, and safety-critical dialogs (terminate app, fullscreen/border warnings).
- **Study notes:** Triage by impact: error dialogs, destructive actions, privacy/security prompts, then high-frequency UI (window menu/actions), then deep debug/effect configuration strings.

