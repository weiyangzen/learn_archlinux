# Research: sources/desktop/kwin/po/sr@ijekavian/kcm_kwin_virtualdesktops.po

Source group: `group-011169-741d90691904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/po/sr@ijekavian/kcm_kwin_scripts.po`
- **Purpose:** Serbian (Ijekavian) localization for KWin Scripts KCM (import/install/remove scripts UI).
- **Important symbols/config:** PO header (`Language: sr@ijekavian`, 4-form `Plural-Forms`), strings tied to `module.cpp` and `ui/main.qml`, contexts like install/uninstall status and action labels (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** GNU gettext PO pipeline, KDE i18n extraction (`kde-format`), KWin KCM code paths (`module.cpp`, QML UI).
- **Integration role:** Supplies runtime translated UI text in Plasma System Settings for script management workflows.
- **Risks:** Old `PO-Revision-Date` (2017) vs recent `POT-Creation-Date` (2025) and visible empty/fuzzy entries indicate likely partial/outdated coverage.
- **Study notes:** Verify fuzzy/empty entries first; check if `.kwinscript` filter text changed format conventions across newer KCM code.

### `sources/desktop/kwin/po/sr@ijekavian/kcm_kwin_virtualdesktops.po`
- **Purpose:** Localization for Virtual Desktops KCM (desktop count/layout/naming/navigation options).
- **Important symbols/config:** Numbered desktop naming pluralized entry (`Desktop %1`), compositor error strings, options for rows, wrapping navigation, per-screen switching, switch animation/OSD toggles.
- **Dependencies:** KWin virtual desktop model (`desktopsmodel.cpp`), QML settings page (`ui/main.qml`), gettext/KDE translation system.
- **Integration role:** User-facing text for configuring virtual desktop topology and behavior in KWin settings.
- **Risks:** Very old PO revision (2014) with many untranslated new strings from 2026 template; fuzzy plural mapping for desktop label may need review.
- **Study notes:** Prioritize new compositor error and option strings to keep diagnostics understandable for Serbian users.

### `sources/desktop/kwin/po/sr@ijekavian/kcm_kwindecoration.po`
- **Purpose:** Localization for Window Decoration KCM plus related CLI helper messaging (`kwin-applywindowdecoration`).
- **Important symbols/config:** Titlebar button names (`Window menu`, `Keep above/below`, screenshot-hiding button), border size labels (`utils.cpp`), theme selection/apply/listing messages.
- **Dependencies:** QML UI (`ui/*.qml`), decoration button model (`declarative-plugin/buttonsmodel.cpp`), helper executable text, gettext.
- **Integration role:** Bridges translation across both GUI customization (themes/titlebar buttons) and command-line theme apply workflow.
- **Risks:** `PO-Revision-Date` 2015 vs `POT` 2026; many new security/privacy-related and helper strings are untranslated, raising UX clarity issues.
- **Study notes:** Check terminology consistency for “window decoration theme” vs “pointer theme” string (possible upstream wording mismatch to monitor).

### `sources/desktop/kwin/po/sr@ijekavian/kcm_kwinrules.po`
- **Purpose:** Localization for Window Rules KCM (rule creation, matching, enforcement semantics, import/export).
- **Important symbols/config:** Extensive rule property taxonomy in `rulesmodel.cpp` (matching, size/position, arrangement/access, appearance/fixes), option modes in `optionsmodel.cpp` (`Apply initially`, `Remember`, `Force`, etc.), import/export UI and property editor strings.
- **Dependencies:** KWin rules backend/model classes, QML editor views, KDE KUIT markup tooltips, gettext plural/context handling.
- **Integration role:** Critical for advanced per-window behavior management; text quality directly affects safe rule authoring.
- **Risks:** Large surface area + many fuzzy/untranslated entries increases chance of misunderstood rule semantics (especially focus/privacy/compositing options).
- **Study notes:** High-priority audit areas are tooltip-heavy policy strings and newly added properties (`Adaptive sync`, `Allow tearing`, screenshot hiding).

### `sources/desktop/kwin/po/sr@ijekavian/kcm_kwintabbox.po`
- **Purpose:** Localization for Task Switcher (Alt+Tab/tabbox) KCM and preview helper.
- **Important symbols/config:** Tabs (`Main`, `Alternative`), style download action (`Get New Task Switcher Styles…`), sorting/filtering controls, visualization/delay/screen-target options, shortcut action names in `shortcutsettings.cpp`.
- **Dependencies:** Qt UI form (`main.ui`), preview tool (`layoutpreview.cpp`), shortcut settings backend, gettext/KDE catalogs.
- **Integration role:** Provides labels/explanations for task switching behavior and shortcut bindings in System Settings.
- **Risks:** Old revision (2016) and multiple new empty strings reduce usability in newly expanded options (delay/show screen, walk-through action names).
- **Study notes:** Confirm translation consistency between “Peek at Desktop” and legacy “Show Desktop” migration in this module.

### `sources/desktop/kwin/po/sr@ijekavian/kcmkwinscreenedges.po`
- **Purpose:** Localization for Screen Edges / Touch Edges KCM (hot corners/edges and swipe actions).
- **Important symbols/config:** Action list (`No Action`, `Peek at Desktop`, `Overview`, `Grid`, window switching toggles), edge-trigger behavior settings (activation delay, cooldown), multi-screen barriers (`Corner barrier`, `Edge barrier`).
- **Dependencies:** Edge action providers (`main.cpp`, `touch.cpp`), form UIs (`main.ui`, `touch.ui`), gettext.
- **Integration role:** Maps edge gesture configuration text to KWin’s effect/action system across mouse and touch input.
- **Risks:** PO date 2018 vs POT 2026, so newer edge/barrier semantics are likely untranslated; this can obscure multi-monitor behavior tuning.
- **Study notes:** Barrier-related explanatory strings are operationally important; validate Serbian wording for pointer-crossing concepts.

### `sources/desktop/kwin/po/sr@ijekavian/kcmkwm.po`
- **Purpose:** Localization for core Window Behavior KCM (focus, titlebar/window actions, movement/snapping, advanced policies, PiP placement).
- **Important symbols/config:** Multiple UI forms (`actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`), extensive click/wheel action enumerations, focus policy descriptions, placement policy choices, snap-zone values in px.
- **Dependencies:** KWin KCM tabs (`main.cpp`), explanatory policy text from `windows.cpp`, KDE UI catalogs (`kio5` associated), gettext.
- **Integration role:** Central translation layer for broad KWin interaction behavior; touches many daily UX pathways.
- **Risks:** Heavy string volume + legacy translated prose mixed with new fuzzy text; semantic drift is likely (e.g., renamed options, updated terminology like “screen edge”).
- **Study notes:** Treat this as a high-maintenance catalog; prioritize consistency across duplicated action terms (“Raise/lower”, “Activate and raise”, focus-policy warnings).

