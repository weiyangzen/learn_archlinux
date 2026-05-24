# Research: sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012387-43c01ddfe4bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [plasma_applet_org.kde.plasma.taskmanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.taskmanager.po)
- **Purpose:** Simplified Chinese localization for the Plasma Task Manager applet (task buttons, tooltips, context menus, audio controls, and configuration UI).
- **Important symbols/config:** `msgctxt` is heavily used to disambiguate identical English strings; references span `backend.cpp` and multiple QML files (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`); `Plural-Forms: nplurals=1; plural=0`.
- **Dependencies:** Gettext PO pipeline + KDE `kde-format`; runtime strings consumed by Task Manager C++ backend and QML frontend.
- **Integration role:** Supplies user-visible text for core task lifecycle interactions (launch, group/sort/filter, window actions, virtual desktops/activities, media/volume).
- **Risks:** `POT-Creation-Date` (2026-04-15) is newer than `PO-Revision-Date` (2024-04-22), so untranslated/changed source text risk is high; sentence-fragment contexts are grammar-sensitive; accelerator markers like `(&X)` may conflict or be inconsistent.
- **Study notes:** Prioritize QA around grouped-task behavior text, scroll behavior options, and accessibility/tooltips where context-specific wording impacts usability.

### [plasma_applet_org.kde.plasma.trash.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.trash.po)
- **Purpose:** zh_CN strings for the Trash widget status and menu actions.
- **Important symbols/config:** `main.qml` statuses (`Emptying…`, item counts, `Empty`) and menu actions (`Open`, `Empty`, `Trash Settings…`); single plural form for Chinese.
- **Dependencies:** Plasma Trash applet QML + KDE i18n extraction.
- **Integration role:** Drives the widget label, live state text, and context menu actions shown in panel/desktop.
- **Risks:** Source template is newer than translation (`2025-11-27` vs `2024-04-22`); same Chinese term for status/action `Empty/清空` can be context-ambiguous if not visually separated by UI chrome.
- **Study notes:** Quick regression check should focus on item-count rendering and emptying-state transitions.

### [plasma_applet_org.kde.plasma.windowlist.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/zh_CN/plasma_applet_org.kde.plasma.windowlist.po)
- **Purpose:** Localization for the Window List applet configuration and empty-state UI.
- **Important symbols/config:** Config options in `ConfigGeneral.qml` (active-app display mode, hover-open delay in ms, window filters, sorting modes); `main.qml` placeholder and title.
- **Dependencies:** Window List QML UI and panel/desktop containment behavior.
- **Integration role:** Controls how users understand and configure window list scoping/sorting behavior.
- **Risks:** Template/translation age gap (`2026-04-15` vs `2024-04-22`); unit and accessibility strings (`ms`, spinbox labels) must remain consistent; wording overlap with Task Manager can drift.
- **Study notes:** Validate context-dependent hints (“vertical panel”, “widget on desktop”) since they describe behavior constraints, not just labels.

### [plasma_runner_keys.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/zh_CN/plasma_runner_keys.po)
- **Purpose:** zh_CN strings for the KRunner “keys” runner (shortcut lookup).
- **Important symbols/config:** Usage-tip string includes `:q:` query placeholder; formatted result label `%1 - %2`.
- **Dependencies:** `keysrunner.cpp` in Plasma runner framework + KRunner query UI.
- **Integration role:** Presents discoverability/help text and result formatting when users search keyboard shortcuts.
- **Risks:** Placeholder syntax (`:q:`) and `%` substitutions must remain intact; mistranslating query semantics would reduce runner usability.
- **Study notes:** This file is comparatively fresh (`PO-Revision-Date: 2025-08-27`), so it is a lower-priority staleness target than most peers in this group.

### [plasma_runner_kwin.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/zh_CN/plasma_runner_kwin.po)
- **Purpose:** Localization for the KRunner action that opens the KWin debug console.
- **Important symbols/config:** Two strings in `kwin-runner.cpp`: command label and descriptive text.
- **Dependencies:** KRunner plugin entry points + KWin debug console availability.
- **Integration role:** Exposes a maintenance/debug action from launcher search.
- **Risks:** Small file but stale revision (`2024-04-22`) against newer POT (`2025-11-17`); wording should stay technically precise (“debug console” vs generic console).
- **Study notes:** Validate that capitalization/product names (`KWin`, `Plasma Window Manager`) stay untranslated and consistent.

### [plasma_runner_plasma-desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/zh_CN/plasma_runner_plasma-desktop.po)
- **Purpose:** zh_CN localization for KRunner commands opening Plasma Desktop/KWin interactive consoles, optionally with script paths.
- **Important symbols/config:** Keyword entries (`desktop console`, `wm console`, and `:q:` variants) are marked as KRunner keywords; action labels and descriptions live in `plasma-desktop-runner.cpp`.
- **Dependencies:** Plasma desktop runner plugin + KRunner parsing + interactive console endpoints.
- **Integration role:** Enables command-style launcher workflows for script-oriented debugging.
- **Risks:** Keyword translations are intentionally left English; changing these could break expected command matching; descriptions are translator-sensitive and currently somewhat verbose/awkward.
- **Study notes:** Treat keyword msgids as functional tokens first, natural-language text second; verify `:q:` placeholder handling in translated descriptions.

### [plasma_shell_org.kde.plasma.desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/zh_CN/plasma_shell_org.kde.plasma.desktop.po)
- **Purpose:** Large zh_CN catalog for Plasma shell desktop UX: activities, applet config dialogs, panel settings, widget explorer, lock screen, edit mode.
- **Important symbols/config:** Broad coverage across `contents/activitymanager`, `configuration`, `explorer`, `lockscreen`, and `views`; many accessibility strings (`@info:whatsthis`, accessible names/descriptions); frequent action mnemonics with `&`.
- **Dependencies:** Plasma shell QML components, panel/desktop containment config, lockscreen UI, widget lifecycle management.
- **Integration role:** Core localization surface for day-to-day desktop interaction and administration.
- **Risks:** Largest staleness window (`POT 2026-04-29`, `PO 2024-04-23`); high chance of missing/new strings; mnemonic collisions or awkward hotkey markers in Chinese; quality issues can directly affect accessibility and lockscreen comprehension.
- **Study notes:** Prioritize QA on lockscreen prompts, panel visibility/floating options, and widget uninstall flows where wording precision changes user outcomes.

### [plasma_toolbox_org.kde.paneltoolbox.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/zh_CN/plasma_toolbox_org.kde.paneltoolbox.po)
- **Purpose:** Minimal localization for panel toolbox accessibility text.
- **Important symbols/config:** Two strings in `contents/ui/main.qml` for accessible name/description of panel configuration entry.
- **Dependencies:** Panel toolbox QML and accessibility metadata.
- **Integration role:** Supports discoverability for assistive technologies in panel editing/configuration.
- **Risks:** Very small but easy to overlook; source newer than translation (`2026-01-08` vs `2024-04-22`); mixed-language “ui” in translated description may be stylistically inconsistent.
- **Study notes:** Accessibility wording should be concise and action-oriented; verify screen reader output in context.

### [plasmaactivitymanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/zh_CN/plasmaactivitymanager.po)
- **Purpose:** zh_CN strings for activity recency labels and activity-switch actions.
- **Important symbols/config:** `sortedactivitiesmodel.cpp` contains relative-time buckets (“month/day/hour/minute ago” + “some time ago”); `switcherbackend.cpp` exposes forward/reverse activity traversal actions; Chinese single plural form.
- **Dependencies:** Activity sorting/switching backend and any UI consuming these model strings.
- **Integration role:** Provides human-readable temporal metadata and action labels in activity management/switching UIs.
- **Risks:** Recency phrasing consistency can degrade perceived quality; stale translation vs template (`2025-11-17` vs `2024-04-22`) may miss newer buckets/actions.
- **Study notes:** Time-phrase localization should be reviewed as a set to keep tone/grammar consistent across all intervals.

