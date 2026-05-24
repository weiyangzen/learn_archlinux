# Research: sources/desktop/kwin/po/ro/kcm_kwin_virtualdesktops.po

Source group: `group-011128-e926c55571fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ro/kcm_animations.po`
- **Purpose:** Romanian localization for KWin Animations KCM (global animation speed + per-effect selectors).
- **Important symbols/config:** `Global animation speed`, `Slow/Instant`, desktop animation list entries, GTK limitation tooltip, `Configure…`.
- **Dependencies:** QML UI strings from `ui/main.qml`, `AnimationComboBox.qml`; KDE i18n contexts (`@info:tooltip`, `@label:listbox`).
- **Integration role:** Supplies runtime UI text for animation settings in System Settings.
- **Risks:** GTK behavior note is nuanced; mistranslation could mislead users about partial support.
- **Study notes:** Good example of context-heavy strings and KUIT markup (`<interface>`).

## `sources/desktop/kwin/po/ro/kcm_kwin_effects.po`
- **Purpose:** Romanian strings for Desktop Effects KCM listing/filter/configure flows.
- **Important symbols/config:** `Get New…`, `Configure Filter`, `Exclude unsupported effects`, effect metadata format (`Author/License`).
- **Dependencies:** QML files `ui/Effect.qml`, `ui/main.qml`; KNewStuff-related action text.
- **Integration role:** Localizes effects browser/management screen.
- **Risks:** `PO-Revision-Date` (2024) lags POT (2025), so coverage drift is possible.
- **Study notes:** Contains many obsolete (`#~`) entries showing UI evolution.

## `sources/desktop/kwin/po/ro/kcm_kwin_scripts.po`
- **Purpose:** Romanian localization for KWin Scripts KCM, including import/uninstall feedback.
- **Important symbols/config:** File filter `*.kwinscript`, success/error templates with `%1`, `Install from File…`, `Delete…`.
- **Dependencies:** `module.cpp` backend messages + `ui/main.qml` actions.
- **Integration role:** Bridges script package operations to user-facing localized status.
- **Risks:** Error placeholders must remain intact; formatting mistakes break diagnostics.
- **Study notes:** Clear split between backend operation messages and QML command labels.

## `sources/desktop/kwin/po/ro/kcm_kwin_virtualdesktops.po`
- **Purpose:** Romanian strings for Virtual Desktops KCM (layout, naming, switching behavior).
- **Important symbols/config:** row count, add/rename/remove, wrap navigation, per-screen switching, switch animation/OSD options, compositor error messages.
- **Dependencies:** `desktopsmodel.cpp` runtime state/errors; `ui/main.qml` controls.
- **Integration role:** Localizes both configuration UI and compositor interaction failures.
- **Risks:** One untranslated entry (`Switch desktops independently for each screen`) indicates incomplete locale.
- **Study notes:** Strong coverage of both UX controls and operational warning text (external changes overwrite warning).

## `sources/desktop/kwin/po/ro/kcm_kwindecoration.po`
- **Purpose:** Romanian localization for Window Decorations KCM and `kwin-applywindowdecoration` CLI utility.
- **Important symbols/config:** titlebar button names, border-size labels, theme apply/list/resolve error paths, new privacy control (“Hide from screenshots and screen recordings”).
- **Dependencies:** C++ sources (`buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, `utils.cpp`) + QML files.
- **Integration role:** Covers both GUI customization and command-line session theme application workflow.
- **Risks:** Multiple `fuzzy` entries around renamed privacy feature; potential outdated wording. Also one English source string appears semantically inconsistent (“pointer theme” in decoration tool output).
- **Study notes:** High-value file for tracing feature rename propagation across model/UI/tooling.

## `sources/desktop/kwin/po/ro/kcm_kwinrules.po`
- **Purpose:** Romanian localization for KWin Window Rules KCM (matching + property override policies).
- **Important symbols/config:** matching modes (`Unimportant`, `Exact`, regex), apply modes (`Apply initially`, `Force`, `Remember`, etc.), large property catalog (geometry, focus, stacking, screenshots hiding, adaptive sync, tearing), import/export `.kwinrule`.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editor/dialog files.
- **Integration role:** Provides full rule-authoring UX text and explanatory tooltips for advanced behavior tuning.
- **Risks:** Several `fuzzy`/empty translations (`Match`, `Has parent window`, privacy strings) can degrade clarity; this module is complexity-heavy and sensitive to wording precision.
- **Study notes:** Core reference for understanding KWin rule semantics and override precedence.

## `sources/desktop/kwin/po/ro/kcm_kwintabbox.po`
- **Purpose:** Romanian localization for Task Switcher (Alt+Tab/TabBox) configuration and preview tool.
- **Important symbols/config:** content filters (desktops/activities/screens/minimization), sort mode, shortcut labels, visualization/effect delay, new “Show on screen” selector (`Active screen`, `Primary screen`).
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `main.ui`, `shortcutsettings.cpp`.
- **Integration role:** Localizes both configuration UI and interactive preview/test tooling.
- **Risks:** New screen-selection strings include fuzzy/untranslated entries; potential UX inconsistency.
- **Study notes:** Useful for mapping how switcher behavior options are grouped across filtering, shortcuts, and rendering.

## `sources/desktop/kwin/po/ro/kcm_kwinxwayland.po`
- **Purpose:** Romanian localization for XWayland compatibility/security KCM (input listening and control permissions).
- **Important symbols/config:** graded security choices for keystroke listening, mouse button listening, pointer/keyboard control, allowed-app list management.
- **Dependencies:** `ui/main.qml`, KUIT-formatted safety warnings and usage tips.
- **Integration role:** Exposes security policy tradeoffs for legacy X11 apps under Wayland.
- **Risks:** Multiple new strings are fuzzy/untranslated (allowed apps page/button/tooltips), risky in a security-critical UI.
- **Study notes:** Key file for researching KWin’s user-facing security posture language.

## `sources/desktop/kwin/po/ro/kcm_virtualkeyboard.po`
- **Purpose:** Romanian localization for virtual keyboard selection/visibility policy.
- **Important symbols/config:** provider selection (`None`), visibility modes (`Never`, touch/tablet/mouse combinations).
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`.
- **Integration role:** Localizes input-method behavior controls in KWin settings.
- **Risks:** PO is stale (`PO-Revision-Date` 2021 vs POT 2026); several new strings remain untranslated/fuzzy.
- **Study notes:** Good indicator of lagging translation maintenance after feature expansion.

## `sources/desktop/kwin/po/ro/kcmkwincommon.po`
- **Purpose:** Shared Romanian strings used across KWin KCM components.
- **Important symbols/config:** effect category names, generic scripted-config error strings (`metadata.json`, missing files, widget load errors), team attribution.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Common vocabulary/error surface reused by multiple settings modules.
- **Risks:** Error messages must stay technically exact (paths/placeholders `%1/%2`).
- **Study notes:** Central file for cross-module consistency in effects taxonomy and package-loading diagnostics.

## `sources/desktop/kwin/po/ro/kcmkwinscreenedges.po`
- **Purpose:** Romanian localization for active screen corners/edges and touch-edge gesture actions.
- **Important symbols/config:** action catalog (`No Action`, `Present Windows`, `Overview`, `Grid`, switchers), activation delay/cooldown, edge/corner barrier, tiling triggers.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Localizes gesture/hot-edge behavior controls that connect compositor actions with pointer/touch input.
- **Risks:** Action labels must stay consistent with other KCMs/effects; mismatches cause discoverability issues.
- **Study notes:** Strong source for understanding edge-trigger timing and multi-screen barrier semantics.

## `sources/desktop/kwin/po/ro/kcmkwm.po`
- **Purpose:** Romanian localization for Window Behavior KCM (focus, mouse/titlebar actions, movement/snap, advanced, PiP).
- **Important symbols/config:** extensive click/middle/right/wheel behavior matrices, focus policies, focus stealing levels, placement modes, snap zones, PiP corner/margin.
- **Dependencies:** many UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `advanced.ui`, `moving.ui`, `pip.ui`) plus `main.cpp`, `windows.cpp` explanatory text.
- **Integration role:** Main localization surface for core window-management behavior tuning.
- **Risks:** Very high string volume and legacy cruft (`#~`) increase regression risk; one typo in translated explanatory text suggests QA need.
- **Study notes:** Primary reference for KWin behavioral policy language; valuable for mapping old vs current configuration concepts.

