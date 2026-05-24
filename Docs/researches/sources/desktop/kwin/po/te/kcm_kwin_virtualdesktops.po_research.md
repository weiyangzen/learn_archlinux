# Research: sources/desktop/kwin/po/te/kcm_kwin_virtualdesktops.po

Source group: `group-011189-297caac94ea4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/te/kcm_kwin_virtualdesktops.po`
- **Purpose:** Telugu localization for the KWin Virtual Desktops KCM (desktop count/layout, navigation behavior, switching visuals).
- **Important symbols/config:** Header shows `Project-Id-Version: kcm_kwindesktop`, `Plural-Forms: nplurals=2; plural=(n != 1)`, old `PO-Revision-Date: 2009-01-16`, new template date `2026-04-14`.
- **Dependencies:** Strings are consumed from `desktopsmodel.cpp` and `ui/main.qml`; relies on KDE i18n/`kde-format` and QML UI bindings.
- **Integration role:** Feeds translated labels/tooltips/errors for compositor interaction and virtual desktop settings UI.
- **Risks:** Many untranslated `msgstr ""` and `#, fuzzy` entries; pluralized “Desktop %1” marked fuzzy; likely English fallback and potential UX inconsistency in Telugu.
- **Study notes:** Prioritize untranslated runtime/error strings (`compositor` failures) and high-visibility actions (“Add Desktop”, “Rename”, “Options”).

### FILE: `sources/desktop/kwin/po/te/kcm_kwindecoration.po`
- **Purpose:** Telugu localization for Window Decoration KCM (theme selection, titlebar button configuration, border sizes, helper CLI messaging).
- **Important symbols/config:** Includes strings from `declarative-plugin/buttonsmodel.cpp`, `kwin-applywindowdecoration.cpp`, `ui/*.qml`, `utils.cpp`; old revision (2009) vs template `2026-05-14`.
- **Dependencies:** KDE translation system plus QML/declarative plugin models and the `kwin-applywindowdecoration` command-line tool.
- **Integration role:** Localizes both GUI configuration flow and CLI feedback when applying/listing decoration themes.
- **Risks:** Heavy fuzzy/untranslated coverage, including new privacy-related control (“Hide from screenshots and screen recordings”); one likely wording bug in source-visible text (“Successfully applied the pointer theme…” in window-decoration tool context).
- **Study notes:** Verify terminology consistency for titlebar actions and border-size levels; review new security/privacy strings for accurate Telugu phrasing.

### FILE: `sources/desktop/kwin/po/te/kcm_kwinrules.po`
- **Purpose:** Telugu localization for KWin Window Rules KCM (matching criteria + per-property rule policies like Force/Remember/Apply).
- **Important symbols/config:** Rich rule taxonomy from `rulesmodel.cpp`, policy semantics from `optionsmodel.cpp`, editor/import-export UI in `ui/*.qml`; template date `2026-05-22`.
- **Dependencies:** KCM backend models (`kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`) and QML rule editor components.
- **Integration role:** Critical for expressing rule behavior semantics, warnings, and tooltips that directly affect window-management outcomes.
- **Risks:** Many untranslated/fuzzy items in policy descriptions/tooltips; mistranslation here can cause incorrect user expectations about forced behaviors, focus rules, geometry handling, and capture/privacy exclusions.
- **Study notes:** Highest-value review targets are policy explanation paragraphs and warning texts (focus stealing, geometry override, opacity readability).

### FILE: `sources/desktop/kwin/po/te/kcmkwm.po`
- **Purpose:** Telugu localization for legacy KWin window behavior KCM tabs (Focus, Titlebar/Window actions, Movement, Advanced, Picture-in-picture).
- **Important symbols/config:** Strings mapped from multiple `.ui` forms (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) and `main.cpp` tab labels; template `2026-05-12`.
- **Dependencies:** Qt Designer UI forms, KConfig keys (`kcfg_*`), and KWin behavior modules.
- **Integration role:** Supplies labels/help text for core interaction policies (focus model, click behavior, snapping, placement).
- **Risks:** High fuzzy rate on behavior-critical action labels; ambiguous or outdated wording can invert user understanding (activate/raise/lower/pass click distinctions).
- **Study notes:** Validate consistency between action labels and `whatsThis` explanations, especially inactive/active window action matrices and focus-policy warnings.

### FILE: `sources/desktop/kwin/po/te/kwin.po`
- **Purpose:** Main Telugu localization catalog for KWin runtime, plugins/effects, debug console, helper dialogs, shortcuts/actions, and rule schema labels.
- **Important symbols/config:** Extremely broad coverage: backends (`wayland_output`, `x11_windowed_backend`), core (`iccprofile`), debug UI, helpers (`killer`, `dialoghelper`), plugins, `rulesettings.kcfg`, `useractions.cpp`, desktop switching/action strings; template `2026-05-22`.
- **Dependencies:** Whole KWin stack (core WM/compositor, Wayland/X11 backends, QML/Qt UI, plugin modules, KI18n).
- **Integration role:** Primary localization surface for end-user runtime messages, diagnostics, window menu/actions, and rule metadata used by KCM/rule import-export.
- **Risks:** Translation staleness is severe (2009 revision against 2026 templates); many empty/fuzzy entries in operational/error paths (output management, screencast, ICC parsing, app-not-responding), reducing usability and supportability for Telugu users.
- **Study notes:** Triage by impact: 1) safety/recovery dialogs, 2) window actions/shortcuts, 3) backend/error diagnostics, 4) plugin configuration UI; keep terminology synchronized with `kcm_kwinrules.po` and `kcmkwm.po` for shared concepts.

