# Research: sources/desktop/kwin/po/bn_IN/kcm_kwin_virtualdesktops.po

Source group: `group-010960-7f614286b41c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/bn_IN/kcm_kwin_virtualdesktops.po`
- **Purpose:** Bengali (India) localization for the KWin Virtual Desktops KCM (desktop count/layout, rename/add/remove, compositor error messages).
- **Important symbols/configuration:** PO header (`Language: bn_IN`, `Plural-Forms: nplurals=2`), many `msgctxt` UI contexts, fuzzy pluralized `"Desktop %1"`, numerous empty `msgstr` for new QML strings, legacy obsolete entries under `#~`.
- **Dependencies:** Gettext/KI18n pipeline; source strings from `desktopsmodel.cpp` and `ui/main.qml`.
- **Integration role:** Supplies runtime translations for System Settings’ Virtual Desktops module; untranslated strings fall back to source language.
- **Risks:** Very old revision date (2009) vs POT 2026; high untranslated/fuzzy count; potential UX inconsistency and mixed-language UI.
- **Study notes:** Prioritize untranslated warnings/tooltips and action buttons; verify plural handling for `%1` desktop labels.

## `sources/desktop/kwin/po/bn_IN/kcm_kwindecoration.po`
- **Purpose:** Localization for KWin window decoration settings (titlebar buttons, border sizes, theme management, CLI helper text).
- **Important symbols/configuration:** Strings from `buttonsmodel.cpp`, `ui/*.qml`, `utils.cpp`, and `kwin-applywindowdecoration.cpp`; many fuzzy mappings and many empty translations.
- **Dependencies:** KCM UI + declarative plugin models + theme apply utility.
- **Integration role:** Drives localized labels for decoration editing and theme application feedback.
- **Risks:** Outdated translations can mislabel controls (button semantics matter); untranslated operational/error strings reduce diagnosability.
- **Study notes:** Normalize terminology for titlebar actions (`Keep above/below`, screenshot-hiding button) and border-size ladder (`Tiny` → `Oversized`).

## `sources/desktop/kwin/po/bn_IN/kcm_kwinrules.po`
- **Purpose:** Localization for the Window Rules editor (matching criteria, rule policy modes, import/export, property editors).
- **Important symbols/configuration:** Extensive `rulesmodel.cpp` property catalog, `optionsmodel.cpp` rule modes (`Apply initially`, `Force`, `Remember`, etc.), QML editor strings, pluralized UI counters with empty `msgstr`.
- **Dependencies:** KWin rules engine UI and rule matching semantics; Gettext contexts/tooltips.
- **Integration role:** Critical for rule authoring clarity; labels map directly to behavior-affecting rule types.
- **Risks:** Large untranslated surface in tooltips and warnings; fuzzy entries on core concepts (`Match`, `Window matching`) can cause misconfiguration.
- **Study notes:** Translate policy/tooltips first (high behavioral impact), then matching fields and import/export flow strings.

## `sources/desktop/kwin/po/bn_IN/kcmkwm.po`
- **Purpose:** Localization for general window behavior KCM (focus policy, titlebar/window actions, movement/snap, advanced, picture-in-picture).
- **Important symbols/configuration:** UI-bound `kcfg_*` keys across `actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`; explanatory policy text in `windows.cpp`; tab labels in `main.cpp`.
- **Dependencies:** Qt Designer `.ui` resources + KConfigXT-backed options.
- **Integration role:** Localizes high-frequency behavior settings used to control core interaction model.
- **Risks:** Many fuzzy/untranslated entries for nuanced interaction semantics (`activate/raise/pass click`, focus policies); ambiguity can lead to wrong user choices.
- **Study notes:** Ensure consistent verb mapping across click/raise/lower/minimize terminology and accelerator keys (`&`) uniqueness.

## `sources/desktop/kwin/po/bn_IN/kwin.po`
- **Purpose:** Main KWin runtime localization: compositor/backend messages, debug console/event labels, helpers/dialogs, plugin configs, user actions/shortcuts, rule schema labels.
- **Important symbols/configuration:** Very broad coverage (`wayland`, `x11`, `debug_console`, `helpers/killer`, `plugins/*`, `useractions.cpp`, `rulesettings.kcfg`); heavy use of `msgctxt`; many untranslated modern strings.
- **Dependencies:** Nearly all KWin subsystems and effect plugins; KI18n runtime loading.
- **Integration role:** Primary bn_IN language layer for KWin operational UX, diagnostics, and command/action names.
- **Risks:** PO revision is very old (2008) vs POT 2026; untranslated security/safety prompts (remote input control, termination dialogs, screen capture controls) and Wayland errors are high-impact.
- **Study notes:** Prioritize translation of safety-critical prompts and action names, then compositor/backend errors, then debug/developer-facing strings.

