# Research: sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012151-29adf79a1e28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Malayalam localization for Desktop Containment / Folder View applet UI (desktop icons, location, filters, previews, sorting, context menus).
- **Important symbols/config:** Heavy use of `msgctxt` for UI semantics (`@title:group`, `@option:check`, `@action:inmenu`), plural handling, and many `#, fuzzy` markers; includes strings tied to QML and C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Dependencies:** QML config/UX files (`ConfigIcons.qml`, `ConfigLocation.qml`, etc.) plus folder backend code in `plugins/folder/*`.
- **Integration role:** Feeds runtime translations for desktop configuration pages, icon view behavior, trash/link actions, and context menu labels.
- **Risks:** Old `PO-Revision-Date` (2019) vs 2026 POT; many untranslated/empty `msgstr`, fuzzy entries, and potentially stale terms.
- **Study notes:** Prioritize fuzzy/empty entries for newly added UX strings (`Switch Sort Order`, `Use a custom icon`, warnings about many desktop files, link-target notifications).

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.panel.po`
- **Purpose:** Malayalam strings for panel applet edit overlay and panel edit affordances.
- **Important symbols/config:** Menu actions (`Remove`, `Configure…`, `Show Alternatives…`), spacer controls (`Spacer width`, `Flexible size`), panel edit accessibility text.
- **Dependencies:** `ConfigOverlay.qml`, `main.qml` in panel applet package.
- **Integration role:** Localizes panel edit mode interaction text and accessibility descriptions.
- **Risks:** Almost all visible strings are untranslated (`msgstr ""`).
- **Study notes:** Small file, high impact in panel-edit UX; quick-win candidate for translation completion.

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Malayalam localization for Kicker application menu applet and its settings.
- **Important symbols/config:** Favorites/activity actions in `code/tools.js`; configuration groups in `ConfigGeneral.qml`; newer accessibility badges (`New!`, newly-installed app descriptions), dark-mode preference text.
- **Dependencies:** JS action helpers + QML representations (`DashboardRepresentation.qml`, `MenuRepresentation.qml`).
- **Integration role:** Controls localized labels in launcher behavior, category visibility, search settings, and menu interactions.
- **Risks:** Mix of translated, fuzzy, and empty strings; some new accessibility strings likely missing.
- **Study notes:** Compare with Kickoff PO for consistency (same domain concepts, different UI model).

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Malayalam localization for Kickoff launcher (tabbed/grid/list launcher UI).
- **Important symbols/config:** Rich launcher config (`sidebar position`, `favorites in grid/list`, `power/session button mode`, icon reset/remove, label behavior on vertical panel); accessibility text in delegates.
- **Dependencies:** `code/tools.js`, `ConfigGeneral.qml`, representation QML (`Header`, `Footer`, `PlacesPage`, delegates).
- **Integration role:** Governs localized interaction in launcher settings and runtime launcher navigation.
- **Risks:** Old PO revision (2019) with many newly added untranslated strings from 2026 POT.
- **Study notes:** Terms like “Newly-installed application” appear in multiple contexts; ensure consistent Malayalam vocabulary and accessibility phrasing.

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Malayalam translation for input-method panel applet (IM switcher/panel).
- **Important symbols/config:** Appearance settings (orientation, custom font, icon scaling), context menu actions (`Configure Input Method`, `Reload Config`, `Exit Input Method`).
- **Dependencies:** QML-only (`qml/ConfigAppearance.qml`, `ContextMenu.qml`, `main.qml`).
- **Integration role:** Localizes IM panel setup and runtime menu interactions.
- **Risks:** Mostly untranslated; direct user-facing system integration strings missing.
- **Study notes:** Validate terminology for “Input Method” and font/orientation controls for clarity.

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Malayalam localization for virtual desktop/activity pager widget.
- **Important symbols/config:** Layout/text display options, navigation behavior, context menu actions for activity/desktop management, tooltip plural strings.
- **Dependencies:** `qml/configGeneral.qml`, `qml/main.qml`; integrates with activity and virtual desktop management actions.
- **Integration role:** Provides labels/tooltips for desktop switching and pager configuration.
- **Risks:** Very old PO revision (2008) against 2026 template; high probability of outdated/stale translations.
- **Study notes:** Check ambiguous “Activity vs Desktop” wording and sentence-fragment options that depend on context.

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet.
- **Important symbols/config:** Appearance config for icon mode/title visibility; runtime tooltip and click hint.
- **Dependencies:** `qml/ConfigAppearance.qml`, `qml/main.qml`.
- **Integration role:** Translates compact activity-indicator widget and launch affordance for Activity Manager.
- **Risks:** Mostly untranslated; minimal file but visible in panel workflows.
- **Study notes:** Keep consistency with activity terminology used in pager/taskmanager/shell files.

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop” / “Minimize All” applet behaviors.
- **Important symbols/config:** Two controller modes shown in strings: minimize/restore all windows and “peek at desktop” with temporary window displacement.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Integration role:** Localizes tooltip/action names for desktop reveal features.
- **Risks:** All major strings untranslated.
- **Study notes:** Action pairs must stay semantically opposite (`Peek` vs `Stop Peeking`, `Minimize` vs `Restore`).

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large Malayalam PO for Task Manager applet: task buttons, grouping/sorting behavior, context menus, media controls, tooltips, filters.
- **Important symbols/config:** Extensive `msgctxt` fragments that complete sentences; many runtime behavior labels (`Grouping`, `Scrolling behavior`, `Show only tasks`, pin/unpin, virtual desktop/activity actions); backend recent-files/place labels.
- **Dependencies:** C++ backend (`backend.cpp`) + multiple QML components (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`).
- **Integration role:** Critical localization layer for panel taskbar UX and task/window management.
- **Risks:** High untranslated volume; old 2008 revision; fragment-style strings are context-sensitive and easy to mistranslate.
- **Study notes:** Translate sentence fragments with grammar-aware testing in UI; verify consistency with windowlist/pager terminology.

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Malayalam localization for Trash widget status and actions.
- **Important symbols/config:** Status states (`Emptying…`, item count plural, `Empty`), menu actions (`Open`, `Empty`, `Trash Settings…`), title context.
- **Dependencies:** `main.qml`.
- **Integration role:** User-facing trash icon/app widget state messaging.
- **Risks:** Old translation base (2008); new settings/action strings may be untranslated.
- **Study notes:** Ensure verb/noun distinction for “Empty” remains clear in Malayalam across contexts.

### `sources/desktop/plasma-desktop/po/ml/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet and its configuration.
- **Important symbols/config:** Active-application display mode, open-on-hover delay (`ms` plural handling), filtering (desktop/activity/screen/minimized), sorting strategies.
- **Dependencies:** `ConfigGeneral.qml`, `main.qml`.
- **Integration role:** Provides labels for compact window switcher/list widget behavior controls.
- **Risks:** Nearly all strings untranslated.
- **Study notes:** Delay/suffix strings (`%1 ms`) and sentence-completion checkboxes need contextual QA.

### `sources/desktop/plasma-desktop/po/ml/plasma_runner_kwin.po`
- **Purpose:** Translation file for KRunner entry that opens KWin debug console.
- **Important symbols/config:** Two strings only: action label and description.
- **Dependencies:** `kwin-runner.cpp`.
- **Integration role:** Localizes runner match/action text in KRunner.
- **Risks:** Untranslated, but very small scope.
- **Study notes:** Technical terms (“debug console”) should align with existing KDE Malayalam glossary.

### `sources/desktop/plasma-desktop/po/ml/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for Plasma desktop/KWin interactive console runner keywords and descriptions.
- **Important symbols/config:** Keyword strings (`desktop console`, `wm console`, `... :q:` forms) plus action descriptions for opening consoles with script paths.
- **Dependencies:** `plasma-desktop-runner.cpp`.
- **Integration role:** Affects discoverability of runner commands and action text.
- **Risks:** Keywords may intentionally remain English-like; careless translation can break expected command usage.
- **Study notes:** Treat keyword entries cautiously; confirm KDE policy on translating command triggers.

### `sources/desktop/plasma-desktop/po/ml/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Core Malayalam PO for Plasma shell desktop: activities UI, widget config/about, panel settings, widget explorer, lock screen, edit mode.
- **Important symbols/config:** Very broad symbol surface across many QML modules; includes accessibility text, settings dialogs, panel geometry/visibility, lock screen controls, widget install/uninstall flows.
- **Dependencies:** Extensive QML tree under `contents/*` (activitymanager, configuration, explorer, lockscreen, views).
- **Integration role:** Central localization layer for shell-level UX and configuration flows.
- **Risks:** Huge file with many untranslated strings; stale PO date vs 2026 POT suggests major localization drift.
- **Study notes:** Prioritize high-traffic paths first: panel settings, widget explorer, lockscreen actions/status; keep consistency for accessibility labels.

### `sources/desktop/plasma-desktop/po/ml/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox trigger text.
- **Important symbols/config:** Two strings: accessible name and description for opening panel configuration UI.
- **Dependencies:** `contents/ui/main.qml`.
- **Integration role:** Small but directly affects accessibility/assistive tech labeling.
- **Risks:** Untranslated, reducing accessibility quality.
- **Study notes:** Align phrase with panel config terminology used in shell and panel applet files.

### `sources/desktop/plasma-desktop/po/ml/plasmaactivitymanager.po`
- **Purpose:** Malayalam translation for activity manager backend labels and activity-switching actions.
- **Important symbols/config:** Relative-time usage strings (minute/hour/day/month/year ago) with plurals; switcher actions (`Walk through activities` and reverse).
- **Dependencies:** C++ sources `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`.
- **Integration role:** Supplies activity recency metadata and switcher action labels in activity-related UIs.
- **Risks:** Untranslated pluralized recency strings can leave key UX elements in English.
- **Study notes:** Plural/localized time phrasing quality is important; validate plural forms and natural Malayalam temporal wording.

