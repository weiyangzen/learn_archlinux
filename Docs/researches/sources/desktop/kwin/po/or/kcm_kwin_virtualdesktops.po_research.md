# Research: sources/desktop/kwin/po/or/kcm_kwin_virtualdesktops.po

Source group: `group-011103-07f3e540c71d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/or/kcm_kwin_virtualdesktops.po`
- **Purpose:** Oriya localization catalog for the Virtual Desktops KCM UI and related compositor error messages.
- **Important symbols/config:** Header metadata (`Language: or`, `Plural-Forms: nplurals=2; plural=(n!=1);`), contextual labels (`@text:label`, `@action:button`, `@info:tooltip`), pluralized desktop naming (`Desktop %1`), and toggles like wrap-around navigation, per-screen switching, animation/OSD controls.
- **Dependencies:** Strings are sourced from `desktopsmodel.cpp` and `ui/main.qml`, indicating coupling to model-side compositor communication and QML settings UI.
- **Integration role:** Provides end-user text for creating/renaming/removing desktops and configuring desktop-switch behavior.
- **Risks:** `msgstr` values are empty throughout; translation state appears stale (`PO-Revision-Date: 2009`) despite 2026 POT date.
- **Study notes:** Preserve placeholders and plural handling (`%1`, `%1 ms`), and keep warning text semantics intact for external-change overwrite notice.

## `sources/desktop/kwin/po/or/kcm_kwindecoration.po`
- **Purpose:** Oriya localization for Window Decoration KCM, titlebar button customization UI, and `kwin-applywindowdecoration` CLI messaging.
- **Important symbols/config:** Button roles (`Window menu`, `Minimize`, `Hide from screenshots...`), border-size labels from `utils.cpp`, and CLI guidance/errors for resolving/applying themes.
- **Dependencies:** `declarative-plugin/buttonsmodel.cpp`, `kcm.cpp`, `kwin-applywindowdecoration.cpp`, QML UI files, `utils.cpp`.
- **Integration role:** User-facing text for theme selection, border sizing, and titlebar button behavior; also terminal feedback for scripted theme changes.
- **Risks:** Untranslated strings across interactive and CLI flows; terminology consistency is important (e.g., titlebar action names reused elsewhere).
- **Study notes:** One message says “Successfully applied the pointer theme %1” in window-decoration context; likely source-text inconsistency worth upstream verification during QA.

## `sources/desktop/kwin/po/or/kcm_kwinrules.po`
- **Purpose:** Oriya localization for the KWin Rules editor (window/application-specific rule matching and enforcement).
- **Important symbols/config:** Match strategies (`Exact`, `Substring`, `Regular expression`), rule-application modes (`Apply initially`, `Apply now`, `Remember`, `Force`, etc.), large property taxonomy (Window matching, Size & Position, Arrangement & Access, Appearance & Fixes), and extensive KUIT tooltips.
- **Dependencies:** `kcmrules.cpp`, `rulesmodel.cpp`, `optionsmodel.cpp`, plus QML editors/import-export UI (`RulesEditor.qml`, `ValueEditor.qml`, `main.qml`).
- **Integration role:** Defines UI text for creating, detecting, editing, importing, and exporting `.kwinrule` rule sets.
- **Risks:** High semantic density; mistranslation can change behavior meaning (focus policy, geometry override, shortcut blocking). Entire catalog currently untranslated.
- **Study notes:** Keep `%1` placeholders, plural forms (`%1 selected`, `After %1 seconds`), and KUIT markup (`<nl/>`, `<interface>`, `<shortcut>`) structurally correct.

## `sources/desktop/kwin/po/or/kcmkwm.po`
- **Purpose:** Oriya localization for the general KWin window behavior KCM (focus, titlebar/window actions, movement/snapping, advanced desktop behavior, PiP).
- **Important symbols/config:** Many `kcfg_*` option labels from `.ui` forms: focus policies, focus stealing prevention levels, click/wheel action mappings, snap zones (`px`), delays (`ms`), virtual desktop activation behavior, PiP corner/margin.
- **Dependencies:** Primarily Qt Designer UI files (`actions.ui`, `mouse.ui`, `focus.ui`, `moving.ui`, `advanced.ui`, `pip.ui`) plus `main.cpp` tab labels and `windows.cpp` policy descriptions.
- **Integration role:** Human-readable configuration layer over core window-management policy knobs.
- **Risks:** Large action matrix with opposite actions (raise/lower, active/inactive) is error-prone in translation; stale header date vs 2026 template indicates likely drift.
- **Study notes:** Preserve accelerator markers (`&`), embedded HTML help text, and unit suffixes exactly.

## `sources/desktop/kwin/po/or/kwin.po`
- **Purpose:** Main Oriya catalog for KWin core runtime, diagnostics, helpers, effects/plugins, input/debug tooling, window actions, and rules schema labels.
- **Important symbols/config:** Broad coverage: backend/runtime messages, ICC profile validation errors, debug console event vocabulary, helper dialogs (`Not Responding`, kill/terminate flows), plugin configuration/action labels, output-management errors, virtual desktop switching commands, and `rulesettings.kcfg`/`rulebooksettingsbase.kcfg` labels.
- **Dependencies:** Very wide source surface (`core/*`, `wayland/*`, `debug_console*`, `helpers/*`, `plugins/*`, `tabbox/*`, `useractions.cpp`, `virtualdesktops.cpp`, KCFG files).
- **Integration role:** Central i18n layer for almost all user-visible KWin text, from normal UX to debugging and failure handling.
- **Risks:** Untranslated catalog impacts critical prompts and troubleshooting clarity; many placeholders/contexts/markup variants raise breakage risk if translated inconsistently.
- **Study notes:** Prioritize consistent terminology across KWin and KCM catalogs (desktop/focus/fullscreen/rules), and verify msgctxt-sensitive duplicates plus plural forms before shipping.

