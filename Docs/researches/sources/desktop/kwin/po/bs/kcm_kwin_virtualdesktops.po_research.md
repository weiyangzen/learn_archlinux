# Research: sources/desktop/kwin/po/bs/kcm_kwin_virtualdesktops.po

Source group: `group-010962-7bbdcf1470ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/kwin/po/bs/kcm_kwin_scripts.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/bs/kcm_kwin_scripts.po)
- **Purpose:** Bosnian localization for the KWin Scripts KCM (import/install/uninstall/manage scripts).
- **Important symbols/config:** Header metadata (`POT-Creation-Date: 2025-11-17`, old `PO-Revision-Date: 2013-11-03`), plural formula, key strings from `module.cpp` and `ui/main.qml` (`Import`, `Get New…`, file filter `*.kwinscript`, install/uninstall status with `%1`).
- **Dependencies:** KDE i18n pipeline (`kde-format`, PO loader), KCM C++ (`module.cpp`) + QML UI, script install service error/success paths.
- **Integration role:** Supplies runtime UI text for script package import flow and user feedback dialogs.
- **Risks:** Multiple empty `msgstr` and `fuzzy` entries; stale translation date vs new POT likely leaves mixed-language UI.
- **Study notes:** Validate `%1` placeholder handling and newline-preserving error messages; resolve fuzzy file-filter/action labels first.

## [sources/desktop/kwin/po/bs/kcm_kwin_virtualdesktops.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/bs/kcm_kwin_virtualdesktops.po)
- **Purpose:** Bosnian localization for Virtual Desktops configuration.
- **Important symbols/config:** `desktopsmodel.cpp` and `ui/main.qml` strings for desktop naming, row layout, add/rename/remove actions, wrap navigation, per-screen switching, animation/OSD toggles, compositor error messages.
- **Dependencies:** Desktop model logic (`desktopsmodel.cpp`), QML settings UI, compositor communication.
- **Integration role:** Text layer for core virtual-desktop management UX and warning/error messaging.
- **Risks:** Many untranslated new strings; pluralized “Desktop %1” is marked fuzzy; old translations may not match modern terminology.
- **Study notes:** Prioritize compositor error/warning strings and edit workflow labels (“Rename”, “Apply new name”, conflict warning).

## [sources/desktop/kwin/po/bs/kcm_kwindecoration.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/bs/kcm_kwindecoration.po)
- **Purpose:** Localization for window decoration/theme settings and related helper tool messaging.
- **Important symbols/config:** Button role names in `buttonsmodel.cpp`; border-size labels in `utils.cpp`; theme apply/list/failure messages in `kwin-applywindowdecoration.cpp`; QML actions (`Configure Titlebar Buttons…`, `Get New…`).
- **Dependencies:** Declarative plugin, QML KCM UI, Aurorae theme resolution/apply CLI flow, KDE store integration.
- **Integration role:** Bridges user-facing decoration customization and command-line apply tool output.
- **Risks:** Heavy mix of fuzzy/empty strings, including new privacy-related control (“Hide from screenshots and screen recordings”).
- **Study notes:** Keep terminology consistent across titlebar/button/border concepts; preserve quoted option names exactly.

## [sources/desktop/kwin/po/bs/kcm_kwinrules.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/bs/kcm_kwinrules.po)
- **Purpose:** Localization for KWin per-window rules editor (matching + behavior overrides).
- **Important symbols/config:** Rule action modes in `optionsmodel.cpp` (`Apply initially`, `Remember`, `Force`, etc.); many property labels/groupings in `rulesmodel.cpp`; import/export/editor strings in QML; KUIT tooltips with `<nl/>`, `<interface>`, `<shortcut>`.
- **Dependencies:** Rules model stack (`kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`), QML editors, `.kwinrule` file import/export.
- **Integration role:** Critical text for advanced policy semantics and safe rule authoring.
- **Risks:** Very high untranslated volume, including explanatory tooltips; empty plural forms (`%1 selected`, `After %1 seconds`) can break UX clarity.
- **Study notes:** Audit markup-bearing strings first; verify each `%1` and plural block, then align category labels with current UI sections.

## [sources/desktop/kwin/po/bs/kcm_kwintabbox.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/bs/kcm_kwintabbox.po)
- **Purpose:** Localization for task/window switcher (Alt+Tab) settings and preview utility.
- **Important symbols/config:** `layoutpreview.cpp` CLI/help strings; `main.ui` content/filter/shortcut/visualization options; `shortcutsettings.cpp` action names; main/alternative switcher mode labels.
- **Dependencies:** Qt Widgets UI (`main.ui`), preview launcher, shortcut registration/settings.
- **Integration role:** Provides end-user text for switcher behavior tuning and style preview.
- **Risks:** Several new strings untranslated (delay, screen target, command names), yielding incomplete UI in Bosnian.
- **Study notes:** Distinguish “task switcher style” vs window-list behavior terms; normalize desktop/activity/screen vocabulary.

## [sources/desktop/kwin/po/bs/kcmkwinscreenedges.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/bs/kcmkwinscreenedges.po)
- **Purpose:** Localization for screen-edge/corner and touch-edge gesture actions.
- **Important symbols/config:** Action registry entries in `main.cpp`/`touch.cpp` (`Peek at Desktop`, `Overview`, `Grid`, window switching toggles); behavior and delay/barrier controls in `main.ui`; swipe guidance in `touch.ui`.
- **Dependencies:** Edge-action config backend + touch action mapping + UI forms.
- **Integration role:** User-facing configuration text for triggerable desktop/window management actions.
- **Risks:** Newer edge-barrier/fullscreen behavior strings are largely untranslated; outdated phrasing may mismatch current interaction model.
- **Study notes:** Keep edge/corner/desktop terms precise; verify units (`ms`, `px`, `%`) and action name consistency with effects modules.

## [sources/desktop/kwin/po/bs/kcmkwm.po](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/bs/kcmkwm.po)
- **Purpose:** Localization for the main KWin window behavior module (focus, titlebar/window actions, movement, advanced, PiP).
- **Important symbols/config:** Extensive action matrices in `actions.ui` and `mouse.ui`; focus policies and stealing prevention in `focus.ui`/`windows.cpp`; placement and desktop-activation policy in `advanced.ui`; snapping/PiP options in `moving.ui` and `pip.ui`.
- **Dependencies:** Multi-tab KCM wiring in `main.cpp`, Qt Designer `.ui` files, explanatory rich-text descriptions.
- **Integration role:** Core translation surface for global window-management behavior settings.
- **Risks:** Old PO revision (2013) vs POT 2026 with many fuzzy/untranslated strings; legacy terminology drift (e.g., Xinerama-era wording) can confuse users.
- **Study notes:** Preserve accelerators (`&`), HTML/markup integrity, and option symmetry across related combo boxes; prioritize focus policy descriptions due to behavior impact.

