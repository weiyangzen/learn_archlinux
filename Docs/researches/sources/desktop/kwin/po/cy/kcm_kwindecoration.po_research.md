# Research: sources/desktop/kwin/po/cy/kcm_kwindecoration.po

Source group: `group-010977-f6ac25df2cff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/cy/kcm_kwindecoration.po`

- **Purpose**: Welsh (`cy`) localization catalog for the KWin Window Decoration KCM and related UI/CLI strings (titlebar buttons, border size, theme selection/apply flow).
- **Important symbols/config**:
  - Gettext header metadata: `Project-Id-Version: kcmkwindecoration`, `Language: cy`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - `#, fuzzy` markers indicate uncertain/outdated translations.
  - `msgctxt` is used for disambiguation (e.g., border size display and checkbox/tooltips).
  - Obsolete entries (`#~`) preserve historical strings.
- **Dependencies**:
  - Extracted from C++/QML sources (`declarative-plugin/buttonsmodel.cpp`, `ui/*.qml`, `utils.cpp`, `kwin-applywindowdecoration.cpp`).
  - KDE i18n pipeline (`kde-format`, KUIT contexts).
- **Integration role**: Supplies localized text in System Settings for window decoration theme selection, titlebar button customization, and border size labels.
- **Risks**:
  - Very old `PO-Revision-Date` (2004) vs 2026 template date; many new strings are untranslated (`msgstr ""`) or fuzzy.
  - Mixed legacy terminology may cause inconsistent UI wording.
  - CLI/help/error strings untranslated can reduce usability in localized sessions.
- **Study notes**:
  - Prioritize translation of active non-obsolete strings with empty `msgstr`.
  - Re-validate fuzzy items where source meaning changed (e.g., menu/button semantics).
  - Check accelerator consistency (`&`) after updates.

## FILE: `sources/desktop/kwin/po/cy/kcm_kwinrules.po`

- **Purpose**: Welsh localization for KWin Rules KCM (window matching + per-property rule behaviors + import/export editor UI).
- **Important symbols/config**:
  - Rule behavior vocabulary in `optionsmodel.cpp`: `Apply initially`, `Apply now`, `Remember`, `Do not affect`, `Force`, `Force temporarily`.
  - Property groups in `rulesmodel.cpp`: `Window matching`, `Size & Position`, `Arrangement & Access`, `Appearance & Fixes`.
  - Extensive `msgctxt`/KUIT tooltip content for behavioral semantics.
  - Pluralized UI strings in QML (`msgid_plural`) for selection counts and delays.
- **Dependencies**:
  - C++ model layer (`kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`) + QML editor (`ui/main.qml`, `ui/RulesEditor.qml`, etc.).
  - KDE translation formatting (`kde-format`, `kde-kuit-format`).
- **Integration role**: Localizes the rule authoring workflow that controls window placement, focus, visibility, compositing, shortcuts, and capture/privacy flags.
- **Risks**:
  - High semantic sensitivity: mistranslation can mislead users on intrusive behaviors (focus stealing, global shortcuts, screenshot hiding).
  - Numerous untranslated/fuzzy entries likely cause mixed-language UI.
  - Old PO revision suggests drift from current feature set and terminology.
- **Study notes**:
  - Treat tooltip-rich strings as high-priority QA targets.
  - Verify plural forms are correctly filled for Welsh in active strings.
  - Compare duplicated concepts with `kwin.po`/`rulesettings.kcfg` for consistency.

## FILE: `sources/desktop/kwin/po/cy/kcmkwm.po`

- **Purpose**: Welsh localization for KWin window behavior configuration module (focus, titlebar/window actions, movement/snap zones, advanced behavior, PiP settings).
- **Important symbols/config**:
  - Many `kcfg_*` keys referenced in UI labels map directly to persisted behavior settings (focus policy, snap zones, auto-raise timing, modifier-action bindings).
  - Rich UI coverage across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`.
  - `main.cpp` tab labels indicate module navigation structure.
- **Dependencies**:
  - Qt Designer `.ui` forms + descriptive strings from `windows.cpp`.
  - KDE i18n extraction with accelerators and formatted help text.
- **Integration role**: Provides localized control-surface text for core interaction policy (how windows focus, raise, move, and respond to mouse/titlebar actions).
- **Risks**:
  - Old translation base (2004) plus many fuzzy/untranslated updates introduces inconsistent UX in a settings-heavy module.
  - Accelerator collisions are possible after source-string churn.
  - Policy descriptions are nuanced; ambiguity can cause unintended system behavior.
- **Study notes**:
  - Validate terminology consistency for focus policies across all tabs.
  - Recheck action labels that changed from legacy wording (raise/lower/activate variants).
  - Confirm new PiP and multiscreen strings are fully localized.

## FILE: `sources/desktop/kwin/po/cy/kwin.po`

- **Purpose**: Main Welsh localization catalog for KWin runtime: compositor/backend messages, window actions, debug console, plugin configs, rules schema labels, shortcuts, and operational prompts.
- **Important symbols/config**:
  - Broad coverage across core (`main.cpp`, `useractions.cpp`, `workspace.cpp`, `wayland/*`, `xwayland/*`) and many plugins (`overview`, `windowview`, `screencast`, `zoom`, etc.).
  - Heavy use of `msgctxt` for action/keyword disambiguation (including KRunner keywords and shortcut names).
  - Includes admin/diagnostic/error text (ICC profile failures, PipeWire failures, output management errors, crash notices).
  - Contains labels for rules KConfig schema (`rulesettings.kcfg`, `rulebooksettingsbase.kcfg`).
- **Dependencies**:
  - KWin core C++ + QML/UI plugin assets + KConfig schema extraction.
  - KDE localization stack for runtime UI, dialogs, and command descriptions.
- **Integration role**: Central translation layer for end-user interaction and troubleshooting across the compositor/window manager.
- **Risks**:
  - `PO-Revision-Date` is 2003 while template is 2026: very high staleness, many untranslated strings, and likely large English fallback.
  - Safety/decision prompts (terminate app, fullscreen/no-border warnings, permissions) must be precise; partial translation can mislead.
  - Massive scope increases consistency risk across repeated concepts (window actions, desktops, screens, focus/tiling terms).
- **Study notes**:
  - Prioritize high-impact domains first: `useractions.cpp`, kill dialogs, security/permission prompts, and output errors.
  - Standardize core action glossary (move/resize/maximize/minimize/keep above/below/fullscreen) across all KWin catalogs.
  - Use obsolete entries only as reference; avoid reviving outdated terminology without source validation.

