# Research: sources/desktop/kwin/po/mr/kcm_kwin_virtualdesktops.po

Source group: `group-011081-8d8ecab66ab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/mr/kcm_kwin_scripts.po`
- **Purpose:** Marathi localization catalog for the KWin Scripts KCM (install/import/remove scripts, download new scripts).
- **Important symbols/config:** PO header (`Language: mr`, `Plural-Forms: nplurals=2`), source anchors (`module.cpp`, `ui/main.qml`), multiple `fuzzy` entries, several empty `msgstr` values for newer strings.
- **Dependencies:** GNU gettext PO pipeline, KDE i18n (`kde-format`, `msgctxt`), and runtime KCM/QML strings from `module.cpp` + `ui/main.qml`.
- **Integration role:** Provides user-facing text for script management UI and install/uninstall error feedback.
- **Risks:** Old translation revision date (2013) vs POT 2025 indicates drift; untranslated/error strings may fall back to English; fuzzy entries may ship with lower confidence wording.
- **Study notes:** Prioritize strings tied to failure paths (`Cannot import…`, uninstall errors) and action labels (`Install from File…`, `Get New…`) for usability consistency.

## `sources/desktop/kwin/po/mr/kcm_kwin_virtualdesktops.po`
- **Purpose:** Marathi localization for Virtual Desktops KCM (desktop count/layout, naming, navigation, switching visuals).
- **Important symbols/config:** Pluralized desktop label (`Desktop %1` singular/plural), compositor error strings, options for wraparound/navigation/screen-independent switching, multiple untranslated `msgstr`.
- **Dependencies:** gettext + KDE context markup; ties to `desktopsmodel.cpp` backend and `ui/main.qml` controls.
- **Integration role:** Localizes core desktop-management settings and warnings about external concurrent changes.
- **Risks:** Stale PO revision (2013) with POT 2026; missing translations in warnings/errors can reduce clarity in critical state-conflict scenarios.
- **Study notes:** Validate correctness of terminology around “virtual desktop(s)” vs “row/layout” and conflict-warning text, since these affect destructive overwrite decisions.

## `sources/desktop/kwin/po/mr/kcm_kwindecoration.po`
- **Purpose:** Marathi localization for Window Decorations KCM and related CLI tool messaging (`kwin-applywindowdecoration`).
- **Important symbols/config:** Button/action vocabulary from `buttonsmodel.cpp` (window menu, keep above/below, hide from screenshots), border size labels (`utils.cpp`), titlebar-button configuration QML text, theme-apply CLI help/error/success strings.
- **Dependencies:** gettext/KDE formatting, KCM QML UI, decoration theme subsystem (Aurorae/theme resolution paths), apply helper binary messages.
- **Integration role:** Bridges UI + command-line flows for selecting and applying decoration themes and configuring titlebar controls.
- **Risks:** Notable untranslated new features (“Hide from screenshots and screen recordings” family), and possible message inconsistency (“pointer theme” wording in decoration tool string) could confuse users.
- **Study notes:** Cross-check security/privacy feature wording (“hide from screenshots…”) and ensure consistency between UI labels, tooltips, and CLI output.

## `sources/desktop/kwin/po/mr/kcm_kwinrules.po`
- **Purpose:** Marathi localization for KWin Window Rules KCM (match criteria, per-property policies, import/export/edit rule workflows).
- **Important symbols/config:** Large taxonomy of rule properties in `rulesmodel.cpp`; policy modes in `optionsmodel.cpp` (`Apply initially`, `Remember`, `Force`, etc.); many tooltip-heavy explanatory strings with behavior semantics; QML editor/import/export UI text.
- **Dependencies:** gettext + KDE KUIT markup (`<nl/>`, `<list>`), rules engine models (`rulesmodel.cpp`, `optionsmodel.cpp`), QML editor components.
- **Integration role:** Localized explanation layer for one of KWin’s most complex configuration modules; directly affects user ability to craft safe/specific matching rules.
- **Risks:** High semantic risk from stale or missing translation in nuanced tooltips (focus stealing, geometry overrides, shortcut blocking); mistranslation here can cause unintended global rule impact.
- **Study notes:** Treat as high-priority review surface. Verify terms for matching scope (“window class unimportant”), enforcement levels, and side effects (“blocks more generic settings”).

## `sources/desktop/kwin/po/mr/kcm_kwintabbox.po`
- **Purpose:** Marathi localization for Task Switcher (Alt+Tab/tabbox) KCM and layout preview utility.
- **Important symbols/config:** Switching modes (“Recently used”, “Stacking order”), filter scopes (desktops/activities/screens/minimized), visualization toggles, delay/show-screen settings, shortcut action names from `shortcutsettings.cpp`.
- **Dependencies:** gettext, Qt `.ui` forms, tabbox preview helper (`layoutpreview.cpp`), task switcher style retrieval.
- **Integration role:** Localizes task-switch behavior configuration and preview workflow.
- **Risks:** Several untranslated strings in preview/visualization and shortcut sections; mixed legacy wording (“Show Desktop” -> “Peek at Desktop”) can create terminology inconsistency.
- **Study notes:** Verify alignment between UI labels and action names exposed in shortcut settings to avoid mismatch in keyboard settings pages.

## `sources/desktop/kwin/po/mr/kcmkwinscreenedges.po`
- **Purpose:** Marathi localization for Screen Edges/Corners and touch-edge gesture actions.
- **Important symbols/config:** Action map in `main.cpp`/`touch.cpp` (lock screen, krunner, present windows variants, overview/grid, switcher toggles), edge/corner trigger behavior controls in `main.ui` and `touch.ui` (delays, cooldown, corner/edge barriers, quarter tiling zone).
- **Dependencies:** gettext, KWin edge-action subsystem, desktop effect actions, touch gesture handling.
- **Integration role:** Localized control surface for hot corners/edges and gesture-triggered workspace actions.
- **Risks:** Newly added barrier and gesture strings mostly untranslated; misunderstanding timing/barrier parameters can degrade multi-monitor usability.
- **Study notes:** Review precision of spatial terms (“edge”, “corner”, “outer % of screen”) and action naming parity between mouse-edge and touch-edge paths.

## `sources/desktop/kwin/po/mr/kcmkwm.po`
- **Purpose:** Marathi localization for general KWin Window Behavior KCM (focus, titlebar/window actions, movement/snapping, advanced placement, PiP corner/margin).
- **Important symbols/config:** Extensive action enums across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; focus policy explanatory strings from `windows.cpp`; tab setup in `main.cpp`.
- **Dependencies:** gettext/KDE context metadata, Qt Designer `.ui` forms, KWin focus and input behavior settings backend.
- **Integration role:** Central localization for many global window-management defaults; affects click-to-focus behavior, raise/lower logic, snapping, placement, and per-button mouse action semantics.
- **Risks:** High impact if action labels are ambiguous (e.g., activate/raise/pass-click variants). Some fuzzy translations remain; stale 2013 revision vs 2026 POT suggests coverage gaps for newer behavior.
- **Study notes:** Prioritize disambiguation of similar action strings and focus-policy descriptions, since these are behavior-critical and easy for users to misconfigure.

