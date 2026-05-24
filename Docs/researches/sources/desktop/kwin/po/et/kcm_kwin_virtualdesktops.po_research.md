# Research: sources/desktop/kwin/po/et/kcm_kwin_virtualdesktops.po

Source group: `group-011003-fd9ca213548e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/et/kcm_kwin_effects.po`
- **Purpose:** Estonian localization for the KWin Desktop Effects KCM UI (`ui/Effect.qml`, `ui/main.qml`).
- **Important symbols/configuration:** effect metadata display (`Author`, `License`), per-effect `Configure…`, marketplace entry point `Get New…`, and effect filtering (`Configure Filter`, exclude unsupported).
- **Dependencies:** KDE i18n runtime, QML KCM UI, KWin effects model.
- **Integration role:** User-facing text for enabling/filtering/configuring effects in System Settings.
- **Risks:** `PO-Revision-Date` is old (2019) vs POT 2025; fuzzy entries remain; some new strings still untranslated (`Get New…` empty).
- **Study notes:** Obsolete entries show prior terminology and UI evolution.

## FILE: `sources/desktop/kwin/po/et/kcm_kwin_scripts.po`
- **Purpose:** Estonian localization for KWin Scripts KCM (script import/install/remove UI and messages).
- **Important symbols/configuration:** `Import KWin Script`, file filter `KWin Script (*.kwinscript)`, install/uninstall success/error messages, buttons (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** `module.cpp` install/uninstall service integration, QML UI (`ui/main.qml`), KDE file dialogs.
- **Integration role:** Covers script lifecycle workflows in KWin settings.
- **Risks:** Multiple fuzzy strings; some untranslated UI labels (`Delete…`); revision lag (2020 vs POT 2025).
- **Study notes:** Message placeholders (`%1`) indicate runtime service error propagation.

## FILE: `sources/desktop/kwin/po/et/kcm_kwin_virtualdesktops.po`
- **Purpose:** Estonian localization for Virtual Desktops KCM.
- **Important symbols/configuration:** desktop naming/plurals (`Desktop %1`), compositor error states, row layout control, add/rename/remove actions, wraparound navigation, per-screen switching, switch animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp` (compositor communication) + QML editor UI.
- **Integration role:** Localizes creation/layout/navigation controls for virtual desktops.
- **Risks:** Several untranslated strings (`Rows:`, `Apply new name`, `Cancel rename`, per-screen switching).  
  Potential semantic issue: source says saving will **overwrite** external changes, current translation appears to say it will **not** overwrite.
- **Study notes:** POT is 2026-04, but translation baseline is 2019; likely drift in behavior labels.

## FILE: `sources/desktop/kwin/po/et/kcm_kwindecoration.po`
- **Purpose:** Estonian localization for Window Decorations KCM and `kwin-applywindowdecoration` CLI helper text.
- **Important symbols/configuration:** titlebar button names (`Minimize`, `Keep above`, `Hide from screenshots...`), border size labels (`No window borders` … `Oversized`), titlebar options, theme editing/get-new actions, CLI messages for theme resolution/apply/list.
- **Dependencies:** declarative plugin (`buttonsmodel.cpp`), QML pages, theme system (Aurorae), Plasma session config writing.
- **Integration role:** Covers both interactive decoration customization and command-line theme application messaging.
- **Risks:** Many untranslated new strings (especially CLI and new privacy/button options), several fuzzy entries, and old revision date (2019) vs POT 2026.
- **Study notes:** “Hide from screenshots and screen recordings” appears across multiple KWin areas, indicating a cross-feature privacy control.

## FILE: `sources/desktop/kwin/po/et/kcm_kwinrules.po`
- **Purpose:** Estonian localization for the Window Rules KCM (rule list, editor, matching, property effects).
- **Important symbols/configuration:**  
  - Match strategies (`Unimportant`, `Exact match`, `Regex`, etc.).  
  - Rule actions (`Apply initially`, `Remember`, `Force`, `Force temporarily`).  
  - Large property surface: geometry, desktops/activities, focus, opacity, taskbar/pager/switcher visibility, shortcuts, layer, adaptive sync, tearing, screenshot hiding.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editors/dialog loaders.
- **Integration role:** Localizes one of KWin’s most complex policy UIs controlling per-window behavior overrides.
- **Risks:** High untranslated/fuzzy volume in recently added properties/tooltips; stale PO date (2020) vs POT 2026; possible UI inconsistency from mixed old/new terminology.
- **Study notes:** Tooltip text documents nuanced runtime behavior and is effectively user-facing spec material.

## FILE: `sources/desktop/kwin/po/et/kcm_kwintabbox.po`
- **Purpose:** Estonian localization for Task Switcher (Alt+Tab / tabbox) KCM and layout preview utility.
- **Important symbols/configuration:** content/sorting/filtering options, shortcut labels, visualization settings (delay, effect, target screen), “Peek at Desktop” entry, preview tool CLI args.
- **Dependencies:** `main.ui`, `main.cpp`, `layoutpreview.cpp`, `shortcutsettings.cpp`, desktop effects integration.
- **Integration role:** Localizes window-switching behavior and presentation settings across primary/alternative switchers.
- **Risks:** Many strings still untranslated (preview tool/help text, delay/show-screen labels, several app-name examples); fuzzy entries around renamed terminology.
- **Study notes:** Terminology shift from “Show Desktop” to “Peek at Desktop” is visible here too.

## FILE: `sources/desktop/kwin/po/et/kcmkwincommon.po`
- **Purpose:** Shared Estonian localization for common KWin KCM pieces, especially desktop effects categories and scripted-config loading errors.
- **Important symbols/configuration:** effect category headers, shared author label, `genericscriptedconfig.cpp` error messages (`metadata.json` missing, path missing, widget load errors).
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`, reused by multiple KWin KCMs.
- **Integration role:** Central text layer for shared models/errors across effect-related settings modules.
- **Risks:** New error strings untranslated; one fuzzy category rename (`Peek at Desktop Animation`).
- **Study notes:** Useful anchor file for tracking cross-module terminology consistency.

## FILE: `sources/desktop/kwin/po/et/kcmkwinscreenedges.po`
- **Purpose:** Estonian localization for Screen Edges/Corners and touch-edge gesture actions.
- **Important symbols/configuration:** action map (`No Action`, `Peek at Desktop`, `Present Windows` variants, `Overview`, `Grid`, tabbox toggles), edge-trigger delays/cooldown, corner/edge barrier options, maximize/tiling drag behaviors.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`; multi-screen pointer routing and gesture input.
- **Integration role:** Governs localized UX for hot corners/edges and gesture-triggered workspace actions.
- **Risks:** Some new items untranslated (`Overview`, `Grid`, barrier-related strings); mixed fuzzy updates for pointer wording.
- **Study notes:** Barrier settings are important for multi-monitor ergonomics and should be translation-accurate due nuanced descriptions.

## FILE: `sources/desktop/kwin/po/et/kcmkwm.po`
- **Purpose:** Estonian localization for core KWin window behavior KCM (focus, titlebar/window actions, movement/snap, advanced policies, picture-in-picture).
- **Important symbols/configuration:**  
  - Extensive `kcfg_*` behavior keys for click/wheel mappings and modifier actions.  
  - Focus policies and stealing-prevention levels.  
  - Placement policy and virtual desktop activation policy.  
  - Snap zones (`BorderSnapZone`, `WindowSnapZone`, `CenterSnapZone`).  
  - PiP corner/margin settings.
- **Dependencies:** Qt `.ui` forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) + explanatory text in `windows.cpp`.
- **Integration role:** Main localization surface for global window-management behavior semantics in KWin.
- **Risks:** Large file with mixed freshness; fuzzy entries and likely untranslated newer additions (notably newer advanced/PiP terms); POT 2026 vs PO revision 2020.
- **Study notes:** This file carries high UX impact because many strings directly explain behavior tradeoffs and policy consequences.

