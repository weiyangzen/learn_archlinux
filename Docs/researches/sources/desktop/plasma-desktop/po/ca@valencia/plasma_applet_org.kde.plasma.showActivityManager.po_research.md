# Research: sources/desktop/plasma-desktop/po/ca@valencia/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011984-8375688ce7e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Catalan (Valencian) localization for the Kickoff app launcher widget (favorites, categories, search, power/session actions, layout options).
- **Important symbols/config:** Rich `msgctxt` use for accessibility/tooltips/menu actions; `Plural-Forms: nplurals=2; plural=n != 1;`; accelerator marker `&`; source anchors across `ConfigGeneral.qml`, delegates, and `main.qml`.
- **Dependencies:** KDE i18n pipeline (`kde-format`), QML UI strings from Kickoff components, Lokalize-managed PO lifecycle.
- **Integration role:** Provides end-user text for launcher configuration and runtime UI, including accessibility labels and context menu actions.
- **Risks:** High UI-surface file; context-sensitive strings like sidebar/right-left and activity/favorites modes are easy to regress if source text shifts. Mixed “preferides/preferits” style consistency should be watched.
- **Study notes:** Good reference for how Kickoff exposes panel-orientation constraints and accessibility metadata through translatable strings.

## `plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for the Input Method panel applet (appearance, font, orientation, context menu actions).
- **Important symbols/config:** Strings tied to `ConfigAppearance.qml` and `ContextMenu.qml`; includes runtime action verbs (`Reload Config`, `Exit Input Method`).
- **Dependencies:** Input method panel QML frontend, KDE translation extraction, font/dialog UI components.
- **Integration role:** Controls user-facing text for IM applet setup and operational menu actions.
- **Risks:** Dynamic placeholders (e.g., `"Hide %1"`) require correct grammar ordering; panel dimension wording (height/width scaling) is context-dependent.
- **Study notes:** Compact example of applet config + context menu localization with minimal plural complexity.

## `plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager widget settings and tooltips.
- **Important symbols/config:** Multiple mutually exclusive display modes (`No text`, number/name variants), pluralized window tooltip summaries, activity-vs-desktop phrasing.
- **Dependencies:** Pager QML (`configGeneral.qml`, `main.qml`), activity manager integration, virtual desktop backend.
- **Integration role:** Supports navigation and context-menu text for desktop/activity switching and management actions.
- **Risks:** Ambiguity between “activity” and “virtual desktop” can cause mistranslation drift; plural tooltip correctness is important for accessibility.
- **Study notes:** Useful for understanding KDE’s dual-mode pager vocabulary model (activities and desktops in one widget).

## `plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for the “Show Activity Manager” applet and its appearance options.
- **Important symbols/config:** Icon mode toggles (current activity icon vs generic), title visibility option, main tooltip/action text.
- **Dependencies:** Activity manager QML UI and activity KCM entry points.
- **Integration role:** Small bridge widget text between panel and activity management UI.
- **Risks:** Small file but high semantic sensitivity; “show current activity” vs “show manager” intent must stay distinct.
- **Study notes:** Good minimal specimen of applet config + launcher behavior labels.

## `plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop applet behaviors (minimize-all and peek modes).
- **Important symbols/config:** Two controller families: `MinimizeAllController` and `PeekController`; action/tooltip pairs for toggle states.
- **Dependencies:** Window-management behavior exposed via QML controllers.
- **Integration role:** User-visible state/action text for desktop reveal/restore workflows.
- **Risks:** Opposite-state labels (“Peek” vs “Stop Peeking”, “Minimize” vs “Restore”) must remain precisely paired.
- **Study notes:** Clear example of action/subtitle pairing for reversible UI operations.

## `plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large localization surface for Task Manager backend + QML (appearance, behavior, context menus, media controls, activities/desktops actions).
- **Important symbols/config:** Extensive option matrix in `ConfigAppearance.qml` and `ConfigBehavior.qml`; backend recent-files/place actions; many context-menu window-management verbs; plural forms and accessibility usage tips.
- **Dependencies:** Task manager backend (`backend.cpp`), window manager integration, media/MPRIS controls, activities/virtual desktop systems.
- **Integration role:** Central text layer for one of Plasma’s most complex interactive widgets.
- **Risks:** Very high regression risk due to breadth, dynamic placeholders, and mode-dependent wording; contains obsolete entry (`#~`) indicating historical drift.
- **Study notes:** Primary reference file for KDE patterns in contextual action text, accessibility hints, and compositing-dependent fallback messaging.

## `plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget name, status, and context menu actions.
- **Important symbols/config:** Status triplet (`Emptying…`, item count pluralization, `Empty`), core actions (`Open`, `Empty`, settings).
- **Dependencies:** Trash applet QML state model and file-management integration.
- **Integration role:** User feedback strings for trash status and commands in panel/desktop widget form.
- **Risks:** Low complexity; primary risk is confusion between status “Empty” and action “Empty” if context is lost.
- **Study notes:** Clean example of concise status/action localization with plural count handling.

## `plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet configuration and runtime placeholders.
- **Important symbols/config:** Active-app display mode options; hover-open delay with `ms` suffix/plural handling; filtering and sorting options.
- **Dependencies:** Window list QML config/main UI, window metadata and sorting backend.
- **Integration role:** Text layer for list-style window switcher behavior in panel/desktop.
- **Risks:** Orientation- and containment-specific constraints (“vertical panel”, “on desktop”) require precise conditional messaging.
- **Study notes:** Good file for studying configurable filtering/sorting phrase consistency across Plasma widgets.

## `plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys” runner (searching shortcut names/descriptions).
- **Important symbols/config:** Usage-tip query pattern with `:q:` token; formatting pattern `%1 - %2` for action/app pairing.
- **Dependencies:** `keysrunner.cpp`, KRunner plugin API, shortcut metadata sources.
- **Integration role:** Enables discoverability of keyboard shortcuts through runner queries.
- **Risks:** Query-token wording must stay aligned with runner parser behavior; placeholder ordering critical.
- **Study notes:** Small but semantically dense runner-help localization example.

## `plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner command that opens KWin debug console.
- **Important symbols/config:** Two core strings: action title and explanatory description.
- **Dependencies:** `kwin-runner.cpp`, KRunner dispatch, KWin debug console availability.
- **Integration role:** Provides discoverable debug entry point text in runner UI.
- **Risks:** File appears stale (old PO revision vs newer POT), increasing chance of untranslated/new strings elsewhere.
- **Study notes:** Minimal runner plugin vocabulary; useful when auditing debug-tool discoverability.

## `plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for runner commands opening Plasma/KWin interactive consoles, including keyword triggers with optional script path.
- **Important symbols/config:** Keyword msgctxt entries (`desktop console`, `wm console`, `:q:` forms), paired descriptions for Plasma vs KWin consoles.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner keyword matching, scripting consoles.
- **Integration role:** Developer/power-user command surface via runner.
- **Risks:** Keywords are effectively command syntax; mistranslation can break discoverability/usability. PO revision is old relative to POT.
- **Study notes:** Important example where some translatable strings function as command phrases, not just UI labels.

## `plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Very broad localization file for Plasma shell desktop components: activity manager, widget config/about dialogs, panel configuration, widget explorer, lock screen, desktop edit mode.
- **Important symbols/config:** High-density `msgctxt` for accessibility and UI semantics; many config domains (panel position/alignment/visibility/opacity/floating, lock-screen controls, widget install/uninstall flows); numerous dynamic placeholders and plural messages.
- **Dependencies:** Core Plasma shell QML modules across `contents/*`, KCM integrations, panel/containment systems, lockscreen/auth/media subsystems.
- **Integration role:** Foundational text resource for major desktop-shell workflows and system UI.
- **Risks:** Highest translation blast radius in this group; inconsistent terminology across panel/desktop/widget concepts could cause UX friction. Frequent upstream UI churn likely.
- **Study notes:** Key corpus for understanding Plasma’s shell architecture from translation anchors alone; strong source for accessibility string patterns.

## `plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry point (“Configure Panel…” and accessible description).
- **Important symbols/config:** Two strings tied to `contents/ui/main.qml` for name/description of config action.
- **Dependencies:** Panel toolbox QML and panel configuration UI launch path.
- **Integration role:** Accessibility-facing label/description for opening panel configuration.
- **Risks:** PO is old versus POT; limited string set but wording quality directly affects screen-reader clarity.
- **Study notes:** Tiny file; useful in accessibility audits for action naming quality.

## `plasmaactivitymanager.po`
- **Purpose:** Localization for activity recency descriptions and activity-switch actions in activity manager backend.
- **Important symbols/config:** Time-ago buckets (moment/minute/hour/day/month/year), pluralized forms, switcher actions including reverse traversal.
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`, activity usage history logic.
- **Integration role:** Supplies human-readable recency labels and switching command names used in activity UIs/switchers.
- **Risks:** Relative-time phrasing needs consistency and naturalness; file revision is old compared with POT, suggesting possible lag.
- **Study notes:** Helpful for examining backend-generated temporal phrasing localization patterns.

