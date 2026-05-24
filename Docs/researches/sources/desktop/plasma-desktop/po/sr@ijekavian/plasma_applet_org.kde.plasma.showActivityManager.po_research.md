# Research: sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012291-bd6f491156d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.plasma.kickoff.po`
- Purpose: Serbian (Ijekavian) localization for the Kickoff launcher applet (apps, favorites, places, search, launcher config UI).
- Important symbols/config: PO header (`Language: sr@ijekavian`, 4-form plural rule), many `msgctxt` accessibility/UI-context strings, references to `ConfigGeneral.qml`, `tools.js`, `main.qml`.
- Dependencies: Driven by source strings from QML/JS in Plasma Kickoff; consumed by KDE i18n tooling (`kde-format`, gettext PO workflow).
- Integration role: Provides localized labels/tooltips/menu actions for launcher behavior, accessibility text, and settings dialogs.
- Risks: Many entries are `#, fuzzy` and many new strings have empty `msgstr`, while `PO-Revision-Date` is old (2017) vs POT 2026-05-20; likely partial/dated translation coverage.
- Study notes: Pay attention to terminology consistency around “activity”, “favorites”, grid/list modes, and ellipsis style (`…`) in updated UI text.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.plasma.kimpanel.po`
- Purpose: Localization for Kimpanel (input method panel) widget UI and appearance/context menus.
- Important symbols/config: Strings map to `ConfigAppearance.qml`, `ContextMenu.qml`, and `main.qml` (font picker, orientation, panel icon scaling, IM actions).
- Dependencies: Input-method panel QML frontend; KDE translation extraction for `@option:radio`, `@action:inmenu`, placeholder labels.
- Integration role: Localizes IM switching/config/reload/exit actions and appearance configuration.
- Risks: Several `fuzzy` entries and empty translations; PO revision (2017) lags POT (2026-01-08).
- Study notes: Validate short action labels (“Show”, “Hide %1”) for clarity in constrained panel/menu space.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.plasma.pager.po`
- Purpose: Localization for virtual desktop/activity pager widget and its configuration.
- Important symbols/config: `configGeneral.qml` options for layout, text display, wrap-around navigation, and “selecting current desktop/activity” behavior; plural tooltip strings in `main.qml`.
- Dependencies: Pager QML UI + activity/virtual desktop state from Plasma/KWin.
- Integration role: User-visible strings for pager controls, context menu desktop/activity actions, and accessibility labels.
- Risks: Significant `fuzzy` tagging; old PO revision (2016) against 2026 POT; potential outdated terminology or punctuation.
- Study notes: Check semantic distinction between “activity” and “virtual desktop” in Serbian to prevent ambiguity.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.plasma.showActivityManager.po`
- Purpose: Localization for the “Show Activity Manager” applet and simple appearance options.
- Important symbols/config: `ConfigAppearance.qml` toggles icon mode and title visibility; `main.qml` tooltip/action text.
- Dependencies: Activity manager applet QML and activity subsystem naming.
- Integration role: Labels the entry point to activity manager and contextual tooltips.
- Risks: Very old translation timestamp (2012) with 2026 POT; many untranslated/fuzzy strings likely.
- Study notes: Ensure consistency with other activity-related PO files (`pager`, `shell desktop`, `plasmaactivitymanager`).

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.plasma.showdesktop.po`
- Purpose: Localization for “Show Desktop” widget modes (minimize all vs peek).
- Important symbols/config: `MinimizeAllController.qml`, `PeekController.qml`, and accessibility indicator in `main.qml`.
- Dependencies: Window management actions exposed by Plasma/KWin; tooltip/action text toggles by state.
- Integration role: Provides stateful action names/subtitles for restoring/minimizing/peeking.
- Risks: Several fuzzy entries; some old legacy strings are obsolete; mixed terminology can confuse state transitions.
- Study notes: Verify imperative/action wording clearly differentiates persistent minimize vs temporary peek behavior.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.plasma.taskmanager.po`
- Purpose: Major localization file for Task Manager applet (appearance/behavior settings, context menus, media controls, tooltips, recents).
- Important symbols/config: High-volume strings across `backend.cpp`, `ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`; many `msgctxt` disambiguations and plurals.
- Dependencies: Tight coupling to Task Manager backend logic (recent items, grouping, sorting), window system actions, audio/media integration, activities/desktops.
- Integration role: Core UX text for task operations (pin/unpin, move, close, grouping, scrolling behavior, volume/media, filters).
- Risks: Large surface area + many fuzzy/empty translations increases regression risk; old PO revision (2017) vs 2026 POT suggests drift in new features.
- Study notes: Prioritize reviewing action consistency in context menus and behavior settings since these directly affect usability and discoverability.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.plasma.trash.po`
- Purpose: Localization for Trash applet status and menu actions.
- Important symbols/config: `main.qml` status messages (“Emptying…”, item counts, empty state) and actions (“Open”, “Empty”, “Trash Settings…”).
- Dependencies: Trash model state (count/emptying), plural forms.
- Integration role: Displays concise status in panel/widget and provides action menu labels.
- Risks: Fuzzy markers on core state/action strings; old PO revision (2016) vs newer POT.
- Study notes: “Empty” appears both as state and action in historical entries; ensure context-driven translation avoids ambiguity.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.plasma.windowlist.po`
- Purpose: Localization for Window List widget and its config (active app display, hover-open, filtering, sorting).
- Important symbols/config: `ConfigGeneral.qml` listbox/checkbox options, millisecond delay plural strings, placeholder “No open windows”.
- Dependencies: Window list model, panel orientation/desktop context constraints.
- Integration role: Localized configuration and runtime placeholder/title strings.
- Risks: Empty `msgstr` for plural delay units and several untranslated entries; may degrade accessibility/readability.
- Study notes: Check vertical-panel constraints text and sort-mode labels for consistency with Task Manager terminology.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_runner_kwin.po`
- Purpose: Localization for KRunner plugin that opens KWin debug console.
- Important symbols/config: `kwin-runner.cpp` action title and description text.
- Dependencies: KRunner plugin registration and KWin debug-console capability.
- Integration role: Exposes localized command/match text in KRunner.
- Risks: Small file, low complexity; main risk is stale wording if plugin behavior changed.
- Study notes: Keep terminology aligned with other KWin/Plasma console strings.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_runner_plasma-desktop.po`
- Purpose: Localization for Plasma desktop/KWin interactive console runner commands.
- Important symbols/config: KRunner keywords (`desktop console`, `wm console`, `:q:` variants), action labels, descriptions.
- Dependencies: KRunner matching behavior and interactive console launch paths.
- Integration role: Defines discoverable localized trigger phrases and descriptions for scripting/debug workflows.
- Risks: Keyword translations can affect discoverability; very old PO revision (2012) may mismatch modern runner UX.
- Study notes: Validate whether localized keywords should remain transliterated/translated for expected user search habits.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_shell_org.kde.plasma.desktop.po`
- Purpose: Broad shell-level localization for Plasma Desktop shell UI (activities, widget explorer, panel settings, lock screen, containment configuration, accessibility).
- Important symbols/config: Large QML surface under `contents/` including `configuration/*`, `explorer/*`, `lockscreen/*`, `activitymanager/*`, `views/*`; heavy use of semantic `msgctxt`.
- Dependencies: Plasma shell components, panel/desktop edit mode, KCM integration, widget lifecycle, lockscreen auth/media components.
- Integration role: Supplies most end-user shell strings for editing panels/desktops, adding widgets, configuration dialogs, and lock screen controls.
- Risks: Very large and evolving string set with many fuzzy/untranslated entries; high potential for inconsistent terms across modules; old revision date (2017) against 2026 POT.
- Study notes: Treat this as a high-priority harmonization target; enforce consistent translations for panel positioning/visibility, widget management verbs, and accessibility captions.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasmaactivitymanager.po`
- Purpose: Localization for activity manager backend recency labels and activity switching actions.
- Important symbols/config: `sortedactivitiesmodel.cpp` relative-time buckets (moment/minute/hour/day/month/year), `switcherbackend.cpp` walk-through actions.
- Dependencies: Activity usage-time computation and activity switcher backend.
- Integration role: Provides human-readable recency grouping labels and shortcut/action names in activity switch workflows.
- Risks: Time-phrase plural correctness is critical; outdated file date may miss new recency categories.
- Study notes: Good reference for Serbian relative-time phrasing that should stay consistent with activity UIs elsewhere.

