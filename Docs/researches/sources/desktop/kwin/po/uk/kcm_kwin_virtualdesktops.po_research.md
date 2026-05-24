# Research: sources/desktop/kwin/po/uk/kcm_kwin_virtualdesktops.po

Source group: `group-011207-c505907001ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/desktop/kwin/po/uk/kcm_animations.po
- **Purpose:** Ukrainian localization for the KWin Animations KCM (`ui/AnimationComboBox.qml`, `ui/main.qml`), including global animation speed and per-effect controls.
- **Important symbols/config:** `Global animation speed`, speed presets (`Slow`, `Instant`), grouped effect labels (`Window open/close`, `Virtual desktop switching`), and reusable `Configure…` tooltips.
- **Dependencies:** Tied to QML UI ids/strings and KDE i18n context markers (`kde-format`, `kde-kuit-format`, `msgctxt`).
- **Integration role:** Provides runtime text for Plasma System Settings animation pages; context labels help disambiguate identical English source strings.
- **Risks:** GTK limitation tooltip is policy-sensitive and must stay semantically exact; any source string drift in QML can invalidate translations.
- **Study notes:** PO revision (2025-04-25) is older than POT creation (2026-04-23), so untranslated/new upstream strings are likely.

## sources/desktop/kwin/po/uk/kcm_kwin_effects.po
- **Purpose:** Localization for the Desktop Effects KCM list/filter UI.
- **Important symbols/config:** Effect metadata display (`Author`, `License`), actions (`Get New…`, `Configure Filter`, unsupported-effect filtering).
- **Dependencies:** `ui/Effect.qml`, `ui/main.qml`; KDE Get New Stuff flow implied by `Get New…`.
- **Integration role:** Localizes effect browsing and management surface; supports discoverability of downloadable effects.
- **Risks:** PO revision (2023) is much older than POT (2025), increasing stale/missing translation risk.
- **Study notes:** Many `#~` obsolete entries show historical UI evolution (legacy descriptions/search/internal effects).

## sources/desktop/kwin/po/uk/kcm_kwin_scripts.po
- **Purpose:** Ukrainian strings for KWin Scripts KCM, including script import/install/delete flows.
- **Important symbols/config:** File chooser filters (`*.kwinscript`), install success/failure messages with `%1` placeholders, UI actions (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** `module.cpp` backend status/error reporting and QML frontend actions.
- **Integration role:** Bridges script package lifecycle UX with backend installer service feedback.
- **Risks:** Placeholder integrity is critical (`%1` error/script name); mistranslation can obscure operational failures.
- **Study notes:** Active content is compact; legacy module-description strings are now obsolete.

## sources/desktop/kwin/po/uk/kcm_kwin_virtualdesktops.po
- **Purpose:** Localization for virtual desktop layout/configuration KCM.
- **Important symbols/config:** Row count, add/rename/remove desktop actions, wrap-around navigation, per-screen switching, animation/OSD toggles, compositor error messages.
- **Dependencies:** `desktopsmodel.cpp` runtime/compositor interaction errors and `ui/main.qml` controls.
- **Integration role:** User-facing text for desktop topology management and conflict warning when external changes occur.
- **Risks:** Error strings must remain precise for support/debug; plural forms for `Desktop %1` and `%1 ms` formatting must stay correct.
- **Study notes:** PO and POT dates both 2026-04-14 suggest this file is relatively current.

## sources/desktop/kwin/po/uk/kcm_kwindecoration.po
- **Purpose:** Large localization surface for window decoration KCM and `kwin-applywindowdecoration` CLI tool messaging.
- **Important symbols/config:** Titlebar button taxonomy (`Minimize`, `Keep above`, `Hide from screenshots...`), border-size labels, theme selection/apply/listing messages, titlebar behavior options.
- **Dependencies:** QML (`Buttons.qml`, `ConfigureTitlebar.qml`, `main.qml`), C++ utils/model files, and CLI utility text.
- **Integration role:** Covers both GUI configuration and command-line theme application feedback in one translation domain.
- **Risks:** One string appears semantically inconsistent in source context (`Successfully applied the pointer theme...` inside window decoration tool), which can confuse users/translators; extensive legacy `#~` content increases maintenance load.
- **Study notes:** Strong example of mixed frontend/backend/CLI i18n in a single PO.

## sources/desktop/kwin/po/uk/kcm_kwinrules.po
- **Purpose:** Localization for the Window Rules editor (matching criteria + per-property enforcement policies).
- **Important symbols/config:** Matching modes (`Exact`, `Substring`, `Regular expression`), enforcement policies (`Apply initially`, `Remember`, `Force temporarily`), property groups (`Size & Position`, `Appearance & Fixes`, etc.), import/export UI.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, and QML editor components (`RulesEditor.qml`, `ValueEditor.qml`).
- **Integration role:** Critical UX layer for advanced per-window behavior automation and diagnostics.
- **Risks:** Very high complexity and many nuanced tooltips; mistranslation can cause destructive behavior (over-broad matching, focus/input capture misunderstandings). Placeholder/plural accuracy is essential.
- **Study notes:** Good file for domain modeling: it exposes KWin’s rule ontology, match strategy, and action semantics.

## sources/desktop/kwin/po/uk/kcm_kwintabbox.po
- **Purpose:** Localization for task switcher (Alt+Tab/tabbox) configuration and preview tooling.
- **Important symbols/config:** Main vs alternative switcher profiles, content/filter/sort options, shortcut labels, visualization settings (`Delay`, `Active screen`/`Primary screen`), preview app names.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Connects UI preferences to tabbox behavior and effect selection.
- **Risks:** Some reverse-direction strings look potentially inconsistent (`Reverse` labels translated as “зв. порядок” in a few shortcut entries), worth QA verification.
- **Study notes:** Mix of QWidget `.ui` and C++-driven text (not pure QML).

## sources/desktop/kwin/po/uk/kcm_kwinxwayland.po
- **Purpose:** Localization for XWayland security/compatibility settings around input monitoring and control permissions.
- **Important symbols/config:** Security-tiered radio options for keystroke listening, mouse button listening, pointer/keyboard control, and allowed-apps management dialog.
- **Dependencies:** `ui/main.qml` with `kde-kuit-format` usage tips/warnings.
- **Integration role:** Exposes high-impact security policy decisions for legacy X11 app compatibility under Wayland.
- **Risks:** Security warning language must remain explicit and unambiguous; mistranslation could lead to unsafe configuration choices.
- **Study notes:** Strong policy UI: text itself conveys threat model and trust assumptions.

## sources/desktop/kwin/po/uk/kcm_virtualkeyboard.po
- **Purpose:** Localization for selecting and triggering virtual keyboard behavior.
- **Important symbols/config:** Provider selection with explicit `None`, and visibility policy modes (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`.
- **Integration role:** Small but central settings bridge between input device context and virtual keyboard activation.
- **Risks:** Option wording must clearly communicate trigger conditions; ambiguity can produce unexpected on-screen keyboard behavior.
- **Study notes:** Minimal file, mostly selector labels and policy options.

## sources/desktop/kwin/po/uk/kcmkwincommon.po
- **Purpose:** Shared localization for common KWin KCM pieces, especially desktop effects categorization and scripted config loader errors.
- **Important symbols/config:** Effect category headers (`Accessibility`, `Window Management`, etc.) and scripted package validation errors (`metadata.json` missing/invalid).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Reused by multiple KWin configuration modules for consistent category naming and error reporting.
- **Risks:** Generic loader errors are support-critical; incorrect wording weakens diagnostics for third-party effect packages.
- **Study notes:** Acts as cross-module vocabulary anchor.

## sources/desktop/kwin/po/uk/kcmkwinscreenedges.po
- **Purpose:** Localization for active screen edge/corner and touch-edge gesture actions.
- **Important symbols/config:** Action catalog (`Peek at Desktop`, `Present Windows`, `Overview`, `Grid`), edge behavior toggles, activation/reactivation delays, corner/edge barriers, tiling triggers.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** User-facing layer for spatial gesture/action mapping in multi-monitor setups.
- **Risks:** Terminology consistency is important across mouse and touch paths; barrier settings are subtle and prone to misunderstanding.
- **Study notes:** Useful for studying how KWin exposes compositor actions as edge-triggered affordances.

## sources/desktop/kwin/po/uk/kcmkwm.po
- **Purpose:** Comprehensive localization for Window Behavior KCM (focus, titlebar/window actions, movement/snapping, advanced policy, PiP).
- **Important symbols/config:** Focus policies, focus stealing levels, click/wheel action matrices for active/inactive/titlebar/frame contexts, snap zones, placement policies, virtual desktop activation behavior.
- **Dependencies:** Multiple `.ui` forms (`actions.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `mouse.ui`, `pip.ui`) plus explanatory strings in `windows.cpp` and tab setup in `main.cpp`.
- **Integration role:** Central behavior-configuration surface for KWin interaction model; many settings map directly to window-manager core behavior.
- **Risks:** Very high semantic density; mistranslation can invert behavior expectations (focus model, activation, move/resize gestures). Also large obsolete tail indicates long-term migration history.
- **Study notes:** Best candidate for cross-checking terminology consistency with `kcm_kwinrules.po` (shared concepts: focus stealing, placement, desktops).

