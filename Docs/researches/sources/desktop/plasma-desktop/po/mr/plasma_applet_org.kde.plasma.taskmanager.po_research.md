# Research: sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012153-04d826719883`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Marathi (`Language: mr`) gettext catalog for the Plasma Task Manager applet UI, covering task buttons, tooltips, context menus, grouping/sorting behavior, audio controls, desktops/activities actions, and accessibility usage tips.
- **Important symbols/configuration:** Standard PO header fields (`Project-Id-Version`, `POT-Creation-Date: 2026-04-15`, `Plural-Forms: nplurals=2; plural=(n!=1);`). Heavy use of `msgctxt` for disambiguation (`@action:inmenu`, `@info:tooltip`, etc.), plural entries (`msgid_plural`), and many `#, fuzzy` markers plus many empty `msgstr`.
- **Dependencies:** Runtime strings originate from `backend.cpp` and multiple QML files (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`, etc.). Depends on KDE i18n/gettext loading and correct context-based lookup.
- **Integration role:** Supplies localized text for one of the most frequently interacted Plasma components; impacts panel workflow, window management discoverability, and accessibility hints.
- **Risks:** Very old translation revision date (`2013-03-28`) versus new POT date implies major staleness. Untranslated/fuzzy strings can cause English fallback and inconsistent Marathi UX. Context-sensitive actions (move/pin/group/sort) are error-prone if mistranslated.
- **Study notes:** Prioritize high-frequency interaction strings first (context menu actions, grouping/sorting options, tooltip/action hints), then validate plural forms and context collisions (same English text used for different actions/states).

## `sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Marathi translation catalog for the Plasma Trash widget (status text and context-menu actions).
- **Important symbols/configuration:** `POT-Creation-Date: 2025-11-27`, old `PO-Revision-Date: 2013-01-11`, pluralized item count (`One item` / `%1 items`), status/action context split (`@info:status` vs `@action:inmenu`), and some fuzzy entries.
- **Dependencies:** Strings map to `main.qml` states/actions (`Emptying…`, `Open`, `Empty`, `Trash Settings…`), using KDE i18n context keys.
- **Integration role:** Localizes a core desktop affordance with safety-sensitive destructive action semantics (emptying trash).
- **Risks:** Ambiguity between noun/adjective/verb forms of “Empty” can produce confusing UI if context is ignored. Missing translation for settings/action labels degrades consistency in a small but common widget.
- **Study notes:** Verify Marathi distinctions for status vs command text, confirm plural readability, and review obsolete (`#~`) historical strings only as migration context, not active coverage.

## `sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Marathi localization for the Window List applet configuration and placeholder/window-title strings.
- **Important symbols/configuration:** `POT-Creation-Date: 2026-04-15`, old revision date, plural forms present for `ms` entries, contexts for config controls (`@label:listbox`, `@item:inlistbox`, `@info:usagetip`), several untranslated strings.
- **Dependencies:** Bound to `config.qml`, `ConfigGeneral.qml`, and `main.qml`; depends on panel orientation logic and filtering/sorting option labels.
- **Integration role:** Defines user-facing terminology for window filtering/sorting/open-on-hover behavior; directly affects comprehension of task/window selection behavior.
- **Risks:** Option text is semantically dense (desktop/activity/screen/minimized filters, multiple sort modes); weak translation can invert meaning. Accessibility/usagetip strings left untranslated reduce guidance quality.
- **Study notes:** Keep option wording parallel and mutually distinguishable, especially sort-mode variants and “show only windows” filters; validate that `ms` suffix strings remain natural in Marathi UI.

## `sources/desktop/plasma-desktop/po/mr/plasma_runner_plasma-desktop.po`
- **Purpose:** Marathi strings for the Plasma desktop KRunner plugin that opens interactive consoles (Plasma desktop and KWin) and handles keyword-triggered commands.
- **Important symbols/configuration:** Keyword-oriented entries with `msgctxt "Note this is a KRunner keyword"` (`desktop console`, `wm console`, and `:q:` variants), plus action descriptions from `plasma-desktop-runner.cpp`.
- **Dependencies:** Integrated with KRunner matching/execution flow; keyword strings and help text must align with runner behavior.
- **Integration role:** Localizes command discovery/help for power-user workflows (launching script consoles from KRunner).
- **Risks:** Translating keywords can break discoverability or expected command matching depending on runner behavior; incorrect wording in script-path descriptions may mislead users about input format.
- **Study notes:** Treat keyword entries carefully (determine whether they should remain stable tokens or localized aliases), and prioritize accuracy of “interactive console” and “file path to script on disk” phrasing.

## `sources/desktop/plasma-desktop/po/mr/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Large Marathi catalog for Plasma shell desktop package UI: activities, widget configuration/about, panel settings, widget explorer, lockscreen, edit mode, and accessibility strings.
- **Important symbols/configuration:** `POT-Creation-Date: 2026-04-29`, old `PO-Revision-Date: 2013-03-28`, broad `msgctxt` usage for UI semantics and accessibility (`@info:whatsthis`, `@action:button`, `@title:group`, etc.), many empty/fuzzy translations, plural entries for widget counts.
- **Dependencies:** Strings reference many QML modules under `contents/` (activity manager, configuration stack, panel configuration, widget explorer, lockscreen, desktop views). Depends on consistent i18n context resolution across shell subsystems.
- **Integration role:** Central localization layer for core Plasma shell interactions and system-critical surfaces (panel behavior, edit mode, lockscreen prompts, widget management).
- **Risks:** High blast radius from stale/incomplete translations: configuration misunderstandings, accessibility degradation, and lockscreen prompt clarity issues. Technical UI terms (floating/opacity/visibility/layout) need consistent vocabulary.
- **Study notes:** Triage by criticality: lockscreen/auth text first, then panel settings/navigation actions, then widget explorer/about pages. Enforce terminology consistency across repeated concepts (`widgets`, `panel`, `activities`, `shortcuts`, `close/exit`).

