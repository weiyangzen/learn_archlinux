# Research: sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012297-36da83707066`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.taskmanager.po`

- **Purpose**: Serbian Latin localization catalog for the Plasma Task Manager applet (task buttons, context menus, tooltips, config UI, media/audio controls).
- **Important symbols/config**:
  - PO header includes `Language: sr@latin`, 4-form Serbian plural rule in `Plural-Forms`.
  - Heavy use of `msgctxt` for UI disambiguation (`@action:inmenu`, `@info:tooltip`, etc.).
  - Many `#, fuzzy` entries and multiple empty `msgstr` indicate incomplete/stale translations.
  - References span `backend.cpp` and many QML files (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`).
- **Dependencies**:
  - KDE i18n stack (`kde-format`, gettext PO tooling).
  - Runtime strings consumed by Plasma Task Manager backend/QML components.
- **Integration role**:
  - Supplies end-user text for task grouping/sorting behavior, desktop/activity actions, window controls, recent files/places, and accessibility/tooltips.
- **Risks**:
  - `PO-Revision-Date` (2017) is far older than `POT-Creation-Date` (2026), so newer features are undertranslated.
  - `fuzzy` mappings from older source strings can produce semantically wrong UI text.
  - Missing strings degrade UX and accessibility consistency.
- **Study notes**:
  - Prioritize audit of all fuzzy/empty entries tied to newer behaviors (audio indicators, multi-row/column logic, accessibility hints).
  - Validate pluralized notifications and `%1` substitutions in Serbian grammar.

---

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.trash.po`

- **Purpose**: Serbian Latin localization for the Plasma Trash widget (status text + context menu actions).
- **Important symbols/config**:
  - Same Serbian 4-form plural setup.
  - Key states/actions: widget title, `Emptying…`, item count plural, `Open`, `Empty`, `Trash Settings…`.
  - Contains fuzzy flags on core state/action strings.
- **Dependencies**:
  - `main.qml` strings in Trash plasmoid.
  - KDE gettext pipeline.
- **Integration role**:
  - Controls visible state text and menu action labels for trash interaction.
- **Risks**:
  - Old revision date (2016) vs POT 2025 suggests drift.
  - Fuzzy translation on critical words like “Empty” (state vs verb) can cause ambiguity.
- **Study notes**:
  - Confirm contextual separation of noun/state/action forms for “Empty”.
  - Recheck plural item count correctness for all 4 plural slots.

---

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.windowlist.po`

- **Purpose**: Serbian Latin localization for the Window List applet and its configuration.
- **Important symbols/config**:
  - Strings cover display mode (`Icon and name`/`Icon`/`Name`), hover-open delay (`%1 ms`), window filtering, and sorting modes.
  - Includes accessibility/usagetip contexts and placeholder text (`No open windows`).
  - Many untranslated `msgstr ""` entries.
- **Dependencies**:
  - `config.qml`, `ConfigGeneral.qml`, `main.qml` in window list plasmoid.
  - KDE i18n runtime for QML.
- **Integration role**:
  - Defines user-facing configuration language and empty-state UI for window list behavior.
- **Risks**:
  - Large untranslated surface likely exposes English fallback in Serbian locale.
  - Timing/unit strings (`ms`) and sort labels need consistent localization for clarity.
- **Study notes**:
  - Focus first on config labels/options users see frequently.
  - Verify context-sensitive wording for desktop/activity/screen filtering.

---

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_runner_kwin.po`

- **Purpose**: Serbian Latin localization for the KRunner plugin that opens KWin debug console.
- **Important symbols/config**:
  - Minimal catalog with two strings:
    - Action label: `Open KWin debug console`
    - Description: opens KWin debug console.
- **Dependencies**:
  - `kwin-runner.cpp` (runner metadata/action text).
  - KRunner + KDE i18n.
- **Integration role**:
  - Localized discoverability and action text in launcher/search workflows.
- **Risks**:
  - Small file, low complexity; main risk is terminology consistency for “debug console” across related runners.
- **Study notes**:
  - Compare wording with `plasma_runner_plasma-desktop.po` to keep “interactive/debug console” naming coherent.

---

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_runner_plasma-desktop.po`

- **Purpose**: Serbian Latin localization for Plasma desktop/KWin interactive console runner keywords and descriptions.
- **Important symbols/config**:
  - Contains KRunner keywords (`desktop console`, `wm console`, and `:q:` forms) plus action/description text.
  - `msgctxt` explicitly marks entries as KRunner keywords, so translation affects command matching/discovery.
- **Dependencies**:
  - `plasma-desktop-runner.cpp`.
  - KRunner parser behavior + KDE i18n.
- **Integration role**:
  - Enables localized invocation of desktop/KWin interactive consoles via runner queries.
- **Risks**:
  - Very old revision date (2012) may not match modern keyword expectations.
  - Translating keywords can impact usability if users expect English commands; discoverability depends on runner matching strategy.
- **Study notes**:
  - Validate whether both localized and original keywords are accepted in current runtime.
  - Keep “wm” abbreviation interpretation consistent with Serbian terminology notes.

---

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_shell_org.kde.plasma.desktop.po`

- **Purpose**: Large Serbian Latin localization catalog for the Plasma desktop shell UI (activities, panel config, widget explorer, lock screen, applet config, edit mode).
- **Important symbols/config**:
  - Broad coverage across many QML modules under `contents/`.
  - High density of modern context markers (`@title:group`, `@action:button`, accessibility texts, tooltips).
  - Many fuzzy/untranslated entries; obsolete strings kept in `#~` history.
  - Header shows major staleness: revision 2017 vs POT 2026.
- **Dependencies**:
  - Plasma shell QML components (activity manager, panel config, widget explorer, lockscreen, containment configuration).
  - KDE localization framework and accessibility text consumers.
- **Integration role**:
  - Core locale layer for shell-level workflows: panel setup, widget management, lock/unlock messaging, activity management, and edit mode operations.
- **Risks**:
  - Missing translations in high-traffic UI paths (panel settings, lock screen actions) harm usability.
  - Accessibility strings left untranslated reduce assistive-tech quality.
  - Fuzzy carryovers may mislabel new behavior (e.g., visibility/opacity/floating options).
- **Study notes**:
  - Triage by UX criticality: lock screen, panel settings, widget explorer actions first.
  - Validate terminology consistency for panel geometry/visibility modes.
  - Review `#~` obsolete entries to avoid reintroducing deprecated wording.

---

## `sources/desktop/plasma-desktop/po/sr@latin/plasmaactivitymanager.po`

- **Purpose**: Serbian Latin localization for Plasma Activity Manager time-relative labels and activity-switch actions.
- **Important symbols/config**:
  - Relative-time strings in `sortedactivitiesmodel.cpp` with pluralized months/days/hours/minutes.
  - Action strings in `switcherbackend.cpp`: forward/reverse activity traversal.
- **Dependencies**:
  - Activity manager models/backend.
  - KDE plural handling with Serbian 4-form rule.
- **Integration role**:
  - Provides human-readable recency grouping and switcher command labels in activity UI/navigation.
- **Risks**:
  - Temporal phrasing must stay grammatically correct across plural forms; small mistakes are very visible.
  - Old revision date (2016) vs POT 2025 may miss new strings (not shown here but likely).
- **Study notes**:
  - Re-verify all plural forms with sample values (`1, 2, 5, 21` etc.).
  - Check consistency between “ago” phrasing variants (“pre X”, “ranije”) for UI uniformity.

