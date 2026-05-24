# Research: sources/desktop/kwin/po/pl/kcm_kwin_virtualdesktops.po

Source group: `group-011106-ca3428f46738`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/pl/kcm_animations.po`
- **Purpose:** Polish localization for KWin’s Animations KCM (global speed + per-effect controls).
- **Important symbols/config:** `Plural-Forms` for Polish, `msgctxt` disambiguation (`Animation speed`, tooltip contexts), KDE rich text tags (`<interface>`), references to `ui/main.qml` and `ui/AnimationComboBox.qml`.
- **Dependencies:** KDE i18n/gettext pipeline; QML UI IDs and string extraction from KWin KCM.
- **Integration role:** Provides end-user labels/tooltips for animation settings in Plasma System Settings.
- **Risks:** Markup-bearing strings must preserve tags; mismatch in “Instant” semantics or GTK caveat text could mislead users.
- **Study notes:** Check source QML option enums for exact mapping of `Slow/Instant` and per-effect keys.

## `sources/desktop/kwin/po/pl/kcm_kwin_effects.po`
- **Purpose:** Polish localization for the Desktop Effects KCM list/filter/configure UI.
- **Important symbols/config:** Strings for metadata display (`Author`, `License`), install action (`Get New…`), filtering (`Exclude unsupported effects`).
- **Dependencies:** `ui/Effect.qml`, `ui/main.qml`, KNewStuff (“Get New…” flow).
- **Integration role:** User-facing text for browsing/configuring effects and installing new ones.
- **Risks:** `PO-Revision-Date` (2023) is much older than `POT-Creation-Date` (2025), suggesting probable stale/missing updates.
- **Study notes:** Diff against POT to find untranslated/newly added effect-management strings.

## `sources/desktop/kwin/po/pl/kcm_kwin_scripts.po`
- **Purpose:** Polish localization for KWin Script management (import/install/delete).
- **Important symbols/config:** Import flow messages (`*.kwinscript` filter), success/failure notifications with `%1` placeholders, action labels in `ui/main.qml`.
- **Dependencies:** `module.cpp` backend messages + QML frontend actions; installer service error propagation.
- **Integration role:** Bridges backend script package operations to localized UI/notifications.
- **Risks:** Placeholder integrity (`%1`) is critical; import failure text relies on backend error quality.
- **Study notes:** Review install/uninstall code paths in `module.cpp` for message timing and error granularity.

## `sources/desktop/kwin/po/pl/kcm_kwin_virtualdesktops.po`
- **Purpose:** Polish localization for Virtual Desktops KCM (layout, naming, switching options).
- **Important symbols/config:** Pluralized desktop naming (`Desktop %1`), compositor error messages, options like wrap-around, per-screen switching, OSD/animation toggles.
- **Dependencies:** `desktopsmodel.cpp` state sync with compositor; `ui/main.qml` controls.
- **Integration role:** Localizes both operational errors and interactive configuration UI.
- **Risks:** Confusing failure messages if compositor APIs change; overwrite-warning string indicates race/conflict behavior that must stay precise.
- **Study notes:** Inspect `desktopsmodel.cpp` conflict detection and save/request error branches.

## `sources/desktop/kwin/po/pl/kcm_kwindecoration.po`
- **Purpose:** Polish localization for window decoration/theme and titlebar button configuration.
- **Important symbols/config:** Button role names (`Minimize`, `Hide from screenshots...`), theme apply CLI tool text (`kwin-applywindowdecoration.cpp`), border-size labels in `utils.cpp`.
- **Dependencies:** QML (`Buttons.qml`, `ConfigureTitlebar.qml`, `Themes.qml`), C++ KCM + apply utility.
- **Integration role:** Covers both GUI customization and command-line theme-application UX.
- **Risks:** One source string says “applied the pointer theme” in window-decoration context (possible upstream wording bug); translation fidelity vs semantic correctness tension.
- **Study notes:** Verify upstream source around `kwin-applywindowdecoration.cpp:101` for potential copy/paste typo.

## `sources/desktop/kwin/po/pl/kcm_kwinrules.po`
- **Purpose:** Polish localization for KWin Window Rules editor (matching criteria + per-property policy modes).
- **Important symbols/config:** Core policy modes (`Apply initially`, `Force`, `Remember`, etc.), matching strategies (`Exact`, `Substring`, `Regex`), many tooltip-rich guidance texts with KUIT tags.
- **Dependencies:** `rulesmodel.cpp`, `optionsmodel.cpp`, QML editors (`RulesEditor.qml`, `ValueEditor.qml`), file import/export (`*.kwinrule`).
- **Integration role:** High-complexity UI text for advanced rule authoring, detection, import/export, and diagnostics.
- **Risks:** Very high placeholder/markup sensitivity (`%1`, `<shortcut>`, `<interface>`, `<nl/>`); mistranslation can invert behavior expectations (focus, geometry, security-like controls).
- **Study notes:** Map each localized property name to actual rule keys in model code to ensure terminology consistency across modules.

## `sources/desktop/kwin/po/pl/kcm_kwintabbox.po`
- **Purpose:** Polish localization for task/window switcher (Alt+Tab) configuration and preview tools.
- **Important symbols/config:** Main/Alternative profiles, filtering/sorting options, shortcut labels, visualization options, preview helper CLI descriptions.
- **Dependencies:** `layoutpreview.cpp`, `shortcutsettings.cpp`, `main.ui`, `main.cpp`; integrates with desktop effects and multi-screen settings.
- **Integration role:** Localizes both configuration UI and preview/testing utilities for switcher behavior.
- **Risks:** Complex matrix of filters (desktop/activity/screen/minimization) can be semantically fragile in translation.
- **Study notes:** Verify consistency between UI option labels and runtime filter logic in tabbox backend.

## `sources/desktop/kwin/po/pl/kcm_kwinxwayland.po`
- **Purpose:** Polish localization for XWayland security/compatibility policy controls (input listening and control permissions).
- **Important symbols/config:** Security-tier radio options for keystrokes/mouse/pointer control; explicit risk warnings; “allowed apps” management page.
- **Dependencies:** `ui/main.qml`; tied to XWayland permission enforcement mechanisms.
- **Integration role:** User-facing policy explanation for high-impact security settings.
- **Risks:** At least two visible untranslated entries (`msgstr ""`) and one fuzzy item around allowed-apps page title; this is high-risk because security guidance must be clear.
- **Study notes:** Prioritize completing untranslated/fuzzy security strings and reviewing wording precision for threat implications.

## `sources/desktop/kwin/po/pl/kcm_virtualkeyboard.po`
- **Purpose:** Polish localization for Virtual Keyboard KCM.
- **Important symbols/config:** Backend “None” option and usage note; new UI selector text and trigger modes (`Never`, touch/tablet/mouse combinations).
- **Dependencies:** `kcmvirtualkeyboard.cpp`, `ui/main.qml`.
- **Integration role:** Localizes when/how on-screen keyboard is shown.
- **Risks:** File appears stale (`PO-Revision-Date` 2021 vs `POT` 2026); several strings are untranslated/fuzzy.
- **Study notes:** Refresh from latest POT and validate terminology for input-device combinations.

## `sources/desktop/kwin/po/pl/kcmkwincommon.po`
- **Purpose:** Shared Polish localization for common KWin KCM components (effect categories + scripted config errors).
- **Important symbols/config:** Effect category headers, generic scripted package error messages (`metadata.json`, missing paths), team credit string.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Supplies common strings reused by multiple KWin KCMs/effects tooling.
- **Risks:** Error messages must stay technically exact (file/path placeholders `%1`, `%2`).
- **Study notes:** Trace where `genericscriptedconfig` errors surface in UI to ensure consistent troubleshooting language.

## `sources/desktop/kwin/po/pl/kcmkwinscreenedges.po`
- **Purpose:** Polish localization for active screen edges/corners and touch-edge gestures.
- **Important symbols/config:** Edge action catalog (`Peek`, `Lock`, `Overview`, window switching toggles), timing/barrier settings, drag-to-tile/maximize options.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Localizes configurable hot-edge behavior across mouse and touch inputs.
- **Risks:** Action labels must align with actual effect availability; barrier/timing wording affects usability in multi-monitor setups.
- **Study notes:** Cross-check action IDs with effect/plugin availability handling in backend.

## `sources/desktop/kwin/po/pl/kcmkwm.po`
- **Purpose:** Large Polish localization for KWin window behavior KCM (focus, mouse/titlebar actions, movement/snapping, advanced placement, PiP).
- **Important symbols/config:** Extensive action matrices (click/middle/right/wheel), focus policies and stealing-prevention levels, snapping zone sizes, virtual desktop activation behavior.
- **Dependencies:** Multiple UI forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus `windows.cpp` descriptive text and `main.cpp` tab wiring.
- **Integration role:** Core localization for global window-management behavior settings.
- **Risks:** High complexity and legacy churn (many obsolete entries); mistranslating policy descriptions can cause wrong configuration choices.
- **Study notes:** Validate terminology consistency with `kcm_kwinrules.po` (focus/raise/placement terms) and check for outdated phrasing inherited from removed features.

