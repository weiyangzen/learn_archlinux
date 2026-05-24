# Research: sources/desktop/kwin/po/fa/kcm_kwin_virtualdesktops.po

Source group: `group-011007-be24da827164`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/fa/kcm_kwin_scripts.po`
- **Purpose:** Persian (`fa`) localization catalog for the KWin Scripts KCM (install/import/remove scripts UI and related errors).
- **Important symbols/config:** PO header includes `Language: fa`, `Plural-Forms: nplurals=2; plural=(n > 1);`; modern strings reference `module.cpp` and `ui/main.qml` (`Install from File…`, `Get New…`, uninstall/import messages).
- **Dependencies:** Consumed by KDE i18n stack (`gettext`/KI18n) at runtime; source msgids come from C++ and QML in KWin KCM scripts module.
- **Integration role:** Supplies user-facing text for script-management workflow in System Settings.
- **Risks:** Many entries are empty or `#, fuzzy`; `PO-Revision-Date` is old (2016) while POT is newer (2025), so Persian UI will partially fall back to English and may contain stale wording.
- **Study notes:** Prioritize untranslated operational/error strings and fuzzy entries tied to install/uninstall flows.

## `sources/desktop/kwin/po/fa/kcm_kwin_virtualdesktops.po`
- **Purpose:** Persian localization for Virtual Desktops KCM (desktop count/layout, rename/add/remove, animation/OSD options).
- **Important symbols/config:** Key strings from `desktopsmodel.cpp` and `ui/main.qml`; includes compositor error messages and warnings about external changes being overwritten.
- **Dependencies:** Bound to KWin virtual desktop backend/compositor via KCM model layer; rendered in QML UI.
- **Integration role:** Localizes control surface for desktop topology and switching behavior.
- **Risks:** Revision date is very old (2012) vs POT 2026; many new strings untranslated/fuzzy, including critical warnings and actions.
- **Study notes:** Validate pluralized `Desktop %1` handling and ensure warning/error strings are translated first (higher UX impact).

## `sources/desktop/kwin/po/fa/kcm_kwindecoration.po`
- **Purpose:** Persian localization for Window Decorations KCM and related CLI helper messaging.
- **Important symbols/config:** Strings cover titlebar buttons model (`Window menu`, `Keep above`, screenshot-hiding button), border size labels (`utils.cpp`), and `kwin-applywindowdecoration.cpp` command-line status/errors.
- **Dependencies:** Used by KCM QML (`ui/*.qml`), C++ models, and the apply-theme utility; tied to KWin/Aurorae theme resolution.
- **Integration role:** Localizes both interactive decoration settings and scripted theme application feedback.
- **Risks:** Extremely old translation baseline (2007) with many untranslated modern features; one string appears semantically suspicious (`Successfully applied the pointer theme...` in a window decoration tool), potentially inherited source-text issue.
- **Study notes:** Audit fuzzy button labels and privacy-related wording (“Hide from screenshots...”) for clarity/consistency.

## `sources/desktop/kwin/po/fa/kcm_kwinrules.po`
- **Purpose:** Persian localization for KWin Window Rules editor (match conditions + per-property enforcement policies).
- **Important symbols/config:** Rich taxonomy in `rulesmodel.cpp` (matching fields, size/position, arrangement, appearance/fixes), action modes in `optionsmodel.cpp` (`Apply initially`, `Remember`, `Force`, etc.), and rules import/export UI in QML.
- **Dependencies:** Deeply coupled to KWin rule engine semantics; tooltips encode behavior contracts for focus, geometry, taskbar/pager/switcher visibility, compositing, adaptive sync, tearing, screenshot hiding.
- **Integration role:** Provides localized explanation layer for one of KWin’s most complex configuration systems.
- **Risks:** High mismatch risk due to many untranslated/fuzzy strings and old PO revision (2007) vs POT 2026; misunderstanding here can cause incorrect rule configuration by users.
- **Study notes:** Highest-value review target is policy descriptions/tooltips, since they communicate side effects and precedence rules.

## `sources/desktop/kwin/po/fa/kcm_kwintabbox.po`
- **Purpose:** Persian localization for Task Switcher (Alt+Tab/tabbox) KCM and preview tooling.
- **Important symbols/config:** Covers switcher modes (`Main`, `Alternative`), filters (desktops/activities/screens/minimization), visualization/effect options, delay timing, screen targeting, and shortcut action names.
- **Dependencies:** Maps to C++ (`layoutpreview.cpp`, `shortcutsettings.cpp`) and Qt Designer UI (`main.ui`); interacts conceptually with focus policy constraints.
- **Integration role:** Localizes configuration of window traversal behavior and visual switcher style.
- **Risks:** Old translation date (2013) with many empty entries; user-visible control labels likely mixed Persian/English.
- **Study notes:** Translate shortcut/action names consistently, since they appear in multiple KCM and shortcut-management contexts.

## `sources/desktop/kwin/po/fa/kcmkwinscreenedges.po`
- **Purpose:** Persian localization for Screen Edges and touch-edge gesture actions.
- **Important symbols/config:** Action catalog (`No Action`, `Peek at Desktop`, `Overview`, `Grid`, window switching toggles), edge-trigger timing (`Activation delay`, `Reactivation delay`), tiling/quarter-tiling, and multi-screen barriers (`Corner barrier`, `Edge barrier`).
- **Dependencies:** Bound to edge/touch handlers in `main.cpp`/`touch.cpp` and forms in `main.ui`/`touch.ui`.
- **Integration role:** Localizes edge-trigger automation setup that bridges pointer/touch input with workspace actions.
- **Risks:** Very old translation (2012) with many untranslated operational labels; can reduce discoverability of advanced edge/barrier behavior.
- **Study notes:** Prioritize translating safety/behavioral tooltips that explain trigger mechanics and cross-screen barriers.

## `sources/desktop/kwin/po/fa/kcmkwm.po`
- **Purpose:** Persian localization for core KWin window behavior KCM (focus, titlebar/window actions, movement/snap, advanced placement, picture-in-picture).
- **Important symbols/config:** Extensive UI coverage across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; includes focus policy descriptions from `windows.cpp` and numerous click/wheel action mappings.
- **Dependencies:** Central integration with KWin behavior policies (focus stealing prevention, activation desktop policy, snapping, maximize button actions, modifier-key behavior).
- **Integration role:** Localized frontend for broad window-management policy surface used by most desktop users.
- **Risks:** Revision is from 2007 while POT is 2026; many newer strings untranslated/fuzzy. Because this module controls fundamental behavior, translation gaps can directly cause misconfiguration.
- **Study notes:** Treat this as high-priority localization debt. First pass should target focus-policy warnings, action mapping labels, and placement/snap semantics to prevent behavioral misunderstandings.

