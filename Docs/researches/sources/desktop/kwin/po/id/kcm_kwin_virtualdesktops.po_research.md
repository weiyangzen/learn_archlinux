# Research: sources/desktop/kwin/po/id/kcm_kwin_virtualdesktops.po

Source group: `group-011037-86b5e2a9cb07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/id/kcm_kwin_effects.po`
- **Purpose:** Indonesian localization for the KWin Desktop Effects KCM (`ui/Effect.qml`, `ui/main.qml`).
- **Important symbols/config:** Effect metadata format (`Author: %1 / License: %2`), effect-store action (`Get New…`), filter toggles (`Configure Filter`, `Exclude unsupported effects`).
- **Dependencies:** KDE i18n/`kde-format`, QML UI string extraction, placeholder substitution (`%1`, `%2`), context keys (`@info:tooltip`, `@action:button`).
- **Integration role:** Supplies runtime UI text for effect browsing/configuration in System Settings.
- **Risks:** Some entries are `fuzzy` and some `msgstr` are empty (`Get New…`), so Indonesian users may see fallback English; older obsolete strings show UI churn.
- **Study notes:** Verify ellipsis normalization (`…` vs `...`) and context-sensitive button/tooltip wording consistency.

## `sources/desktop/kwin/po/id/kcm_kwin_scripts.po`
- **Purpose:** Indonesian localization for KWin Scripts KCM (import/install/delete flows).
- **Important symbols/config:** File import dialog strings (`Import KWin Script`, `KWin Script (*.kwinscript)`), success/error messaging, UI actions (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** `module.cpp` installer/uninstaller backend messages + `ui/main.qml` actions.
- **Integration role:** Localizes script lifecycle operations exposed in KWin settings.
- **Risks:** `fuzzy` updates and empty translations (e.g., `Delete…`) can produce mixed-language UX; file filter wording changed upstream and may need revalidation.
- **Study notes:** Check terminology consistency for “script” and “install/import” across KDE Indonesian catalogs.

## `sources/desktop/kwin/po/id/kcm_kwin_virtualdesktops.po`
- **Purpose:** Indonesian localization for Virtual Desktops KCM (count, naming, layout, switching behavior).
- **Important symbols/config:** Pluralized desktop naming (`Desktop %1`), compositor error paths, row/layout/switching options, animation/OSD duration labels (`%1 ms`).
- **Dependencies:** `desktopsmodel.cpp` state/error handling + `ui/main.qml` editor controls; plural rule `nplurals=2`.
- **Integration role:** Provides user-facing text for virtual desktop topology and behavior controls.
- **Risks:** Several `fuzzy`/empty strings (e.g., `Cancel rename`, independent per-screen switching) indicate translation lag; plural entries use same form for both indexes and should be reviewed for naturalness.
- **Study notes:** High churn area; compare against latest POT contexts before downstream packaging.

## `sources/desktop/kwin/po/id/kcm_kwindecoration.po`
- **Purpose:** Indonesian localization for Window Decoration KCM and `kwin-applywindowdecoration` CLI messages.
- **Important symbols/config:** Titlebar button names (including new privacy button), border-size labels from `utils.cpp`, theme actions (`Get New…`, `Edit %1 Theme…`), titlebar configuration hints/tooltips.
- **Dependencies:** Declarative plugin (`buttonsmodel.cpp`), KCM logic (`kcm.cpp`), QML UI, CLI tool output.
- **Integration role:** Bridges theme/button configuration and command-line theme apply feedback for KWin decoration settings.
- **Risks:** Multiple new strings still untranslated; several `fuzzy` entries can cause inconsistent terminology; long tooltips require careful preservation of quoted button names.
- **Study notes:** Audit privacy-related strings (“Hide from screenshots and screen recordings”) for consistent phrasing across modules.

## `sources/desktop/kwin/po/id/kcm_kwinrules.po`
- **Purpose:** Indonesian localization for KWin Rules editor (per-window/per-app matching and property enforcement).
- **Important symbols/config:** Core policy verbs (`Apply initially`, `Force`, `Remember`, etc.), matching modes (`Exact match`, `Regular expression`), large property taxonomy in `rulesmodel.cpp`, import/export (`*.kwinrule`).
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, QML editors (`RulesEditor.qml`, `ValueEditor.qml`), KUIT markup in tooltips.
- **Integration role:** Localizes a complex policy engine UI that maps user rules to KWin window-management behavior.
- **Risks:** Many newly added properties/tooltips are untranslated or fuzzy (`Layer`, `Adaptive sync`, `Allow tearing`, etc.); KUIT/HTML-like markup and placeholders must remain structurally valid.
- **Study notes:** Treat this file as high-priority for QA because mistranslation can mislead advanced behavior configuration.

## `sources/desktop/kwin/po/id/kcm_kwintabbox.po`
- **Purpose:** Indonesian localization for Task Switcher (Alt+Tab/tabbox) configuration and layout preview.
- **Important symbols/config:** Main vs Alternative switcher profiles, filtering/sorting controls, delay/screen-target options, shortcut action names, preview tool CLI args.
- **Dependencies:** `main.cpp`, `main.ui`, `shortcutsettings.cpp`, `layoutpreview.cpp`, plus QML switcher layout paths.
- **Integration role:** Supplies labels/help text for selecting switcher behavior, visuals, and shortcuts.
- **Risks:** Numerous empty translations for newer strings (`Delay`, `Show on screen`, preview descriptions), leading to partial English UI.
- **Study notes:** Confirm updated “Peek at Desktop” terminology is applied consistently versus legacy “Show Desktop”.

## `sources/desktop/kwin/po/id/kcm_virtualkeyboard.po`
- **Purpose:** Indonesian localization for Virtual Keyboard KCM behavior policy.
- **Important symbols/config:** Provider disable path (`None` / “Do not use any virtual keyboard”) and visibility policy selector (`Never`, `With Touch and Tablet`, `With Touch, Tablet, and Mouse`).
- **Dependencies:** `kcmvirtualkeyboard.cpp` backend labels + `ui/main.qml` selector.
- **Integration role:** Localizes input-method availability and trigger policy settings in KWin/Plasma settings.
- **Risks:** New policy options are untranslated; prior wording focused on keyboard selection, while current UI includes display behavior policy.
- **Study notes:** Review terminology choice for “virtual keyboard” vs localized loanword style used elsewhere in Indonesian KDE.

## `sources/desktop/kwin/po/id/kcmkwincommon.po`
- **Purpose:** Shared Indonesian localization for common KWin KCM pieces, especially desktop effects categorization and scripted config errors.
- **Important symbols/config:** Effect category headers (`Accessibility`, `Window Management`, etc.), package/metadata load error strings in `genericscriptedconfig.cpp`.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`; reused by multiple KWin settings components.
- **Integration role:** Acts as a common string pool for effect-list UIs and scripted-effect configuration error handling.
- **Risks:** Error-path strings are untranslated; troubleshooting UX may degrade when failures occur.
- **Study notes:** Category rename to “Peek at Desktop Animation” indicates upstream terminology migration requiring cross-file consistency.

## `sources/desktop/kwin/po/id/kcmkwinscreenedges.po`
- **Purpose:** Indonesian localization for active screen edges/corners and touch-edge gesture actions.
- **Important symbols/config:** Edge action catalog (`No Action`, `Lock Screen`, `Overview`, `Grid`, etc.), activation/reactivation delays, corner/edge barrier controls with pixel units.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`.
- **Integration role:** Provides text for configuring pointer/touch-triggered KWin actions and multi-screen crossing behavior.
- **Risks:** Newer barrier and action strings have untranslated entries; fuzzy migrations from old terms may create inconsistent UX semantics.
- **Study notes:** Barrier-related help text is behavior-critical; prioritize accurate translation of constraints and units.

## `sources/desktop/kwin/po/id/kcmkwm.po`
- **Purpose:** Indonesian localization for broad Window Behavior KCM (focus, mouse/titlebar actions, movement/snap, advanced policies, picture-in-picture).
- **Important symbols/config:** Extensive action matrices in `actions.ui`/`mouse.ui`, focus policy explanations (`windows.cpp`), placement policy, snap zones (`px`), virtual desktop activation policy, PiP home-corner/margin.
- **Dependencies:** Multiple UI forms (`focus.ui`, `actions.ui`, `advanced.ui`, `moving.ui`, `pip.ui`) + tab setup in `main.cpp`.
- **Integration role:** Central localization for KWin interaction model and default behavior controls.
- **Risks:** Large, high-entropy file with mixed freshness (PO updated in 2024, POT in 2026); fuzzy entries and long HTML help blocks are easy to regress or break semantically.
- **Study notes:** Because this module affects core interaction behavior, translation QA should prioritize policy descriptions and action labels over legacy obsolete entries.

