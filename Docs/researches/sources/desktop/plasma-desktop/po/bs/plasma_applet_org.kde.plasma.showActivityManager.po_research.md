# Research: sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011958-f2f6cc8b25d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Bosnian localization catalog for the Plasma Input Method panel applet (`org.kde.plasma.kimpanel`), covering UI labels, config UI, context menu, and placeholder text.
- **Important symbols/config:** `msgctxt` is used heavily for disambiguation (e.g., `@title:group`, `@option:radio`, `@action:inmenu`); plural formula for Bosnian is defined in header; multiple entries are marked `#, fuzzy`.
- **Dependencies:** Bound to QML sources like `qml/ConfigAppearance.qml`, `qml/ContextMenu.qml`, `qml/main.qml`; depends on KDE i18n extraction/runtime (`kde-format`).
- **Integration role:** Supplies translated strings for appearance settings (orientation, font, icon size) and input-method control actions (configure/reload/exit/show/hide).
- **Risks:** Many untranslated `msgstr ""` entries and fuzzy mappings suggest outdated/incomplete localization; old `PO-Revision-Date` (2015) vs recent `POT-Creation-Date` (2026) indicates drift.
- **Study notes:** Verify fuzzy entries tied to changed context, especially placeholders and config labels; prioritize completion of empty strings in configuration-heavy paths.

## `sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Bosnian translations for the Pager applet (virtual desktops/activities switcher).
- **Important symbols/config:** Config groups for layout, text display mode, wrapping navigation, and behavior when selecting current activity/desktop; pluralized tooltip entries for window counts.
- **Dependencies:** QML files `qml/configGeneral.qml` and `qml/main.qml`; relies on activity and virtual desktop concepts from Plasma shell.
- **Integration role:** Localizes both settings UI and runtime tooltips/context-menu actions (add/remove desktop, configure activities/desktops, switch labels).
- **Risks:** Mixed translation quality (`fuzzy` tags, untranslated strings) can create inconsistent UX; legacy translations may mismatch newer activity-vs-desktop wording.
- **Study notes:** Audit plural forms and tooltip sentence fragments because they are assembled dynamically and context-sensitive.

## `sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for the “Show Activity Manager” applet, including appearance options and tooltip text.
- **Important symbols/config:** Radio options for icon style and checkbox for showing current activity name; context menu action `&Configure Activities…`.
- **Dependencies:** QML files `ConfigAppearance.qml`, `main.qml`; tied to Plasma Activity Manager components.
- **Integration role:** Controls user-facing strings for launching/opening activity manager and indicating current activity.
- **Risks:** Several fuzzy entries reuse older “Show Activity Manager” translations in new contexts; likely semantic inaccuracies.
- **Study notes:** Re-translate fuzzy options that now distinguish icon variants/title visibility, not just action launch text.

## `sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Bosnian strings for the Show Desktop applet, including minimize-all and peek-at-desktop modes.
- **Important symbols/config:** Distinct action/tooltip pairs in `MinimizeAllController.qml` and `PeekController.qml`; accessible indicator label in `main.qml`.
- **Dependencies:** Applet QML controllers for two behaviors (persistent minimize vs temporary peek).
- **Integration role:** Provides user-facing action labels and explanatory subtitles for desktop reveal behavior.
- **Risks:** Almost all current strings are untranslated, so UI may fall back to English despite older obsolete translations below.
- **Study notes:** Keep terminology consistent between “Restore/Minimize All” and “Peek/Stop Peeking” to avoid mode confusion.

## `sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large Bosnian localization file for Task Manager applet UI, behavior settings, context menus, tooltips, and backend recent-items labels.
- **Important symbols/config:** Extensive `msgctxt` usage for sentence-completion fragments, menu actions, accessibility labels, and pluralized notifications; includes backend C++ strings (`backend.cpp`) and many QML modules.
- **Dependencies:** Hybrid dependency on C++ backend (`backend.cpp`) and QML frontend (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`).
- **Integration role:** Central i18n layer for task grouping/sorting, interaction behaviors (click/middle-click/scroll), media controls, desktop/activity movement, pinning, and accessibility messaging.
- **Risks:** Very high untranslated surface area plus fuzzy legacy mappings; sentence-fragment design increases grammatical risk in Bosnian if context is wrong.
- **Study notes:** Prioritize fragment-based entries in behavior settings and plural user-notification strings; validate accelerator markers (`&`) and accessibility text coherence.

## `sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Bosnian localization for Trash widget status and context-menu actions.
- **Important symbols/config:** Status states include `Emptying…`, item count pluralization, and empty state; actions include `Open`, `Empty`, `Trash Settings…`.
- **Dependencies:** `main.qml` only in snippet; runtime depends on trash state provider.
- **Integration role:** Displays concise state text in panel/widget and localizes basic trash operations.
- **Risks:** Newer strings (e.g., settings action) remain untranslated; fuzzy flags on core labels may preserve older but imperfect wording.
- **Study notes:** Recheck pluralized item-count formatting for line-break differences between old obsolete entries and current single-line status model.

## `sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet configuration and empty-state/runtime labels.
- **Important symbols/config:** Config toggles for active-app display mode, hover-open delay (`ms` pluralized), filtering by desktop/activity/screen/minimized, and sort modes.
- **Dependencies:** `config.qml`, `ConfigGeneral.qml`, `main.qml`; applet behavior depends on panel orientation and placement (panel vs desktop).
- **Integration role:** Supplies strings for list-view window switcher configuration and “No open windows” placeholder.
- **Risks:** Many untranslated entries; context-sensitive guidance strings about vertical panel/desktop mode could be lost if untranslated.
- **Study notes:** Validate unit/plural handling for milliseconds and ensure filter/sort terminology matches Task Manager vocabulary.

## `sources/desktop/plasma-desktop/po/bs/plasma_runner_plasma-desktop.po`
- **Purpose:** Bosnian translation for Plasma desktop KRunner plugin that opens interactive consoles for Plasma desktop and KWin.
- **Important symbols/config:** Trigger keywords (`desktop console`, `wm console`, and `:q:` forms), descriptive help text, and action labels for opening consoles.
- **Dependencies:** C++ source `plasma-desktop-runner.cpp`; integrated with KRunner command matching.
- **Integration role:** Localizes command descriptions and action names shown in KRunner results/help.
- **Risks:** Keywords appear intentionally untranslated (likely required for command matching); one translated string contains typo-like punctuation (`)Otvori`), and “zakrpom” wording may be inaccurate.
- **Study notes:** Confirm which strings are user-visible descriptions vs functional keywords; do not localize keywords unless runner supports aliases safely.

## `sources/desktop/plasma-desktop/po/bs/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Broad shell-level Bosnian localization for Plasma Desktop shell components: activities UI, applet config dialogs, panel settings, widget explorer, lock screen, and edit mode.
- **Important symbols/config:** Massive set of context-tagged UI strings (`@title`, `@action`, `@info`, accessibility labels); many plurals and accelerator-marked actions; covers multiple submodules under `contents/`.
- **Dependencies:** Numerous QML modules across shell (`activitymanager`, `configuration`, `explorer`, `lockscreen`, `views`), with runtime ties to panel management, widgets, and authentication UI.
- **Integration role:** Core language layer for shell UX end-to-end, including administrative restrictions, panel geometry/visibility/opacity/floating options, widget lifecycle actions, and lock-screen controls.
- **Risks:** Significant staleness (2014 revision vs 2026 POT), many fuzzy/untranslated strings, and high chance of inconsistent terminology across modules; accessibility text gaps are especially impactful.
- **Study notes:** Triage by user-critical surfaces first: lock screen, panel settings, widget explorer actions; then reconcile legacy terms in obsolete entries with current phrasing.

