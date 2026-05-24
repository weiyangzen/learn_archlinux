# Research: sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012156-faaf0a556b16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Norwegian Bokmål localization for Plasma Task Manager applet UI, including task buttons, tooltips, context menus, media controls, and configuration dialogs.
- **Important symbols/configuration:** PO header metadata (`Language: nb`, plural rule `n != 1`, `X-Accelerator-Marker: &`), heavy use of `msgctxt` for disambiguation, plural entries (`msgid_plural`) for counts/messages.
- **Dependencies:** Source strings come from `backend.cpp` and multiple QML files (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`).
- **Integration role:** Runtime i18n layer for task manager behavior/settings UX; directly affects panel task interactions and accessibility/usagetip text.
- **Risks:** Very high string volume increases drift risk when upstream source changes; accelerator markers (`&`) and wording consistency across repeated actions (“Mute”, “Close”, grouping/sorting options) are easy regression points.
- **Study notes:** Good file to map Task Manager feature surface area (grouping, sorting, multi-row/column modes, activity/desktop scoping, media/audio controls) from translation keys alone.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget label/state/menu actions.
- **Important symbols/configuration:** Status-state strings (`Emptying…`, item count pluralization, empty state), action menu strings (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** `main.qml` only.
- **Integration role:** Defines user-visible text for trash status and context menu in panel/desktop widget.
- **Risks:** Small file but state strings are semantically sensitive; mistranslation can confuse destructive actions (“Empty” as status vs command).
- **Study notes:** Clean, focused example of minimal Plasma applet PO coverage.

## `sources/desktop/plasma-desktop/po/nb/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet and its configuration.
- **Important symbols/configuration:** Display mode options (icon/name), hover-open delay strings, filtering checkboxes (desktop/activity/screen/minimized), sorting mode labels.
- **Dependencies:** `config.qml`, `ConfigGeneral.qml`, `main.qml`.
- **Integration role:** Supplies UX strings for how open windows are shown and ordered in the window list widget.
- **Risks:** Logic-coupled wording (“Not applicable…”, panel orientation constraints) must stay aligned with actual behavior to avoid UX mismatch.
- **Study notes:** Useful for understanding window-list feature toggles and sorting taxonomies in Plasma.

## `sources/desktop/plasma-desktop/po/nb/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys/shortcuts” runner.
- **Important symbols/configuration:** Runner description/usagetip and result label format `%1 - %2`.
- **Dependencies:** `keysrunner.cpp`.
- **Integration role:** Text shown in KRunner for shortcut search/discovery.
- **Risks:** Low volume, but `%1/%2` ordering and punctuation affect readability of action/app pairing.
- **Study notes:** Compact runner PO; good reference for KRunner usage-tip style.

## `sources/desktop/plasma-desktop/po/nb/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner action to open KWin debug console.
- **Important symbols/configuration:** Two key strings: action title and description.
- **Dependencies:** `kwin-runner.cpp`.
- **Integration role:** Exposes KWin debug-console command via launcher/search runner.
- **Risks:** Security/expectation risk is mainly upstream behavior, not translation; wording should clearly indicate debug intent.
- **Study notes:** Minimal plugin-facing runner text set.

## `sources/desktop/plasma-desktop/po/nb/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for Plasma desktop/KWin interactive console runner keywords and actions.
- **Important symbols/configuration:** Keyword entries (`desktop console`, `wm console`, and `:q:` variants), console-opening descriptions, action labels.
- **Dependencies:** `plasma-desktop-runner.cpp`.
- **Integration role:** Enables localized discoverability of script-console commands in KRunner.
- **Risks:** Keyword translation can affect command discoverability; `%q`-style query semantics must remain understandable.
- **Study notes:** Important when studying localization impact on command-like runner triggers.

## `sources/desktop/plasma-desktop/po/nb/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Large localization domain for Plasma shell desktop: activities, applet config/about dialogs, panel configuration, widget explorer, lock screen, edit mode.
- **Important symbols/configuration:** Extensive `msgctxt` use for accessibility/tooltips/action semantics; many configuration surface strings (panel position/alignment/visibility/opacity/floating, shortcuts, mouse actions); plural entries and action labels.
- **Dependencies:** Broad QML set under `contents/` (`activitymanager`, `configuration`, `explorer`, `lockscreen`, `views`, etc.).
- **Integration role:** Core i18n resource for desktop shell UX and admin/user configuration workflows.
- **Risks:** Size and breadth raise consistency risk; at least two untranslated `msgstr ""` entries are visible (`Margins Separator`, opacity-style tooltip), plus one `#, fuzzy` marker (“New!”), indicating potential incomplete/uncertain localization.
- **Study notes:** High-value file for cross-cutting shell feature mapping; also prime candidate for QA passes on untranslated/fuzzy entries and accessibility wording.

## `sources/desktop/plasma-desktop/po/nb/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry point (configure panel action and accessible description).
- **Important symbols/configuration:** Accessible name/description strings for panel configuration UI launcher.
- **Dependencies:** `contents/ui/main.qml`.
- **Integration role:** Provides localized accessibility and label text in panel toolbox affordance.
- **Risks:** Small scope; accessibility text quality matters for screen reader clarity.
- **Study notes:** Good micro-example of accessibility-oriented translation contexts.

## `sources/desktop/plasma-desktop/po/nb/plasmaactivitymanager.po`
- **Purpose:** Localization for activity recency labels and activity switching actions.
- **Important symbols/configuration:** Relative-time phrasing with plural forms (months/days/hours/minutes), and switcher actions (“Walk through activities” forward/reverse).
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`.
- **Integration role:** User-facing time-group labels in activity UIs and shortcut/action names for activity navigation.
- **Risks:** Time grammar is tricky; some strings read awkwardly in Norwegian (e.g., hour plural line includes “mer enn”), worth linguistic QA.
- **Study notes:** Helpful for examining how Plasma models fuzzy recency buckets in i18n output.

