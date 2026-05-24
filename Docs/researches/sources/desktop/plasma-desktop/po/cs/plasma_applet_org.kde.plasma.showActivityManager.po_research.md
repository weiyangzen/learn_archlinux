# Research: sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011986-ea871d8c4634`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Czech localization for the Pager applet (virtual desktops/activities switcher UI and config).
- **Key symbols/config:** `msgctxt`-rich QML strings from `qml/configGeneral.qml` and `qml/main.qml`; pluralized tooltips (`…and %1 other window(s)`), accessibility labels, context menu actions.
- **Dependencies:** KDE i18n/gettext pipeline, QML source keys, Czech plural rule (`nplurals=3`).
- **Integration role:** Supplies runtime text for Pager settings, desktop/activity switching, and menu actions in Plasma panel/desktop.
- **Risks:** Likely mistranslations in layout options (`Horizontal` appears translated as “Výchozí”; `Vertical` as “Vodorovně”), which can mislead users.
- **Study notes:** Validate enum-like options carefully when multiple choices are on one line; verify Activity/Desktop wording consistency across related applets.

## `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Czech strings for the “Show Activity Manager” applet.
- **Key symbols/config:** Appearance config labels (`Icon`, `Title`), tooltip/action text in `qml/main.qml`.
- **Dependencies:** QML IDs and KDE translation contexts (`@title page`, `@option:radio`, `@action:inmenu`).
- **Integration role:** Localizes compact activity-status applet and its config UI.
- **Risks:** Minor terminology inconsistency risk (“současná” vs “aktuální” activity phrasing).
- **Study notes:** Keep phrase alignment with Pager and shell activity manager for coherent UX.

## `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Czech localization for Show Desktop applet (minimize-all + peek modes).
- **Key symbols/config:** `MinimizeAllController.qml`, `PeekController.qml`, accessible indicator label in `main.qml`.
- **Dependencies:** KDE/QML localization and tooltip/action dual-use strings.
- **Integration role:** Provides user-facing action/tooltip/accessibility text for desktop reveal behaviors.
- **Risks:** Accessibility label is long/awkward in Czech; could reduce clarity for assistive tech users.
- **Study notes:** Distinguish persistent state toggle text (“Restore” vs “Minimize All”) from temporary peek behavior text.

## `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large Czech catalog for Task Manager applet UI, config, context menus, tooltips, and backend-originated labels.
- **Key symbols/config:** Mixed C++ (`backend.cpp`) + many QML files (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`); heavy use of `msgctxt`; plural/accessibility strings.
- **Dependencies:** Plasma task manager backend features (recent files/places/media controls/activities/desktops), compositor capability checks, KWin window actions.
- **Integration role:** Central localization layer for one of Plasma’s highest-traffic components.
- **Risks:** High regression surface (many options and sentence-fragment strings); punctuation/typography inconsistencies; legacy/obsolete entries (`#~`) indicate churn.
- **Study notes:** Prioritize validation of sentence-completion fragments and behavior options since mistranslation can invert meaning of task actions.

## `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Czech strings for Trash applet status and menu actions.
- **Key symbols/config:** Status states (`Emptying…`, item count plural forms, `Empty`), menu commands (`Open`, `Trash Settings…`).
- **Dependencies:** QML `main.qml`, KDE plural handling.
- **Integration role:** Localizes trash widget badge/status and context menu.
- **Risks:** “Empty” used for both state and action can be semantically ambiguous in Czech UI context.
- **Study notes:** Check if action verb vs adjective differentiation is desired in style guide.

## `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Czech localization for Window List applet config and empty-state UI.
- **Key symbols/config:** `ConfigGeneral.qml` options for active-app display mode, hover-open delay, filtering scope, sort modes.
- **Dependencies:** QML config model values and pluralized time units (`ms`).
- **Integration role:** Controls user-facing behavior descriptions for window list filtering/sorting.
- **Risks:** Minor wording precision issues (“time opened” translated as “last opened time” nuance shift).
- **Study notes:** Cross-check sort/filter terminology with Task Manager to avoid conflicting mental models.

## `sources/desktop/plasma-desktop/po/cs/plasma_runner_keys.po`
- **Purpose:** Czech text for KRunner “keys” runner (shortcut discovery).
- **Key symbols/config:** Usage-tip description in `keysrunner.cpp:54`; display format `%1 - %2`.
- **Dependencies:** KRunner plugin metadata/action label formatting.
- **Integration role:** Enables localized discoverability of shortcut-search runner behavior.
- **Risks:** Description is long and may wrap poorly in constrained KRunner UI.
- **Study notes:** Ensure `:q:` placeholder semantics remain clear after translation.

## `sources/desktop/plasma-desktop/po/cs/plasma_runner_kwin.po`
- **Purpose:** Czech localization for KRunner entry opening KWin debug console.
- **Key symbols/config:** Action title + description from `kwin-runner.cpp`.
- **Dependencies:** KRunner plugin command registration for KWin debug tooling.
- **Integration role:** Localized command discoverability for window-manager debugging.
- **Risks:** Very old PO revision (2023) vs POT date (2025) implies possible missing/new strings risk.
- **Study notes:** Candidate for refresh pass to catch untranslated additions and terminology drift.

## `sources/desktop/plasma-desktop/po/cs/plasma_runner_plasma-desktop.po`
- **Purpose:** Czech strings for runner commands opening Plasma/KWin interactive consoles with script path arguments.
- **Key symbols/config:** Keyword triggers (`desktop console`, `wm console`, `:q:` variants), action descriptions, command labels.
- **Dependencies:** KRunner keyword matching and runner command help text.
- **Integration role:** Localizes power-user/developer command entry points.
- **Risks:** PO is very stale (revision 2012 vs POT 2025); high probability of outdated or missing translations.
- **Study notes:** High-priority modernization target; verify keyword translations do not break expected command discoverability.

## `sources/desktop/plasma-desktop/po/cs/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major Czech catalog for Plasma shell desktop/panel/lockscreen/widget explorer/configuration UI.
- **Key symbols/config:** Extensive QML coverage across `contents/configuration/*`, `contents/lockscreen/*`, `contents/explorer/*`, `contents/activitymanager/*`; many accessibility and tooltip strings; plural forms.
- **Dependencies:** Broad Plasma Shell subsystems (panels, containment config, widget lifecycle, activities, lockscreen media/fingerprint/smartcard flows).
- **Integration role:** Core localization file shaping most shell-level Czech UI text.
- **Risks:** Very large surface makes consistency and regression control difficult; a few wording/typo issues visible (e.g., “víšku” likely typo for “výšku”).
- **Study notes:** Treat as style-anchor file for terminology; run targeted QA on accessibility strings and destructive actions (delete/remove/exit edit mode).

## `sources/desktop/plasma-desktop/po/cs/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Czech localization for panel toolbox entry points.
- **Key symbols/config:** Accessible name/description for “Configure Panel…” control in `contents/ui/main.qml`.
- **Dependencies:** Panel toolbox UI accessibility metadata.
- **Integration role:** Minimal but important a11y localization for panel configuration affordance.
- **Risks:** Small file; main risk is phrasing clarity for screen readers.
- **Study notes:** Keep terminology aligned with `Panel Settings` strings in shell PO.

## `sources/desktop/plasma-desktop/po/cs/plasmaactivitymanager.po`
- **Purpose:** Czech localization for activity recency labels and activity-switch actions.
- **Key symbols/config:** Time-relative strings in `sortedactivitiesmodel.cpp` (minutes/hours/days/months/year), switcher labels in `switcherbackend.cpp`.
- **Dependencies:** Activity manager backend recency bucketing and pluralization logic.
- **Integration role:** Provides human-readable activity usage recency and switcher action names.
- **Risks:** PO revision is old (2017) vs POT (2025), so likely incomplete/outdated translations.
- **Study notes:** Re-validate temporal phrasing and plural forms against current UI/telemetry buckets.

