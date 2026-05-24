# Research: sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012137-72a63b1e4acf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.plasma.taskmanager.po`

- **Purpose**: Kazakh (`kk`) localization catalog for the Plasma Task Manager applet UI (task buttons, tooltips, context menus, and settings pages).
- **Important symbols/config**: `Language: kk`, `Plural-Forms: nplurals=1; plural=0;`, many `msgctxt` tags for disambiguation, many `#, fuzzy` markers, and many empty `msgstr`.
- **Functional surface covered**: recent files/places actions, audio mute/unmute controls, task grouping/sorting behavior, scrolling behavior, desktop/activity movement, pin/unpin actions, window management commands, accessibility/tooltips.
- **Dependencies**: KDE i18n/gettext pipeline, QML/C++ source IDs (`backend.cpp`, `qml/*.qml`), runtime lookup by source string + context.
- **Integration role**: supplies user-facing text for Task Manager configuration and runtime menus; missing strings likely fall back to source language.
- **Risks**: translation appears stale (`PO-Revision-Date: 2013`) vs recent POT date (2026); high untranslated coverage can produce mixed-language UX; fuzzy entries may be semantically outdated; context-sensitive strings are easy to mistranslate.
- **Study notes**: prioritize high-frequency UI paths (context menu, config panes, tooltips), resolve `fuzzy` entries first, then fill empty `msgstr`; validate with `msgfmt --check` and in-app context review.

## `sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.plasma.trash.po`

- **Purpose**: Kazakh localization for the Plasma Trash widget.
- **Important symbols/config**: status/action contexts (`@info:status`, `@action:inmenu`), plural entry for item count, obsolete historical entries marked `#~`.
- **Functional surface covered**: widget title, emptying state, item-count status, open/empty/settings menu actions.
- **Dependencies**: `main.qml` string references, KDE gettext catalog loading.
- **Integration role**: controls concise status text shown directly in widget and menu actions, so translation quality strongly affects clarity.
- **Risks**: several fuzzy/empty translations; legacy wording in obsolete entries suggests terminology drift; item-count grammar depends on correct plural-rule handling.
- **Study notes**: verify live wording for status vs verb (“Empty” as state/action), ensure consistency with modern Plasma Trash terminology, cleanly translate `Trash Settings…`.

## `sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.plasma.windowlist.po`

- **Purpose**: Kazakh localization for the Window List applet (open-window chooser and its settings).
- **Important symbols/config**: configuration contexts for display mode, hover-open delay (`ms` labels), filtering and sorting options, placeholder text.
- **Functional surface covered**: active-app display mode (icon/name), open-on-hover timing, window filters (desktop/activity/screen/minimized), sorting strategies.
- **Dependencies**: QML files (`config.qml`, `ConfigGeneral.qml`, `main.qml`) and gettext context matching.
- **Integration role**: enables localized configuration UX and empty-state messaging (“No open windows”).
- **Risks**: mostly untranslated/old; settings-heavy text needs precise terminology to avoid user misconfiguration.
- **Study notes**: standardize translation of “window/task/desktop/activity/screen” across this file and taskmanager file to avoid inconsistent mental model.

## `sources/desktop/plasma-desktop/po/kk/plasma_runner_plasma-desktop.po`

- **Purpose**: Kazakh localization for Plasma desktop KRunner plugin entries that open interactive consoles.
- **Important symbols/config**: keyword triggers (`desktop console`, `wm console`, `... :q:`), descriptions for script-path usage, action titles.
- **Functional surface covered**: launcher keywords and descriptive help text for Plasma desktop and KWin consoles.
- **Dependencies**: `plasma-desktop-runner.cpp`, KRunner plugin metadata/string extraction.
- **Integration role**: affects discoverability and correctness of command-triggered actions in KRunner.
- **Risks**: keyword translations can break expected command behavior if localized incorrectly; mixed translated/non-translated keywords may confuse users.
- **Study notes**: verify whether keywords are intended to stay English for command compatibility; review `:q:` placeholder meaning and keep it intact.

## `sources/desktop/plasma-desktop/po/kk/plasma_shell_org.kde.plasma.desktop.po`

- **Purpose**: Large Kazakh localization catalog for Plasma shell desktop components (activities, panel config, widget explorer, lock screen, applet config dialogs).
- **Important symbols/config**: broad `msgctxt` usage for accessibility/action/state strings; many fuzzy/empty entries; old revision date (2013) vs POT (2026).
- **Functional surface covered**: activity management, applet error/about/config pages, panel positioning/size/visibility/opacity/floating controls, widget install/uninstall flows, lock screen prompts/media controls, edit mode UI.
- **Dependencies**: many QML modules under `contents/`; KDE Frameworks i18n loading and context-specific string resolution.
- **Integration role**: central localization layer for core shell UX; impacts day-to-day system interactions and accessibility text.
- **Risks**: very high stale/untranslated surface in critical system UI; ambiguity between similar actions (“Close”, “Remove”, “Delete Panel”); accessibility labels left untranslated reduce usability.
- **Study notes**: triage by user impact: lock screen + panel settings + widget explorer first; enforce consistent terminology for panel/widget/activity actions; test strings in constrained UI widths to catch truncation issues.

