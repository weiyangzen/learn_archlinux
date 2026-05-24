# Research: sources/desktop/kwin/po/ar/kcm_kwin_virtualdesktops.po

Source group: `group-010948-06fb67d1e31b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ar/kcm_animations.po`
- **Purpose:** Arabic localization for the KWin Animations KCM (global animation speed + per-effect animation selectors).
- **Important symbols/config:** `Plural-Forms` for Arabic (6 forms); key UI strings for `Slow`, `Instant`, “Desktop animations”, and per-action combos (`open/close`, `maximize`, `virtual desktop switching`).
- **Dependencies:** Bound to `ui/main.qml` and `ui/AnimationComboBox.qml` string IDs/contexts (`msgctxt`).
- **Integration role:** Supplies user-facing Arabic text for animation controls and caveats (notably GTK limitation tooltip).
- **Risks:** If msgctxt/msgid changes upstream, entries can go stale; tooltip wording is nuanced and can mislead if mistranslated.
- **Study notes:** Compare with effect-category strings in `kcmkwincommon.po` to understand full animation UX coverage.

## `sources/desktop/kwin/po/ar/kcm_kwin_effects.po`
- **Purpose:** Arabic catalog for the Desktop Effects KCM list/filter UI.
- **Important symbols/config:** Strings for metadata display (`Author`, `License`), `Configure…`, `Get New…`, and “Exclude unsupported effects”.
- **Dependencies:** Referenced from `ui/Effect.qml` and `ui/main.qml`.
- **Integration role:** Localizes effect browsing and KNewStuff acquisition entry point.
- **Risks:** `PO-Revision-Date` is older than recent `POT-Creation-Date`, so untranslated/new strings are likely.
- **Study notes:** Many `#~` obsolete entries indicate recent UI cleanup/renames; useful for historical behavior changes.

## `sources/desktop/kwin/po/ar/kcm_kwin_scripts.po`
- **Purpose:** Arabic strings for KWin Scripts KCM, including script import/uninstall flows.
- **Important symbols/config:** `Import KWin Script`, file filter `*.kwinscript`, success/failure messages with `%1` placeholders.
- **Dependencies:** `module.cpp` (logic/errors) + `ui/main.qml` (install/get-new/delete actions).
- **Integration role:** Bridges backend install service results into localized UX messages.
- **Risks:** Placeholder-sensitive messages (`%1`) must preserve formatting/order; wrong wording can hide actual install errors.
- **Study notes:** Track relation between KNS (“Get New…”) and local file install paths for full script lifecycle.

## `sources/desktop/kwin/po/ar/kcm_kwin_virtualdesktops.po`
- **Purpose:** Arabic localization for virtual desktop count/layout/navigation settings.
- **Important symbols/config:** Pluralized `Desktop %1`; compositor error messages; toggles for wrap-around navigation, per-screen switching, animation/OSD.
- **Dependencies:** `desktopsmodel.cpp` (backend/compositor interaction) + `ui/main.qml` (editor UI).
- **Integration role:** Exposes both configuration and conflict warnings (“changed outside this app”).
- **Risks:** Concurrent external changes can cause overwrite; translation clarity is critical for this warning path.
- **Study notes:** Good file to study model-driven KCM state sync and failure surfaces (`connect/save/request info`).

## `sources/desktop/kwin/po/ar/kcm_kwindecoration.po`
- **Purpose:** Arabic catalog for window decoration theme/border/titlebar button configuration and apply tool messaging.
- **Important symbols/config:** Titlebar button names from `buttonsmodel.cpp`; border-size labels from `utils.cpp`; CLI/help text in `kwin-applywindowdecoration.cpp`.
- **Dependencies:** Mixed QML UI (`ui/*.qml`) + C++ backend + standalone apply utility.
- **Integration role:** Covers both interactive KCM and command-line theme application UX.
- **Risks:** Several security/privacy-adjacent strings (“Hide from screenshots...”) require precise phrasing; one source message mentions “pointer theme” in this module context, potentially confusing.
- **Study notes:** Rich source for mapping decoration features across declarative plugin, config module, and CLI tooling.

## `sources/desktop/kwin/po/ar/kcm_kwinrules.po`
- **Purpose:** Arabic localization for KWin per-window/per-app rules editor (matching + property enforcement policies).
- **Important symbols/config:** Core rule action modes (`Apply initially`, `Apply now`, `Remember`, `Force`, etc.); large property taxonomy (`Size & Position`, `Appearance & Fixes`, `Arrangement & Access`); many tooltips encoding behavior semantics.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, and QML editor components.
- **Integration role:** Central localization surface for advanced policy engine controlling window behavior overrides.
- **Risks:** Highest semantic risk in this group: mistranslating enforcement modes or focus/security options can cause unintended global behavior.
- **Study notes:** Prioritize reviewing `%1` placeholders, plural forms, and long KUIT tooltips (`<nl/>`, `<interface>`, `<shortcut>`) for formatting correctness.

## `sources/desktop/kwin/po/ar/kcm_kwintabbox.po`
- **Purpose:** Arabic strings for task switcher (Alt+Tab) configuration, preview, filtering, and shortcuts.
- **Important symbols/config:** Main vs Alternative switchers; filter scopes (desktops/activities/screens/minimization); visualization delay/screen selection; shortcut labels.
- **Dependencies:** `main.ui`, `layoutpreview.cpp`, `shortcutsettings.cpp`, `main.cpp`.
- **Integration role:** Localizes both static settings UI and dynamic switcher preview/demo data.
- **Risks:** Shortcut/action naming must stay consistent across KCM and global shortcut settings to avoid user confusion.
- **Study notes:** Useful for tracing tabbox feature flags that are constrained by focus policy (“limit functionality” warning).

## `sources/desktop/kwin/po/ar/kcm_kwinxwayland.po`
- **Purpose:** Arabic localization for XWayland legacy app security/compatibility settings.
- **Important symbols/config:** Graduated permissions for keystroke listening, mouse-button listening, and pointer/keyboard control; strong risk-warning copy.
- **Dependencies:** `ui/main.qml` security-option radio groups and allowed-app list dialog.
- **Integration role:** User-facing security policy surface for X11-on-Wayland compatibility.
- **Risks:** Security text must be unambiguous; mistranslation could lead to unsafe configuration decisions.
- **Study notes:** This file is policy-heavy; compare option wording carefully from “Prohibited” to “Always allowed.”

## `sources/desktop/kwin/po/ar/kcm_virtualkeyboard.po`
- **Purpose:** Arabic localization for virtual keyboard selection/trigger policy.
- **Important symbols/config:** Provider selector (`None`) and show-policy options (`Never`, touch/tablet/mouse combinations).
- **Dependencies:** `kcmvirtualkeyboard.cpp` + `ui/main.qml`.
- **Integration role:** Small but critical usability surface for touch/tablet workflows.
- **Risks:** Low complexity, but wrong phrasing around “Never” can invert intent.
- **Study notes:** Minimal file; good baseline for checking translation pipeline health.

## `sources/desktop/kwin/po/ar/kcmkwincommon.po`
- **Purpose:** Shared Arabic strings reused by multiple KWin KCMs (effect categories + scripted-config errors).
- **Important symbols/config:** Effect section headers (`Accessibility`, `Appearance`, etc.); metadata/package validation errors.
- **Dependencies:** `effectsmodel.cpp` and `genericscriptedconfig.cpp`.
- **Integration role:** Common vocabulary layer across effects-related modules; shared error reporting for scripted configs.
- **Risks:** Category naming consistency matters for discoverability; metadata error strings need technical precision.
- **Study notes:** Treat as foundational glossary for KWin effects UIs.

## `sources/desktop/kwin/po/ar/kcmkwinscreenedges.po`
- **Purpose:** Arabic localization for active screen edges/corners and touch-edge gestures.
- **Important symbols/config:** Edge actions (`Peek at Desktop`, `Present Windows`, `Overview`, `Grid`, task switch toggles); timing/barrier settings (`delay`, `cooldown`, `corner/edge barrier`).
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Controls gesture/edge-triggered workflow behavior across multi-screen setups.
- **Risks:** Terminology around barriers and trigger delays can be misunderstood; impacts ergonomics directly.
- **Study notes:** Contains both mouse-edge and touch-swipe models, useful for cross-input behavior mapping.

## `sources/desktop/kwin/po/ar/kcmkwm.po`
- **Purpose:** Arabic catalog for core window behavior KCM (focus, titlebar/mouse actions, movement/snap, advanced placement, PiP).
- **Important symbols/config:** Extensive action enumerations for click/middle/right/wheel across active/inactive/titlebar/frame; focus policies and focus-stealing levels; snap zones and placement policies.
- **Dependencies:** Multiple UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus `windows.cpp` explanatory descriptions.
- **Integration role:** Primary localization surface for classic window-management behavior tuning in KWin.
- **Risks:** Very high consistency risk across repeated action labels; ambiguous translations can produce wrong mental model for click behavior.
- **Study notes:** `windows.cpp` descriptions are key for intent; align them with terse combo labels to avoid policy mismatch in translation.

