# Research: sources/desktop/kwin/po/el/kcm_kwin_virtualdesktops.po

Source group: `group-010991-63b2f36b5454`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/el/kcm_kwin_effects.po`
- **Purpose**: Greek localization for the KWin Effects KCM UI (`ui/Effect.qml`, `ui/main.qml`).
- **Important symbols/config**: PO header metadata, `Plural-Forms: nplurals=2; plural=n != 1;`, context-tagged entries like `@info:tooltip` and `@action:button`.
- **Dependencies**: Gettext/KI18n runtime loading by KWin KCM; message keys must match strings in QML.
- **Integration role**: Supplies localized labels for effect author/license info, configure button, “Get New…”, and effect filtering options.
- **Risks**: Small file but includes obsolete commented strings; if upstream UI text changes, stale translations can silently fall back to English.
- **Study notes**: Good minimal example of modern KDE PO structure with contextual disambiguation.

### FILE: `sources/desktop/kwin/po/el/kcm_kwin_scripts.po`
- **Purpose**: Greek localization for KWin Scripts KCM (script import/install/remove flow).
- **Important symbols/config**: File filter string `KWin Script (*.kwinscript)`, install/uninstall status/error strings, `msgctxt` placeholders (`%1`).
- **Dependencies**: `module.cpp` and `ui/main.qml` in the scripts KCM; installer service error propagation into localized messages.
- **Integration role**: Localizes critical operational feedback (import success/failure, uninstall errors) and action buttons.
- **Risks**: Contains `#, fuzzy` entries, indicating potential translation drift; mistranslation in file filter or status messages can confuse import flow.
- **Study notes**: Useful for tracing user-visible script lifecycle and where backend errors surface.

### FILE: `sources/desktop/kwin/po/el/kcm_kwin_virtualdesktops.po`
- **Purpose**: Greek localization for Virtual Desktops KCM (layout, naming, switching behavior).
- **Important symbols/config**: Numbered desktop naming plural form, compositor error strings, rename/apply/cancel actions, switching/OSD animation options.
- **Dependencies**: `desktopsmodel.cpp` (compositor IPC/state) and `ui/main.qml` (controls for rows, wrapping, per-screen switching).
- **Integration role**: Bridges backend desktop model state to end-user settings text, including warning about external changes before save.
- **Risks**: Several fuzzy/empty translations (e.g., “Cancel rename”, per-screen switch option) indicate incomplete localization; high UI breadth increases stale-string risk.
- **Study notes**: Strong signal that this KCM handles concurrency/conflict with external desktop state changes.

### FILE: `sources/desktop/kwin/po/el/kcm_kwindecoration.po`
- **Purpose**: Greek localization for Window Decoration KCM and related CLI helper messaging.
- **Important symbols/config**: Button taxonomy (`buttonsmodel.cpp`), border-size labels (`utils.cpp`), titlebar button configuration strings, CLI text in `kwin-applywindowdecoration.cpp`.
- **Dependencies**: Decoration KCM QML (`ui/*.qml`), C++ models, and apply tool for session theme switching.
- **Integration role**: Localizes both interactive configuration and command-line feedback for theme resolution/apply/listing.
- **Risks**: Multiple fuzzy/new strings, including new privacy feature text (“Hide from screenshots and screen recordings”); one likely semantic inconsistency (“pointer theme” in a window-decoration tool message) may reflect upstream typo or msgid change.
- **Study notes**: High-value file for tracking new KWin decoration features and UX wording consistency across GUI/CLI.

### FILE: `sources/desktop/kwin/po/el/kcm_kwinrules.po`
- **Purpose**: Greek localization for KWin Window Rules KCM (matching windows and forcing behaviors).
- **Important symbols/config**: Extensive rule-property vocabulary in `rulesmodel.cpp`; option modes in `optionsmodel.cpp` (`Apply initially`, `Remember`, `Force`, etc.); import/export `.kwinrule`.
- **Dependencies**: Rules engine models (`kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`) and QML editor components (`RulesEditor.qml`, `ValueEditor.qml`).
- **Integration role**: Central i18n surface for advanced per-window policy controls (matching, geometry, stacking, focus, compositing, tearing, screenshot hiding).
- **Risks**: Very large, high-churn surface with many empty/fuzzy entries and long tooltips; incorrect translation of rule semantics can cause misconfiguration with hard-to-debug behavior.
- **Study notes**: Key file for understanding KWin’s full rule capability matrix and user education strategy via rich tooltips.

### FILE: `sources/desktop/kwin/po/el/kcm_kwintabbox.po`
- **Purpose**: Greek localization for Task Switcher/Tabbox configuration and preview.
- **Important symbols/config**: Switching modes, filtering scope (desktop/activity/screen/minimized), visualization delay and screen targeting, shortcut action names.
- **Dependencies**: `main.ui`, `main.cpp`, `layoutpreview.cpp`, `shortcutsettings.cpp`; effects integration for switcher visuals.
- **Integration role**: Localizes both behavior settings and shortcut naming for primary/alternative window switchers.
- **Risks**: PO revision is very old (2012) vs recent POT (2026), with many empty strings; substantial fallback-to-English likely.
- **Study notes**: Good candidate for localization refresh prioritization due to age mismatch and expanded modern feature set.

### FILE: `sources/desktop/kwin/po/el/kcmkwinscreenedges.po`
- **Purpose**: Greek localization for Screen Edges/Corners KCM (mouse/touch edge-trigger actions).
- **Important symbols/config**: Action catalog (`No Action`, `Peek at Desktop`, `Overview`, `Grid`, window switching toggles), delay/cooldown/barrier settings.
- **Dependencies**: `main.cpp`, `touch.cpp`, `main.ui`, `touch.ui`; depends on KWin effects/actions availability.
- **Integration role**: Provides user-facing mapping for assigning edge/corner gestures and tuning trigger mechanics in multi-monitor setups.
- **Risks**: Old PO revision (2017) with many newer untranslated entries (barriers, overview/grid wording), increasing UX inconsistency.
- **Study notes**: Reveals expanded post-2017 edge features (corner/edge barriers, quarter-tiling trigger area).

### FILE: `sources/desktop/kwin/po/el/kcmkwm.po`
- **Purpose**: Greek localization for Window Behavior KCM (focus, titlebar/window actions, movement/snap, advanced, picture-in-picture).
- **Important symbols/config**: Rich option matrices across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; policy descriptions in `windows.cpp`.
- **Dependencies**: Core KWin behavior settings backend plus multiple UI pages in this KCM.
- **Integration role**: Primary localization layer for global window-management behavior (focus policy, click/wheel actions, placement, snapping, multi-screen focus).
- **Risks**: Mix of updated and fuzzy entries; long explanatory HTML tooltips are error-prone in translation and can drift from behavior.
- **Study notes**: High-impact file for usability; changing wording here directly alters how users understand potentially complex WM policies.

