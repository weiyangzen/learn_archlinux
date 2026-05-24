# Research: sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012020-a0530803bf86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.kicker.po`
- Purpose: Esperanto localization for the Kicker applet (application launcher variant), including config UI, menu labels, accessibility text, and status strings.
- Important symbols/configuration: Strong use of `msgctxt` for UI semantics (`@label`, `@option:check`, `@info:tooltip`, accessibility labels); references span `code/tools.js`, `ConfigGeneral.qml`, representation/delegate QML files.
- Dependencies: KDE i18n/gettext pipeline, QML UI files, JS action handlers.
- Integration role: Supplies runtime strings for launcher behavior toggles (favorites, activity scope, category sorting, search behavior, dark-mode preference, “newly-installed” badges).
- Risks: Many `#, fuzzy` entries and multiple empty `msgstr` values (for newer strings like default icon reset, dark mode, “No matches”, new-app badges) can cause English fallback and inconsistent Esperanto UX.
- Study notes: Compare with `kickoff.po` for parallel strings; prioritize filling untranslated accessibility text and recently added options.

### `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.kickoff.po`
- Purpose: Esperanto localization for the Kickoff launcher applet.
- Important symbols/configuration: Dense config coverage in `ConfigGeneral.qml` (icon/menu label controls, sidebar position, favorites/app layout mode, power/session buttons, search plugin config).
- Dependencies: QML components (`Header`, `Footer`, delegates, pages), JS tools, KDE i18n context mapping.
- Integration role: Drives visible labels/tooltips for core launcher navigation and settings, including accessibility and “newly-installed application” badges.
- Risks: Several new strings remain untranslated (`msgstr ""`) and many fuzzy flags indicate uncertain translation quality; potential mismatch in contextual nuance (tooltips vs labels).
- Study notes: Validate consistency of recurring terms (“Favorites”, “Power”, “Session”, “grid/list”) across launcher applets.

### `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.kimpanel.po`
- Purpose: Esperanto localization for the input method panel widget (`kimpanel`).
- Important symbols/configuration: Appearance config strings (IM list orientation, custom font, panel icon size policy), context menu actions (show/hide/configure/reload/exit IM).
- Dependencies: QML files under `qml/` (`ConfigAppearance.qml`, `ContextMenu.qml`, `main.qml`), gettext plural/context support.
- Integration role: Localizes both configuration UI and live menu actions for input method management.
- Risks: Heavy fuzzy coverage and some empty translations (e.g., formatted font info `%1 %2 pt`) may degrade polish.
- Study notes: Check terminology consistency for “Input Method” and panel sizing phrases across Plasma locale files.

### `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.pager.po`
- Purpose: Esperanto localization for virtual desktop/activity pager applet.
- Important symbols/configuration: Config toggles for outlines/icons/current screen/wrap navigation; layout mode; text display mode; current-desktop selection behavior; context menu desktop/activity actions.
- Dependencies: `qml/configGeneral.qml`, `qml/main.qml`, KDE desktop/activity subsystems.
- Integration role: Supports pager configuration plus live tooltips and context actions for desktop/activity switching.
- Risks: Many fuzzy entries could mask wording regressions; plural tooltip strings are critical and must remain exact with `%1`.
- Study notes: Verify translations for “Activity” vs “Desktop” branches because strings are reused conditionally.

### `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.showActivityManager.po`
- Purpose: Esperanto localization for the “Show Activity Manager” applet.
- Important symbols/configuration: Appearance settings for icon mode (current vs generic) and title display; runtime tooltip/actions.
- Dependencies: QML config/main files; KDE Activities integration.
- Integration role: Provides compact control text for current activity indicator and launcher into activity manager.
- Risks: Fuzzy flags on key labels can reduce clarity in small UI where text density is low.
- Study notes: Confirm consistency with activity-related strings used in pager and shell files.

### `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.showdesktop.po`
- Purpose: Esperanto localization for “Show Desktop” behavior (minimize-all and peek modes).
- Important symbols/configuration: Action labels and tooltip subtitles for restore/minimize/peek state transitions.
- Dependencies: `MinimizeAllController.qml`, `PeekController.qml`, `main.qml`.
- Integration role: Supplies mode-dependent text for panel button, context menu, and accessibility naming.
- Risks: Header formatting anomaly (`PO-Revision-Date:2024-09-16...` missing space) may trigger tooling warnings; fuzzy on accessible label.
- Study notes: Recheck nuanced verbs (“peek”, “restore”) for usability in tooltip context.

### `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.taskmanager.po`
- Purpose: Esperanto localization for Task Manager applet (largest and most behavior-rich set here).
- Important symbols/configuration: Backend labels for recent places/files; extensive `ConfigAppearance.qml` + `ConfigBehavior.qml` options (grouping, sorting, click/middle-click behavior, scrolling behavior, filtering by desktop/activity/screen, panel-hidden behavior, task insertion direction); context menu window/media controls.
- Dependencies: Mixed C++ (`backend.cpp`) and many QML views (`Task.qml`, `ContextMenu.qml`, `ToolTipInstance.qml`, config files); integrates with desktop/activity/window manager/media/audio subsystems.
- Integration role: Core UX localization for task buttons, tooltips, overlays, context actions, and advanced behavior settings.
- Risks: Multiple new strings untranslated (audio indicator/mute-flow, new sorting/scroll options, no-titlebar/screencast actions), many fuzzy entries, and typographic inconsistency (curly apostrophe in source text) can produce mixed locale quality.
- Study notes: High-priority review target; verify `%1` placeholders/plurals and action consistency (“Pin/Unpin”, “Move to Desktop/Activity”, media verbs).

### `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.trash.po`
- Purpose: Esperanto localization for Trash widget.
- Important symbols/configuration: Status states (`Emptying…`, singular/plural item count, `Empty`) and context menu actions (`Open`, `Empty`, `Trash Settings…`).
- Dependencies: `main.qml`; plural rules.
- Integration role: Minimal but user-visible widget text in panel/desktop contexts.
- Risks: Header timestamp appears malformed (`+0100100`), and one fuzzy status entry (“Emptying…”) can cause fallback.
- Study notes: Validate status-word distinction between adjective state (“Empty”) and imperative action (“Empty”).

### `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.windowlist.po`
- Purpose: Esperanto localization for Window List applet.
- Important symbols/configuration: Config for active-app display mode, open-on-hover delay, window filtering (desktop/activity/screen/minimized), sort strategies.
- Dependencies: QML config and main files; window model/sorting behavior.
- Integration role: Localizes dropdown/list window switcher settings and placeholder/title text.
- Risks: Many empty `msgstr` values (new options entirely untranslated), fuzzy entries, and malformed `PO-Revision-Date` (`2022025-03-22`) indicate QA gaps.
- Study notes: Prioritize translating all new config options; verify “open on hover” phrasing for accessibility and timing labels.

### `sources/desktop/plasma-desktop/po/eo/plasma_runner_kwin.po`
- Purpose: Esperanto localization for KRunner plugin that opens KWin debug console.
- Important symbols/configuration: Two core strings in `kwin-runner.cpp` (action name + description).
- Dependencies: C++ KRunner runner module, KDE i18n extraction.
- Integration role: Enables localized command discovery/help in KRunner.
- Risks: Low string volume; risk is mainly stale translation if command semantics change.
- Study notes: Confirm “debug console” terminology aligns with other Plasma runner translations.

### `sources/desktop/plasma-desktop/po/eo/plasma_runner_plasma-desktop.po`
- Purpose: Esperanto localization for Plasma desktop/KWin interactive console runner keywords and descriptions.
- Important symbols/configuration: Keyword triggers (`desktop console`, `wm console`, variants with `:q:`), plus action labels for opening interactive consoles.
- Dependencies: `plasma-desktop-runner.cpp`, KRunner keyword matching.
- Integration role: Affects discoverability/trigger phrases for scripting consoles.
- Risks: Critical typo in translated keyword (`labrortabla konsolo`) may break expected user command input; malformed `PO-Revision-Date` also suggests tooling issues.
- Study notes: Runner keyword translations are functional, not just cosmetic; verify actual trigger behavior with localized terms.

### `sources/desktop/plasma-desktop/po/eo/plasma_shell_org.kde.plasma.desktop.po`
- Purpose: Esperanto localization for broad Plasma shell desktop UI (activities, widget explorer, panel configuration, lock screen, edit mode, applet config dialogs).
- Important symbols/configuration: Massive surface area across `contents/...` QML, including panel position/alignment/visibility/opacity/floating, widget install/uninstall flows, lock screen controls, accessibility labels/tooltips, and configuration dialog scaffolding.
- Dependencies: Plasma shell QML modules, activity manager, lock screen stack, widget explorer, panel tooling; heavy `msgctxt` usage for accessibility and UI role disambiguation.
- Integration role: Central locale file for everyday Plasma desktop interaction and system configuration UI.
- Risks: Many fuzzy entries plus some untranslated newer strings (“Website”, “Get Help”, opacity support note, panel focus setter descriptions, etc.) can produce mixed-language shell UI; this file has highest user-facing impact.
- Study notes: Segment review by domain (panel config, widget explorer, lock screen, activity manager) to manage scale and prevent terminology drift.

### `sources/desktop/plasma-desktop/po/eo/plasma_toolbox_org.kde.paneltoolbox.po`
- Purpose: Esperanto localization for panel toolbox entry points.
- Important symbols/configuration: Accessibility name/description for “Configure Panel…” action.
- Dependencies: `contents/ui/main.qml`.
- Integration role: Small but important for discoverability and screen-reader clarity in panel edit flows.
- Risks: Both entries are fuzzy; ambiguity around “ui” term translation quality.
- Study notes: Align wording with panel configuration strings in shell locale file.

### `sources/desktop/plasma-desktop/po/eo/plasmaactivitymanager.po`
- Purpose: Esperanto localization for activity manager backend status/relative-time labels and activity-switch actions.
- Important symbols/configuration: `sortedactivitiesmodel.cpp` relative-time strings with plural handling (months/days/hours/minutes), `switcherbackend.cpp` walk-through actions.
- Dependencies: C++ activity model/switcher backend; plural forms correctness.
- Integration role: Provides human-readable recency metadata and shortcut action labels in activity management UIs.
- Risks: Relative-time grammar/plurals must stay precise; outdated translation revision (2023) vs newer POT can miss phrasing changes.
- Study notes: Validate plural forms and temporal phrasing consistency with other KDE time-relative translations.

