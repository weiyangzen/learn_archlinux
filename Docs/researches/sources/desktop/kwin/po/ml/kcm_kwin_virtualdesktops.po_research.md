# Research: sources/desktop/kwin/po/ml/kcm_kwin_virtualdesktops.po

Source group: `group-011079-b246a8043eb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ml/kcm_kwin_effects.po`
- **Purpose:** Malayalam localization for the KWin Effects KCM UI (`ui/Effect.qml`, `ui/main.qml`), including effect metadata, configure actions, and filter controls.
- **Important symbols/config:** Standard PO header (`Language: ml`, plural rule `nplurals=2`), many active entries have empty `msgstr`, and one obsolete translated string (`Search...`).
- **Dependencies:** KDE i18n/Gettext pipeline; source strings from QML with context markers like `@action:button` and `@info:tooltip`.
- **Integration role:** Supplies runtime labels/buttons for effects configuration and “Get New…” discovery flow.
- **Risks:** High untranslated coverage means fallback to English; context-sensitive UI text may feel mixed-language.
- **Study notes:** Prioritize translating active entries first; ignore obsolete `#~` unless upstream reintroduces them.

## FILE: `sources/desktop/kwin/po/ml/kcm_kwin_scripts.po`
- **Purpose:** Malayalam strings for KWin Scripts KCM, especially script import/install/delete and error/success reporting.
- **Important symbols/config:** `%1` placeholders in status/error text; `msgctxt` clarifies semantic use (error message vs script name); most `msgstr` empty.
- **Dependencies:** `module.cpp` backend actions and `ui/main.qml` buttons; KDE format placeholders.
- **Integration role:** Localizes file import workflow (`*.kwinscript`) and script management UX.
- **Risks:** Untranslated error paths reduce usability; placeholder mishandling can break message clarity.
- **Study notes:** Validate placeholder preservation exactly (`%1`), then translate high-frequency actions (`Install`, `Delete`, `Import`).

## FILE: `sources/desktop/kwin/po/ml/kcm_kwin_virtualdesktops.po`
- **Purpose:** Malayalam localization for virtual desktop management (rows, add/rename/remove desktop, switching options, compositor errors).
- **Important symbols/config:** Contains pluralized `"Desktop %1"` with `msgid_plural`; `#, fuzzy` flags indicate uncertain translations; very old PO revision date vs very new POT date.
- **Dependencies:** `desktopsmodel.cpp` and `ui/main.qml`; compositor-facing error messages.
- **Integration role:** User-facing language for core workspace layout behavior and conflict warning when settings changed externally.
- **Risks:** Stale and fuzzy entries can produce wrong or missing Malayalam terms; plural handling must stay valid.
- **Study notes:** Review fuzzy entries first (`Desktop %1`, `Add Desktop`); test plural display and conflict-warning readability.

## FILE: `sources/desktop/kwin/po/ml/kcm_kwindecoration.po`
- **Purpose:** Localization for window decoration KCM, including titlebar buttons, border sizes, theme selection, and CLI helper messages.
- **Important symbols/config:** Broad coverage across C++/QML/CLI text; many new strings (e.g., screenshot-hiding button) untranslated; several fuzzy legacy mappings.
- **Dependencies:** `buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, QML UI files, utils border-size labels.
- **Integration role:** Bridges both GUI configuration and command-line theme-apply tool messaging.
- **Risks:** Terminology drift (window/button/action names), untranslated security/privacy-related text, and potential confusion from fuzzy old equivalents.
- **Study notes:** Align vocabulary for “titlebar/window menu/border/theme”; verify CLI strings with placeholders and quoted theme names.

## FILE: `sources/desktop/kwin/po/ml/kcm_kwinrules.po`
- **Purpose:** Localization for KWin Window Rules editor: rule matching, property enforcement modes, import/export, and advanced behavior tooltips.
- **Important symbols/config:** Very large catalog; extensive `msgctxt`/`kde-kuit-format` tooltips; plural forms for selection counters and delays; many untranslated/fuzzy entries.
- **Dependencies:** `kcmrules.cpp`, `optionsmodel.cpp`, `rulesmodel.cpp`, multiple QML editors/dialog loaders.
- **Integration role:** Critical for power-user rule authoring (matching class/title/type, force/apply/remember semantics, focus/compositing/tearing controls).
- **Risks:** This file has high semantic density; mistranslation can change perceived rule behavior (e.g., “Force temporarily”, focus-protection levels). Tooltip markup (`<nl/>`, `<interface>`, `<shortcut>`) must remain intact.
- **Study notes:** Treat as high-priority QA target: preserve markup and `%1`; review policy/action terms for consistency across all rule properties.

## FILE: `sources/desktop/kwin/po/ml/kcm_kwintabbox.po`
- **Purpose:** Localization for task/window switcher (Alt+Tab) settings, preview, filtering, shortcuts, and visualization timing.
- **Important symbols/config:** Mix of code and `.ui` strings; includes translated app-name contexts (`Dolphin`, `Konqueror`, etc.) and many empty translations.
- **Dependencies:** `layoutpreview.cpp`, `main.cpp`, `shortcutsettings.cpp`, and `main.ui` widget text/tooltips.
- **Integration role:** Defines language for window switch navigation model (sorting/filtering/screen scope), shortcut labels, and effect options.
- **Risks:** Untranslated options in dense settings panels reduce discoverability; inconsistent terms for desktop/activity/screen scopes can confuse users.
- **Study notes:** Translate grouping labels and filter options first; ensure shortcut action pairs (forward/reverse, main/alternative) remain distinguishable.

## FILE: `sources/desktop/kwin/po/ml/kcmkwincommon.po`
- **Purpose:** Shared Malayalam strings used by multiple KWin modules (effect categories, generic scripted-config errors, team attribution).
- **Important symbols/config:** Small but central file; contains category headers and metadata/file-load error messages.
- **Dependencies:** `effectsmodel.cpp`, `genericscriptedconfig.cpp`.
- **Integration role:** Provides common vocabulary reused across KWin KCM UIs and script configuration diagnostics.
- **Risks:** Missing shared terms propagate inconsistent English fallback across modules.
- **Study notes:** Standardize category terms here first to improve global consistency across dependent KCMs.

## FILE: `sources/desktop/kwin/po/ml/kcmkwinscreenedges.po`
- **Purpose:** Localization for active screen edges/corners and touch-edge gestures, including actions, delays, barriers, and tiling behavior.
- **Important symbols/config:** Action list includes overview/grid/window-switching variants; both `main.ui` and `touch.ui` messaging; mix of translated and untranslated entries.
- **Dependencies:** `main.cpp`, `touch.cpp`, UI forms for mouse and touch configurations.
- **Integration role:** Localizes gesture-triggered desktop/window control behavior in multi-screen environments.
- **Risks:** Terminology mismatch in action variants (`%1 - Current Desktop` etc.) can obscure what scope an action affects; barrier/edge explanations are long and easy to mistranslate.
- **Study notes:** Verify scope qualifiers (“All/Current”) and unit-bearing fields (`ms`, `px`, `%`) for clarity and consistency.

## FILE: `sources/desktop/kwin/po/ml/kcmkwm.po`
- **Purpose:** Large localization file for general KWin window behavior settings: focus policy, titlebar/mouse actions, movement/snapping, advanced placement, and picture-in-picture defaults.
- **Important symbols/config:** Extensive `.ui`-driven strings across tabs (`Focus`, `Titlebar Actions`, `Window Actions`, `Movement`, `Advanced`, `Picture-in-picture`); many fuzzy entries and legacy obsolete blocks.
- **Dependencies:** `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`, plus explanatory text from `windows.cpp` and tab labels from `main.cpp`.
- **Integration role:** Core localization surface for default window interaction model in Plasma/KWin.
- **Risks:** High behavioral impact if action labels are ambiguous (activate/raise/lower/move/resize); focus-policy descriptions are nuanced and easy to misinterpret; stale fuzzies can mask regressions in new options.
- **Study notes:** Prioritize exact wording in behavior-critical controls and long focus-policy explanations; maintain consistency with `kcm_kwinrules.po` terminology for shared concepts (focus stealing, placement, desktops).

