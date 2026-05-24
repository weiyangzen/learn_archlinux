# Research: sources/desktop/kwin/po/ka/kcm_kwin_virtualdesktops.po

Source group: `group-011060-70f6c92a386b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ka/kcm_animations.po`
- **Purpose:** Georgian localization for the KWin Animations KCM UI (`ui/main.qml`, `AnimationComboBox.qml`), especially global animation speed and per-animation effect selectors.
- **Important symbols/config:** `"Global animation speed"`, speed levels (`Slow`, `Instant`), animation categories (open/close, maximize, minimize, fullscreen, virtual desktop switching), `"Configure…"` actions.
- **Dependencies:** KDE i18n (`kde-format`, `kde-kuit-format`), QML UI IDs/contexts, KWin effects backend.
- **Integration role:** Supplies runtime strings for the animations settings page in Plasma System Settings.
- **Risks:** Tooltip text has behavior caveats for GTK apps; mistranslation here can mislead users about compatibility and expectation.
- **Study notes:** Good example of mixed plain and KUIT markup in translatable strings.

## `sources/desktop/kwin/po/ka/kcm_kwin_effects.po`
- **Purpose:** Georgian localization for the general KWin Effects KCM.
- **Important symbols/config:** effect metadata display (`Author`, `License`), `"Configure…"`, `"Get New…"`, unsupported-effects filter.
- **Dependencies:** Effect model metadata, KNewStuff integration for downloading new effects.
- **Integration role:** Text layer for effect list/filtering UI and effect configuration entrypoints.
- **Risks:** Short file but user-critical actions (`Get New`, filtering) must stay unambiguous.
- **Study notes:** Minimal surface area; useful for mapping where effect browsing actions are exposed.

## `sources/desktop/kwin/po/ka/kcm_kwin_scripts.po`
- **Purpose:** Georgian localization for KWin Scripts KCM (install/import/delete scripts).
- **Important symbols/config:** `"Import KWin Script"`, file filter `*.kwinscript`, import success/failure messages, delete tooltip.
- **Dependencies:** `module.cpp` install/uninstall service paths, QML action buttons, KPackage/KWin script management.
- **Integration role:** User-visible messaging around script lifecycle operations.
- **Risks:** Placeholder `%1` carries backend error/script name; formatting or grammar mistakes can hide actionable diagnostics.
- **Study notes:** Strong C++-to-UI message flow file (not only static labels).

## `sources/desktop/kwin/po/ka/kcm_kwin_virtualdesktops.po`
- **Purpose:** Georgian localization for Virtual Desktops KCM.
- **Important symbols/config:** desktop naming/plurals, rows, add/rename/remove controls, wrap-around navigation, per-screen switching, switch animation/OSD toggles.
- **Dependencies:** `desktopsmodel.cpp` compositor IPC and save/load path, QML editor widgets.
- **Integration role:** Localization for both configuration controls and compositor error paths.
- **Risks:** Includes warning about external changes being overwritten; mistranslation can cause destructive user actions.
- **Study notes:** Contains both operational errors and layout/interaction options, so terminology consistency matters.

## `sources/desktop/kwin/po/ka/kcm_kwindecoration.po`
- **Purpose:** Georgian localization for Window Decorations KCM and related CLI helper text.
- **Important symbols/config:** titlebar button names, border size labels, titlebar button configuration, “Hide from screenshots and screen recordings” option, `"Get New…"`, theme apply/list/error messages from `kwin-applywindowdecoration.cpp`.
- **Dependencies:** QML config UIs, declarative button model plugin, theme discovery/apply backend.
- **Integration role:** Covers both GUI customization and command-line theme application feedback.
- **Risks:** One string says “Successfully applied the pointer theme” in this window-decoration tool context; potential upstream wording inconsistency can confuse users.
- **Study notes:** High-value file for checking cross-module terminology reuse (buttons and privacy-related actions).

## `sources/desktop/kwin/po/ka/kcm_kwinrules.po`
- **Purpose:** Georgian localization for Window Rules KCM (rule creation, matching, property enforcement, import/export).
- **Important symbols/config:** match modes (`Exact`, `Substring`, `Regex`), rule application modes (`Apply initially`, `Remember`, `Force`, etc.), large property taxonomy in `rulesmodel.cpp`, detection/import/export flows.
- **Dependencies:** `kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`, QML editors (`RulesEditor.qml`, `ValueEditor.qml`), `.kwinrule` file dialogs.
- **Integration role:** Central text layer for advanced per-window policy engine.
- **Risks:** Heavy explanatory tooltips with KUIT markup and behavior nuance; translation errors can cause incorrect rule semantics and hard-to-debug window behavior.
- **Study notes:** Best source in this group for understanding KWin’s rule model vocabulary and grouping (`Window matching`, `Size & Position`, `Appearance & Fixes`, etc.).

## `sources/desktop/kwin/po/ka/kcm_kwintabbox.po`
- **Purpose:** Georgian localization for Task Switcher (Alt+Tab/tabbox) KCM and preview helper.
- **Important symbols/config:** main vs alternative switcher profiles, filtering dimensions (desktops/activities/screens/minimization), sort modes, shortcuts labels, visualization options, delay, target screen.
- **Dependencies:** Qt Designer `.ui` forms, shortcut settings backend, layout preview tool with QML path argument.
- **Integration role:** Strings for configuring how window switching behaves and appears.
- **Risks:** Many similar “current/all/other” options; mistranslation can invert filter scope.
- **Study notes:** Useful for mapping all user-facing tabbox policy toggles in one place.

## `sources/desktop/kwin/po/ka/kcm_kwinxwayland.po`
- **Purpose:** Georgian localization for XWayland security/compatibility controls.
- **Important symbols/config:** keystroke listening levels, mouse-button listening, pointer/keyboard control permission models, allowed-apps list management, high-risk warnings.
- **Dependencies:** QML security settings UI, XWayland permission mediation.
- **Integration role:** Critical UX text for trading compatibility vs system security.
- **Risks:** Security warnings are safety-critical; any softening or ambiguity can lead to unsafe configurations.
- **Study notes:** Strong example of policy ladder design communicated purely through localized explanatory text.

## `sources/desktop/kwin/po/ka/kcm_virtualkeyboard.po`
- **Purpose:** Georgian localization for virtual keyboard selection/activation behavior.
- **Important symbols/config:** provider `None`, disable description, show policy (`Never`, touch/tablet-only, touch+tablet+mouse).
- **Dependencies:** `kcmvirtualkeyboard.cpp` provider model and QML selector UI.
- **Integration role:** Text for input-method behavior policy in KWin settings.
- **Risks:** Small file but choice labels directly affect accessibility/usability expectations.
- **Study notes:** Compact control surface with clear mode semantics.

## `sources/desktop/kwin/po/ka/kcmkwincommon.po`
- **Purpose:** Shared Georgian localization for common KWin KCM components.
- **Important symbols/config:** effect category names, generic scripted config error messages (`metadata.json` missing/invalid, widget load errors), generic author string.
- **Dependencies:** shared models (`effectsmodel.cpp`), scripted config loader.
- **Integration role:** Reused terminology/error text across multiple KWin modules.
- **Risks:** Centralized strings propagate widely; terminology drift here impacts multiple KCMs.
- **Study notes:** Good anchor file for cross-module consistency audits.

## `sources/desktop/kwin/po/ka/kcmkwinscreenedges.po`
- **Purpose:** Georgian localization for screen-edge and touch-edge action KCM.
- **Important symbols/config:** edge actions (`Peek at Desktop`, `Lock Screen`, `Overview`, `Grid`, window switch toggles), activation/reactivation delays, edge/corner barriers, drag-to-maximize/tile settings.
- **Dependencies:** `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`; KWin edge trigger backend and effects/actions.
- **Integration role:** Defines user-facing control language for pointer/swipe edge gesture behavior.
- **Risks:** Timing and barrier descriptions must be precise to avoid misconfiguration in multi-monitor setups.
- **Study notes:** Combines mouse-edge and touch-swipe paradigms in one localization surface.

## `sources/desktop/kwin/po/ka/kcmkwm.po`
- **Purpose:** Georgian localization for the main Window Behavior KCM (focus, actions, movement, advanced, PiP).
- **Important symbols/config:** extensive click/wheel action matrices, focus policies, focus-stealing prevention levels, snap zones, placement policy, virtual desktop activation behavior, maximize-button action mappings.
- **Dependencies:** Multiple Qt UI forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), `main.cpp` tab structure, explanatory text in `windows.cpp`.
- **Integration role:** Primary text layer for global KWin window-management behavior configuration.
- **Risks:** Very high semantic density; many near-duplicate options and long explanatory HTML/KUIT strings increase mistranslation risk and behavioral misunderstanding.
- **Study notes:** Key file for understanding KWin’s global interaction model and how policy options are presented to end users.

