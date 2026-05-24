# Research: sources/desktop/kwin/po/ug/kcm_kwin_virtualdesktops.po

Source group: `group-011205-ae93abd2026a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/ug/kcm_kwin_scripts.po`
- **Purpose:** Uyghur localization for the KWin Scripts KCM (install/import/delete script UI and related runtime messages).
- **Important symbols/config:** Header defines `Language: ug`, `Plural-Forms: nplurals=1; plural=0;`; key references include `module.cpp` import/uninstall error paths and `ui/main.qml` actions (`Install from File…`, `Get New…`, `Delete…`).
- **Dependencies:** KWin script management backend (`module.cpp`), QML frontend (`ui/main.qml`), KDE i18n formatting (`kde-format`, `%1` placeholders).
- **Integration role:** User-facing strings for script package flow (`*.kwinscript`) in System Settings.
- **Risks:** Placeholder-sensitive strings (`%1`) must remain intact; mistranslation here can hide critical failure reasons during import/uninstall.
- **Study notes:** Coverage is small and focused; appears mostly up to date relative to this module, with legacy translator metadata kept in obsolete entries.

## `sources/desktop/kwin/po/ug/kcm_kwin_virtualdesktops.po`
- **Purpose:** Uyghur localization for Virtual Desktops KCM (desktop rows/layout, switching behavior, compositor interaction errors).
- **Important symbols/config:** `desktopsmodel.cpp` includes compositor connect/save/request errors; `ui/main.qml` covers add/rename/remove, wrap navigation, per-screen switching, animation/OSD toggles.
- **Dependencies:** Virtual desktop model (`desktopsmodel.cpp`), QML settings UI, compositor-facing backend.
- **Integration role:** Localized control surface for virtual desktop topology and behavior.
- **Risks:** `PO-Revision-Date` (2026-02-17) predates `POT-Creation-Date` (2026-04-14), indicating drift; at least one untranslated string (`Switch desktops independently for each screen`) is empty and will likely fall back to English.
- **Study notes:** Large obsolete block suggests significant UI evolution; useful for tracking renamed/removed settings across KWin versions.

## `sources/desktop/kwin/po/ug/kcm_kwindecoration.po`
- **Purpose:** Uyghur localization for window decoration configuration, titlebar button editing, and CLI theme-apply tool messaging.
- **Important symbols/config:** `declarative-plugin/buttonsmodel.cpp` button labels; `kwin-applywindowdecoration.cpp` argument/result/error text; `ui/ConfigureTitlebar.qml` options for “Hide from Screenshots and Screen Recordings”; border size labels in `utils.cpp`.
- **Dependencies:** Decoration declarative plugin, KCM QML, theme apply CLI utility, KDE formatting/context markers.
- **Integration role:** Bridges decoration engine capabilities into localized settings and command-line feedback.
- **Risks:** Multiple `fuzzy` entries and semantic mismatch (notably a “pointer theme” success message inside window-decoration tool context) may indicate upstream string change not fully reconciled in translation.
- **Study notes:** `PO-Revision-Date` (2026-02-17) predates `POT-Creation-Date` (2026-05-14); prioritize review of new privacy-related button strings and fuzzy-marked entries.

## `sources/desktop/kwin/po/ug/kcm_kwinrules.po`
- **Purpose:** Uyghur localization for KWin per-window rules editor (matching criteria, property policies, import/export, advanced behavior controls).
- **Important symbols/config:** Core option modes in `optionsmodel.cpp` (`Apply initially`, `Remember`, `Force`, etc.); extensive rule property taxonomy in `rulesmodel.cpp` (matching, geometry, arrangement, appearance, focus, layer, adaptive sync, tearing, screenshot hiding); rule file filter `*.kwinrule`.
- **Dependencies:** Rules model/options model C++ backend, QML editor UI (`RulesEditor.qml`, `ValueEditor.qml`, `main.qml`), KWin window metadata detection.
- **Integration role:** Central localization for one of KWin’s most complex policy surfaces.
- **Risks:** High complexity and many explanatory tooltips increase risk of mistranslation affecting behavior understanding; several strings are empty/fuzzy (e.g., `Match`, `Has parent window`, screenshot-hiding label), and header dates show staleness (`PO` older than `POT`).
- **Study notes:** This file is a high-value QA target because wording directly influences user policy choices with broad system impact.

## `sources/desktop/kwin/po/ug/kcm_kwintabbox.po`
- **Purpose:** Uyghur localization for task/window switcher (Alt+Tab) settings, layouts, filters, shortcuts, preview behavior.
- **Important symbols/config:** `layoutpreview.cpp` preview launcher and sample app labels; `main.ui` controls for content filtering, sort mode, visualization/effects, delay, and screen selection; `shortcutsettings.cpp` action names for forward/reverse and alternative switchers.
- **Dependencies:** Tabbox preview executable paths/QML, Qt Designer `.ui` forms, shortcut registration layer.
- **Integration role:** Localized UX for choosing window switching semantics and display style.
- **Risks:** Several new UI strings remain untranslated or fuzzy (`Enable the window list effect`, delay/help strings, show-screen strings), likely causing mixed-language experience.
- **Study notes:** Date mismatch (`PO` before `POT`) confirms pending sync; screen-targeting additions (“Active screen”, “Primary screen”) appear to be recent feature growth.

## `sources/desktop/kwin/po/ug/kcmkwinscreenedges.po`
- **Purpose:** Uyghur localization for screen-edge and touch-edge triggers (hot corners/edges, delays, barriers, actions).
- **Important symbols/config:** Action enumerations in `main.cpp`/`touch.cpp` (`Peek at Desktop`, `KRunner`, `Overview`, `Grid`, window switching toggles); `main.ui` contains activation delay, cooldown, corner/edge barrier settings, maximize/tile drag behavior.
- **Dependencies:** Edge-action backend, touch gesture mapping, Qt UI forms.
- **Integration role:** Localized configuration for gesture/edge-based window-manager interactions.
- **Risks:** Multiple pointer terminology updates are marked fuzzy (cursor→pointer wording), which can leave inconsistent terminology and potential ambiguity.
- **Study notes:** Mostly complete translations; review fuzzy tooltips/labels for consistency and accessibility wording.

## `sources/desktop/kwin/po/ug/kcmkwm.po`
- **Purpose:** Uyghur localization for general KWin window behavior module (focus, titlebar/window mouse actions, movement snapping, advanced policies, PiP positioning).
- **Important symbols/config:** Large `.ui` coverage across `actions.ui`, `focus.ui`, `mouse.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; `windows.cpp` provides policy descriptions for different focus models.
- **Dependencies:** KWin options KCM backend, Qt Widgets UI, focus/raise/snap behavior engine.
- **Integration role:** Foundational localization for core window-management behavior affecting daily interaction patterns.
- **Risks:** Dense explanatory HTML/tooltips and many similar action labels raise consistency risk; mistranslating focus-policy warnings can cause user misconfiguration (especially with Alt+Tab/focus-stealing caveats).
- **Study notes:** Translation appears broad and mature; because this file maps directly to behavioral semantics, terminology harmonization across focus/raise/activate terms should be a priority in review.

