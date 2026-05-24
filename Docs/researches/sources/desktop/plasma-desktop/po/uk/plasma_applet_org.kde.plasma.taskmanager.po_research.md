# Research: sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012359-b1060fc7a085`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Ukrainian localization for the Plasma Task Manager applet (task buttons, tooltips, context menus, config UI, media/audio controls).
- **Important symbols/config:** `msgctxt` is heavily used to disambiguate identical strings by UI role; complex Ukrainian plural forms (`nplurals=4`) are used for counts (messages, places, etc.); many entries map to `qml/*` and `backend.cpp`.
- **Dependencies:** KDE i18n/Gettext pipeline, Task Manager QML/C++ sources, runtime locale loader.
- **Integration role:** Supplies all user-facing Ukrainian strings for task interaction behavior (grouping, sorting, scrolling, pin/unpin, desktop/activity moves, media actions).
- **Risks:** Large surface area increases drift risk when source UI changes; many historical `#~` obsolete entries indicate frequent UX churn; translation quality issues can affect accessibility hints/usagetips.
- **Study notes:** Verify high-change areas first (`ConfigBehavior.qml`, `ContextMenu.qml`, tooltip/audio strings), and check whether recently added behaviors have complete UA plural/context coverage.

### `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Ukrainian localization for the Trash applet widget.
- **Important symbols/config:** Minimal string set (`Trash`, state labels, context menu actions, pluralized item count); standard Ukrainian plural formula.
- **Dependencies:** `main.qml` for trash widget states/actions; KDE translation runtime.
- **Integration role:** Drives status text and menu actions in widget/panel display.
- **Risks:** `PO-Revision-Date` (2025-05-16) is older than `POT-Creation-Date` (2025-11-27), so new template strings may be untranslated/fuzzy elsewhere.
- **Study notes:** Diff against current POT to confirm no missing entries and validate singular/plural wording consistency for object counts.

### `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Ukrainian localization for Window List applet and its configuration.
- **Important symbols/config:** Strings cover display mode, hover-open delay (`ms` suffix/accessibility label), filtering (desktop/activity/screen/minimized), sorting strategies, empty-state text.
- **Dependencies:** `config.qml`, `ConfigGeneral.qml`, `main.qml`; KDE i18n with contextual labels/usagetips.
- **Integration role:** Supports panel/desktop window list UX and accessibility text.
- **Risks:** Minor ambiguity risk between similar “show only …” filter strings; UI behavior-specific guidance may desync if config logic changes.
- **Study notes:** Confirm runtime binding for vertical-panel constraint warning and hover-delay accessibility string formatting.

### `sources/desktop/plasma-desktop/po/uk/plasma_runner_keys.po`
- **Purpose:** Ukrainian localization for KRunner “keys” runner (shortcut search/introspection).
- **Important symbols/config:** Usage-tip query syntax includes `:q:` placeholder; action formatting `%1 - %2`.
- **Dependencies:** `keysrunner.cpp`; KRunner plugin metadata and i18n.
- **Integration role:** Presents runner help and result label composition for keyboard shortcut discovery.
- **Risks:** Query/help text must stay aligned with actual runner syntax; punctuation/dash style differences can affect consistency.
- **Study notes:** Validate that `:q:` placeholder behavior in code matches the translated explanatory text.

### `sources/desktop/plasma-desktop/po/uk/plasma_runner_kwin.po`
- **Purpose:** Ukrainian localization for KRunner entry that opens KWin debug console.
- **Important symbols/config:** Two core strings: action label and descriptive sentence.
- **Dependencies:** `kwin-runner.cpp`; KRunner action registration.
- **Integration role:** Localized discoverability/action text for debugging workflow.
- **Risks:** Very old translation revision date (2016) vs newer POT (2025) suggests potential staleness if more strings were added in template history.
- **Study notes:** Check template completeness and whether “debug console” terminology matches current KWin UI wording.

### `sources/desktop/plasma-desktop/po/uk/plasma_runner_plasma-desktop.po`
- **Purpose:** Ukrainian localization for runner commands opening Plasma/KWin interactive consoles (including script-path variants).
- **Important symbols/config:** KRunner keywords (`desktop console`, `wm console`, and `:q:` forms) are intentionally left in English in `msgid`/`msgstr` to preserve command triggers.
- **Dependencies:** `plasma-desktop-runner.cpp`; KRunner keyword matching and action descriptions.
- **Integration role:** Provides localized descriptions while keeping command semantics stable.
- **Risks:** Very old `PO-Revision-Date` (2012) vs POT (2025) indicates high risk of untranslated newer strings; keyword translation must not break command matching.
- **Study notes:** Audit for missing/fuzzy entries and confirm policy on localizing runner keywords in Ukrainian locale.

### `sources/desktop/plasma-desktop/po/uk/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major Ukrainian localization domain for Plasma shell desktop/panel/lockscreen/widget explorer/configuration flows.
- **Important symbols/config:** Extensive `msgctxt` use for accessibility/tooltips/buttons; pluralized widget counts and uninstall confirmations; many sections map to `contents/configuration/*`, `contents/lockscreen/*`, `contents/explorer/*`, `contents/activitymanager/*`.
- **Dependencies:** Plasma shell QML modules, containment/panel config UI, lockscreen components, widget explorer logic, KDE i18n system.
- **Integration role:** Core locale layer for desktop shell UX, edit mode, panel management, activities, lockscreen prompts, and widget lifecycle actions.
- **Risks:** Very broad scope means high regression exposure from upstream UI churn; accessibility labels/usagetips must remain semantically precise; large obsolete block (`#~`) suggests frequent redesign cycles.
- **Study notes:** Prioritize checks on security/critical flows (lockscreen text), destructive actions (remove/uninstall), and panel configuration terminology consistency.

### `sources/desktop/plasma-desktop/po/uk/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Ukrainian strings for panel toolbox entry point.
- **Important symbols/config:** Two accessibility-focused strings: name and description for “Configure Panel…”.
- **Dependencies:** `contents/ui/main.qml` in panel toolbox plugin; screen-reader accessible metadata.
- **Integration role:** Enables accessible invocation/description of panel configuration UI.
- **Risks:** Small file but high UX impact for assistive tech if wording is unclear.
- **Study notes:** Validate accessible description phrasing (“Open Panel configuration ui”) against current accessibility style guide.

### `sources/desktop/plasma-desktop/po/uk/plasmaactivitymanager.po`
- **Purpose:** Ukrainian localization for activity manager recency labels and activity-switch actions.
- **Important symbols/config:** Time-relative strings with pluralization by months/days/hours/minutes; switcher actions (“Walk through activities” forward/reverse).
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`; activity history/switcher logic.
- **Integration role:** User-visible recency semantics in activity UIs and shortcut/action labels.
- **Risks:** Natural-language time phrasing must align with recency bucketing logic; old revision date (2016) vs POT (2025) may hide template evolution.
- **Study notes:** Cross-check thresholds/messages in `sortedactivitiesmodel` to ensure no mismatch between computed ranges and displayed Ukrainian phrases.

