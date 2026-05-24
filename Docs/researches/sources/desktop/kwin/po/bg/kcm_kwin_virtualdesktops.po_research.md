# Research: sources/desktop/kwin/po/bg/kcm_kwin_virtualdesktops.po

Source group: `group-010957-4f8de00e4512`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/bg/kcm_animations.po`
- **Purpose:** Bulgarian localization for the KWin Animations KCM (global animation speed + per-effect animation selectors).
- **Important symbols/config:** `Global animation speed`, `Slow`/`Instant`, per-effect labels (`Window open/close`, `maximize`, `minimize`, `full screen`, `Peek at desktop`, `Virtual desktop switching`), `Configure…`.
- **Dependencies:** Strings map to `ui/main.qml` and `ui/AnimationComboBox.qml`; uses KDE i18n contexts (`@label:listbox`, `@info:tooltip`, etc.) and KUIT markup (`<interface>`).
- **Integration role:** Provides runtime UI text for Bulgarian users in System Settings → Desktop effects/animations area.
- **Risks:** Translation quality issue visible in `Превклчване` typo; GTK caveat text is complex and easy to drift from source semantics.
- **Study notes:** Header shows newer POT date than PO revision; good candidate for sync/review pass.

## `sources/desktop/kwin/po/bg/kcm_kwin_effects.po`
- **Purpose:** Bulgarian strings for KWin Effects KCM list/filter UI.
- **Important symbols/config:** `Get New…`, `Configure Filter`, `Exclude unsupported effects`, effect metadata text `Author: %1 / License: %2`.
- **Dependencies:** `ui/main.qml`, `ui/Effect.qml`; KDE Store integration implied by `Get New…`.
- **Integration role:** Localizes effects browsing/management workflow in settings.
- **Risks:** Small file but central actions; wording consistency with other KCMs (`Configure…`) should be maintained.
- **Study notes:** Minimal surface area; low maintenance cost.

## `sources/desktop/kwin/po/bg/kcm_kwin_scripts.po`
- **Purpose:** Localization for managing KWin scripts (install/import/delete).
- **Important symbols/config:** `Import KWin Script`, file filter `*.kwinscript`, success/error messages with `%1` placeholders, `Install from File…`, `Get New…`, `Delete…`.
- **Dependencies:** C++ backend (`module.cpp`) for import/uninstall status, QML frontend (`ui/main.qml`).
- **Integration role:** Bridges script package operations and user-facing notifications in Bulgarian.
- **Risks:** Placeholder-bearing error strings must remain structurally correct; mistranslation can obscure operational failures.
- **Study notes:** Good example of mixed backend/frontend localization in one PO.

## `sources/desktop/kwin/po/bg/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (layout, naming, switching behavior).
- **Important symbols/config:** Desktop naming plural form (`Desktop %1`), rows control, add/rename/remove actions, wrap navigation, per-screen switching, animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp` compositor communication errors; `ui/main.qml` settings controls.
- **Integration role:** User-facing text for virtual desktop topology + behavior options.
- **Risks:** One untranslated entry (`Switch desktops independently for each screen` has empty `msgstr`); compositor error strings are critical for troubleshooting.
- **Study notes:** Contains concurrency warning text (“changed outside this settings application”), indicating multi-writer config risk awareness.

## `sources/desktop/kwin/po/bg/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration theme/titlebar button configuration plus CLI tool messaging.
- **Important symbols/config:** Button labels (`Window menu`, `Minimize`, `Hide from screenshots and screen recordings`), titlebar button settings, border size labels, theme apply/list/error messages from `kwin-applywindowdecoration.cpp`.
- **Dependencies:** QML UI (`ui/*.qml`), declarative plugin model (`buttonsmodel.cpp`), utilities (`utils.cpp`), CLI apply tool.
- **Integration role:** Covers both GUI KCM and command-line theme application flow.
- **Risks:** Multiple `#, fuzzy` entries around renamed “Hide from Screenshots and Screen Recordings”; potential semantic drift and outdated Bulgarian phrasing.
- **Study notes:** Broadest scope among these files; includes legacy/obsolete string for old “screencast” wording.

## `sources/desktop/kwin/po/bg/kcm_kwinrules.po`
- **Purpose:** Localization for KWin Window Rules editor (matching criteria + property enforcement policies).
- **Important symbols/config:** Matching modes (`Unimportant`, `Exact match`, `Substring match`, `Regular expression`), action policies (`Apply initially`, `Apply now`, `Remember`, `Force`, etc.), large property catalog (geometry, focus, arrangement, appearance).
- **Dependencies:** Backend models (`kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`) and editor QML (`RulesEditor.qml`, `ValueEditor.qml`, `main.qml`).
- **Integration role:** Core language layer for advanced per-window behavior automation.
- **Risks:** Very high complexity; many `%1`, plural forms, and rich KUIT tooltip blocks. Several fuzzy/untranslated entries (`Match`, `Has parent window`, screenshot-hiding string) can degrade UX clarity.
- **Study notes:** This PO is high-priority for QA due to rule semantics being safety/behavior-critical.

## `sources/desktop/kwin/po/bg/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) configuration and preview.
- **Important symbols/config:** Main vs Alternative switcher, filtering by desktops/activities/screens/minimization, shortcut labels, visualization options, delay, target screen (`Active screen`, `Primary screen`).
- **Dependencies:** `main.ui`, `main.cpp`, `layoutpreview.cpp`, `shortcutsettings.cpp`; QML preview path argument support.
- **Integration role:** Controls switcher behavior, data filtering, and interaction shortcuts text.
- **Risks:** New screen-target options include fuzzy entries; incorrect translation here can mislead multi-monitor users.
- **Study notes:** Mixes classic Qt Designer `.ui` strings and runtime preview utility strings.

## `sources/desktop/kwin/po/bg/kcm_kwinxwayland.po`
- **Purpose:** Localization for XWayland security/compatibility policy controls.
- **Important symbols/config:** Keystroke listening levels (`Prohibited` → `Always allowed`), mouse button listening, pointer/keyboard control permissions, allowed-apps list UI.
- **Dependencies:** `ui/main.qml`; heavy KUIT usage (`<nl/>`) for security warnings and explanatory text.
- **Integration role:** Presents high-impact security decisions to end users in localized form.
- **Risks:** Several fuzzy/empty translations in newly added permission-management strings; mistranslation can cause unsafe choices.
- **Study notes:** Security-sensitive text should receive terminology consistency review (“least secure”, “malicious software”, permission prompts).

## `sources/desktop/kwin/po/bg/kcm_virtualkeyboard.po`
- **Purpose:** Localization for virtual keyboard behavior policy in KWin.
- **Important symbols/config:** `None`, `Do not use any virtual keyboard`, selector `Show Virtual Keyboard`, policy options (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`.
- **Integration role:** User-facing policy selection for when the on-screen keyboard appears.
- **Risks:** PO is old (revision 2022) vs newer POT (2026); multiple untranslated/fuzzy strings likely visible in UI.
- **Study notes:** Clear candidate for full refresh due to age gap.

## `sources/desktop/kwin/po/bg/kcmkwincommon.po`
- **Purpose:** Shared/common KWin KCM localization (effect categories + scripted config errors).
- **Important symbols/config:** Effect category headers (`Accessibility`, `Appearance`, `Window Management`, animation categories), generic package metadata/load errors.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Common vocabulary reused across multiple KWin modules, especially effect listing/config loading.
- **Risks:** Error strings must stay precise for debugging missing/invalid `metadata.json`.
- **Study notes:** Small but foundational; terminology consistency here influences multiple UIs.

## `sources/desktop/kwin/po/bg/kcmkwinscreenedges.po`
- **Purpose:** Localization for screen-edge and touch-edge trigger configuration.
- **Important symbols/config:** Edge actions (`No Action`, `Peek at Desktop`, `Overview`, `Grid`, window switching toggles), activation delay/cooldown, corner/edge barriers, desktop switching behavior.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Exposes gesture/hot-edge behavior tuning, including multi-screen pointer barriers.
- **Risks:** Parameterized labels (`%1 - Current Desktop`) and timing units must remain accurate to avoid misconfiguration.
- **Study notes:** Strong overlap with effects/switcher modules; good place to check cross-module wording consistency.

## `sources/desktop/kwin/po/bg/kcmkwm.po`
- **Purpose:** Large localization set for core KWin window behavior KCM (focus, titlebar/window actions, movement/snap, advanced, PiP).
- **Important symbols/config:** Focus policies, focus stealing prevention levels, click/wheel action matrices for active/inactive/titlebar/frame, snap zones in px, virtual desktop activation behavior, maximize button action bindings.
- **Dependencies:** Multiple UI files (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) and helper text in `windows.cpp`.
- **Integration role:** Central user-control surface for window manager interaction model.
- **Risks:** Very high translation density and semantic nuance; incorrect wording can invert behavior understanding (e.g., focus/raise policies). Contains long HTML-formatted help blocks prone to markup/meaning drift.
- **Study notes:** High-value file for regression checks whenever KWin behavior options evolve.

