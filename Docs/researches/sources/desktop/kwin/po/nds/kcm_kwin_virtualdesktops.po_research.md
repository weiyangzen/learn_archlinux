# Research: sources/desktop/kwin/po/nds/kcm_kwin_virtualdesktops.po

Source group: `group-011086-a0851e9aee6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/nds/kcm_kwin_scripts.po`
- **Purpose:** Low Saxon (`nds`) localization for the KWin Scripts KCM (import/install/uninstall script UI).
- **Important symbols/configuration:** `module.cpp` strings for import workflow (`Import KWin Script`, file filter, success/error messages), `ui/main.qml` actions (`Install from File…`, `Get New…`, `Delete…`), `Plural-Forms: nplurals=2; plural=n != 1;`.
- **Dependencies:** KDE i18n/gettext pipeline, KWin script management backend, QML UI action labels/tooltips.
- **Integration role:** Supplies translated user-facing text for script lifecycle operations in System Settings.
- **Risks:** Multiple untranslated or `fuzzy` entries; PO is last revised in 2014 while POT is 2025, so string drift and placeholder-message mismatches are likely.
- **Study notes:** Prioritize `%1` placeholder-bearing messages and fuzzy entries; verify file filter format and error text consistency with current UI behavior.

## `sources/desktop/kwin/po/nds/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for virtual desktop management KCM.
- **Important symbols/configuration:** `desktopsmodel.cpp` desktop naming and compositor error paths; `ui/main.qml` controls for rows, add/rename/remove desktops, wrap-around navigation, per-screen switching, switch animations/OSD, layout indicators.
- **Dependencies:** KWin compositor/DBus settings channel, QML controls, desktop model logic.
- **Integration role:** Localized text for creating, renaming, arranging, and behavior-tuning virtual desktops.
- **Risks:** Many untranslated strings and fuzzy entries; warnings about external changes imply high UX sensitivity if translation misses nuance.
- **Study notes:** Validate translator wording for conflict-warning and compositor-error messages first; ensure pluralized “Desktop %1” handling remains correct.

## `sources/desktop/kwin/po/nds/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration KCM and related CLI helper.
- **Important symbols/configuration:** `buttonsmodel.cpp` titlebar button labels, `utils.cpp` border-size labels, `kwin-applywindowdecoration.cpp` CLI help/status/error strings, QML for button drag/drop and “Configure Titlebar Buttons…”.
- **Dependencies:** KWin decoration/theme subsystem (Aurorae), KCM QML UI, CLI apply tool.
- **Integration role:** Text layer for decoration theme selection, titlebar button customization, and command-line theme application feedback.
- **Risks:** Many new untranslated strings; one message says “Successfully applied the pointer theme…” inside window decoration tool, which may indicate source-text inconsistency needing upstream check.
- **Study notes:** Audit terminology consistency (“window menu” vs legacy forms), and verify long CLI guidance strings for placeholder and punctuation accuracy.

## `sources/desktop/kwin/po/nds/kcm_kwinrules.po`
- **Purpose:** Localization for KWin window rules editor (matching + per-property enforcement).
- **Important symbols/configuration:** `optionsmodel.cpp` policy modes (`Apply initially`, `Remember`, `Force`, etc.); `rulesmodel.cpp` large property matrix (matching, size/position, arrangement/access, appearance/fixes), window types, placement/focus levels, layers, adaptive sync/tearing/hide-from-capture; QML editor/import-export UI.
- **Dependencies:** KWin rule engine, model/view infrastructure, QML rules editor dialogs, `.kwinrule` import/export.
- **Integration role:** Core text for one of the most complex KWin KCMs, including explanatory tooltips that define behavior semantics.
- **Risks:** High: many untranslated/fuzzy entries plus dense tooltips; incorrect translation here can cause misconfiguration of focus, geometry, and privacy-related rules.
- **Study notes:** Treat this PO as high-priority QA target; verify every `%1`, plural, and tooltip with behavior-critical terms (“Force”, “Do not affect”, focus levels).

## `sources/desktop/kwin/po/nds/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab/tabbox) KCM and layout preview utility.
- **Important symbols/configuration:** `layoutpreview.cpp` preview CLI/help and sample app labels; `main.ui` content/filter/sort/shortcut/visualization/delay/screen-target controls; `shortcutsettings.cpp` action names for main/alternative and current-app traversal.
- **Dependencies:** Tabbox effect/layout QML, KWin shortcut/action system, desktop effects state.
- **Integration role:** Provides localized controls for switcher behavior and discoverability of shortcut variants.
- **Risks:** Several untranslated strings in newer UI (delay/show-screen/new style wording); could reduce clarity for configuration-heavy screen.
- **Study notes:** Verify wording differences between “all windows” and “current application” traversal actions to avoid shortcut confusion.

## `sources/desktop/kwin/po/nds/kcmkwinscreenedges.po`
- **Purpose:** Localization for active screen edges/corners and touch-edge gestures KCM.
- **Important symbols/configuration:** `main.cpp`/`touch.cpp` action catalog (`Peek at Desktop`, `Present Windows`, `Overview`, `Grid`, switcher toggles); `main.ui` trigger instructions, maximize/tile edge behavior, activation/reactivation delays, edge/corner barriers, desktop switching policy; `touch.ui` swipe description.
- **Dependencies:** KWin edge trigger engine, gesture handling, multi-screen pointer barrier logic.
- **Integration role:** Text for mapping edge/corner gestures to shell/window-management actions.
- **Risks:** New barrier and gesture strings largely untranslated; ambiguous translations can cause accidental trigger/interaction issues in multi-monitor setups.
- **Study notes:** Prioritize translating barrier/cooldown/quarter-tiling labels precisely since they affect fine motor behavior and discoverability.

## `sources/desktop/kwin/po/nds/kcmkwm.po`
- **Purpose:** Localization for the broader KWin window behavior KCM (focus, titlebar/window actions, movement, advanced, picture-in-picture).
- **Important symbols/configuration:** Multiple UI files: `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; `windows.cpp` policy description text for focus modes. Key configs include focus policies, focus-stealing prevention levels, snap zones, titlebar/maximize-button actions, placement policy, virtual desktop activation behavior, PiP home corner/margin.
- **Dependencies:** Core KWin behavior settings backend, Qt Designer UI forms, KConfig bindings.
- **Integration role:** Central localization surface for global window interaction semantics across mouse, focus, placement, and movement.
- **Risks:** Very broad scope plus substantial fuzzy/untranslated updates; mistranslations here can alter user interpretation of fundamental window-management behavior.
- **Study notes:** Validate long explanatory texts in `windows.cpp` and `focus.ui` first; then normalize terminology across all action combos (`raise/lower`, `activate`, `pass click`, `do nothing`).

