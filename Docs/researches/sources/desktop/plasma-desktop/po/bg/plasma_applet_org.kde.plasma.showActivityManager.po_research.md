# Research: sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011953-a7d991c9dab1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Bulgarian localization for the desktop containment/folder-view applet (desktop icons, location/filter/icons config, overlay actions, context menu actions).
- **Important symbols/config:** Rich `msgctxt` usage for UI semantics (`@title:group`, `@option:check`, accessibility/tooltips); plural rule `nplurals=2`; source mappings span QML (`Config*.qml`, `FolderView*.qml`) and C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Dependencies:** KDE i18n pipeline (`kde-format`, `kde-kuit-format`), Plasma QML UI, folder plugin backend (`plugins/folder/*`).
- **Integration role:** Supplies user-facing text for desktop file presentation, sorting/arrangement, previews, trash actions, and desktop warnings.
- **Risks:** Very high string volume increases drift risk; at least one translation typo is visible (`не можеда`), and consistency across similar terms (“View”, “Sort”, “Preview”) is easy to regress.
- **Study notes:** This file is a primary vocabulary source for desktop/folder UX; good candidate for terminology normalization and fuzzy-check sweeps.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.panel.po`
- **Purpose:** Bulgarian localization for panel applet editing overlay.
- **Important symbols/config:** Strings target `ConfigOverlay.qml` and `main.qml` for remove/configure/alternatives, spacer sizing, and panel edit-mode entry.
- **Dependencies:** Plasma panel edit UI + KDE localization context annotations.
- **Integration role:** Provides localized controls when modifying panel content and layout elements.
- **Risks:** Small file but high-impact actions (“Remove”, “Configure…”); mistranslation would directly affect destructive UI actions.
- **Study notes:** Keep terms aligned with shell-wide panel configuration wording to avoid mixed terminology.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Bulgarian localization for keyboard layout widget configuration.
- **Important symbols/config:** Covers display style options, “No flag available”, and jump-to keyboard KCM (“Configure…”).
- **Dependencies:** QML config pages and keyboard settings module entrypoint.
- **Integration role:** Localizes how users choose label/icon style and reach full keyboard layout settings.
- **Risks:** Minimal scope; short placeholder strings must remain concise for compact panel space.
- **Study notes:** Validate consistency with lockscreen/layout-switcher terminology in shell PO.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Bulgarian localization for Kicker application menu widget.
- **Important symbols/config:** Favorites/activity actions in `code/tools.js`; large `ConfigGeneral.qml` option surface (sorting, categories, search, dark mode, new-app highlighting).
- **Dependencies:** QML menu representation + JS helper actions.
- **Integration role:** Drives text for classic app launcher behavior and accessibility labels in dashboard/list/grid delegates.
- **Risks:** Contains empty `msgstr` entries and `#, fuzzy` markers (notably new “newly-installed” strings), indicating incomplete translation coverage.
- **Study notes:** Prioritize resolving fuzzy/empty strings tied to new-app badges and accessible descriptions.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Bulgarian localization for Kickoff launcher widget.
- **Important symbols/config:** Extensive config and accessibility coverage (icon menu actions, label reset, sidebar placement, favorites/app layout modes, power/session controls).
- **Dependencies:** QML components (`ConfigGeneral`, delegates, header/footer, places page) and JS tools for favorites/activity actions.
- **Integration role:** Core localization for modern launcher interactions and discoverability cues (“No matches”, “Keep Open”, category names).
- **Risks:** Multiple fuzzy strings around “newly-installed” terminology; untranslated/partially updated badge phrasing can degrade UX consistency.
- **Study notes:** Align “newly-installed” wording with Kicker and shell widget-explorer badges.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Bulgarian localization for input method panel applet.
- **Important symbols/config:** Appearance settings for IM list orientation, custom font selection, panel icon scaling modes; context menu actions for IM lifecycle.
- **Dependencies:** QML (`ConfigAppearance.qml`, `ContextMenu.qml`, `ActionMenu.qml`) and input method integration.
- **Integration role:** Localizes IM panel setup and runtime controls (show/hide/reload/configure/exit).
- **Risks:** Terminology around “input method” must stay consistent with broader IME ecosystem; mistranslation can confuse multilingual users.
- **Study notes:** Verify `%1 %2 pt` format rendering and font-dialog wording under narrow panel widths.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Bulgarian localization for virtual desktop/activity pager widget.
- **Important symbols/config:** Options for outlines/icons, current-screen filtering, wrap navigation, layout orientation, text display modes, and selection behavior.
- **Dependencies:** Pager QML config + runtime menu actions for activities/desktops.
- **Integration role:** Provides labels/tooltips for desktop switching UI and pager context actions.
- **Risks:** Pluralized tooltip strings (`…%1 other window(s)`) are sensitive to grammatical correctness; current minimized-window plural phrasing looks potentially inconsistent.
- **Study notes:** Cross-check activity/desktop term consistency with showActivityManager and shell activity manager.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Bulgarian localization for the “Show Activity Manager” applet.
- **Important symbols/config:** Appearance options for icon mode and title display; tooltip text for current activity and manager invocation.
- **Dependencies:** QML config and main component.
- **Integration role:** Localizes compact activity-switch entrypoint on panel/desktop.
- **Risks:** Small but relies on precise “activity” terminology shared across many components.
- **Study notes:** Keep identical phrasing for “Configure Activities…” across all related applets.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Bulgarian localization for Show Desktop / Minimize All applet.
- **Important symbols/config:** Distinguishes minimize-all vs restore and “peek” modes with separate tooltip subtitles.
- **Dependencies:** `MinimizeAllController.qml`, `PeekController.qml`, `main.qml`.
- **Integration role:** Supplies action and accessibility text for desktop reveal behaviors.
- **Risks:** Behavioral pair strings must remain clearly opposite (“Peek” vs “Stop Peeking”, “Minimize” vs “Restore”) to prevent user errors.
- **Study notes:** Good reference for concise action naming conventions.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Bulgarian localization for Task Manager applet (appearance, behavior, context menus, media controls, tooltip metadata).
- **Important symbols/config:** Very broad option surface in `ConfigAppearance.qml` and `ConfigBehavior.qml`; backend strings for recents/places; deep context-menu action set for window/activity/desktop operations.
- **Dependencies:** C++ backend (`backend.cpp`) + QML UI (`Task.qml`, `ContextMenu.qml`, `ToolTipInstance.qml`), KDE audio/media integration.
- **Integration role:** Central localization layer for task grouping, sorting, filtering, task actions, launcher pinning, and media control affordances.
- **Risks:** Dense terminology and many sentence-fragment strings increase mismatch risk; one label has punctuation anomaly (`Използване на многоколонен изглед::`).
- **Study notes:** High-priority file for glossary enforcement and QA on sentence-completion fragments.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Bulgarian localization for Trash applet status and context menu.
- **Important symbols/config:** Includes key state strings (“Emptying…”, item-count pluralization, “Empty”) and actions (“Open”, “Trash Settings…”).
- **Dependencies:** `main.qml` only; simple state-driven UI.
- **Integration role:** Provides concise status/action text for a frequently visible widget.
- **Risks:** `PO-Revision-Date` (2025-05-18) predates `POT-Creation-Date` (2025-11-27), indicating possible untranslated upstream additions.
- **Study notes:** Check for missing entries versus template and ensure menu/action wording is consistent with folder containment trash actions.

## `sources/desktop/plasma-desktop/po/bg/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Bulgarian localization for Window List widget.
- **Important symbols/config:** Active-app display modes, hover-open delay (ms pluralized), filters (desktop/activity/screen/minimized), sorting strategies.
- **Dependencies:** QML config + runtime `main.qml`.
- **Integration role:** Localizes compact window switcher behavior in panel/desktop contexts.
- **Risks:** Some translations look semantically off (e.g., “Icon and name” rendered as “Име на икона”); may reduce clarity.
- **Study notes:** Validate terminology with Task Manager equivalents to reduce cognitive switching for users.

## `sources/desktop/plasma-desktop/po/bg/plasma_runner_keys.po`
- **Purpose:** Bulgarian localization for KRunner “keys/shortcuts” runner.
- **Important symbols/config:** Usage-tip describes query matching behavior (`:q:`); result formatting pattern `%1 - %2`.
- **Dependencies:** `keysrunner.cpp` and KRunner plugin framework.
- **Integration role:** Enables localized shortcut discovery/help text in KRunner.
- **Risks:** Query-help phrasing must stay precise; ambiguity would hurt discoverability.
- **Study notes:** Small file; easy to keep synchronized with runner behavior changes.

## `sources/desktop/plasma-desktop/po/bg/plasma_runner_kwin.po`
- **Purpose:** Bulgarian localization for KRunner command opening KWin debug console.
- **Important symbols/config:** Two core strings: action name and description.
- **Dependencies:** `kwin-runner.cpp`, KRunner, KWin debug console feature.
- **Integration role:** Localized entrypoint for window-manager debugging from launcher.
- **Risks:** Stale metadata (`PO-Revision-Date` 2022 vs POT 2025) suggests aging translation maintenance.
- **Study notes:** Confirm terminology for “debug console” matches plasma-desktop runner file.

## `sources/desktop/plasma-desktop/po/bg/plasma_runner_plasma-desktop.po`
- **Purpose:** Bulgarian localization for Plasma desktop/KWin interactive console runner commands.
- **Important symbols/config:** Keyword triggers (`desktop console`, `wm console`, `:q:` variants) and descriptions for script-path launch behavior.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner, Plasma/KWin consoles.
- **Integration role:** Localizes developer-oriented quick commands for script-driven console opening.
- **Risks:** KRunner keywords are intentionally English; changing them would break command discoverability. File is old (`PO-Revision-Date` 2022).
- **Study notes:** Preserve keyword tokens exactly; only descriptive text should be localized.

## `sources/desktop/plasma-desktop/po/bg/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major Bulgarian localization file for Plasma shell desktop: activities UI, applet error/configuration dialogs, panel settings, widget explorer, lockscreen, edit mode.
- **Important symbols/config:** Extensive accessibility (`@info:whatsthis`, accessible names), configuration flows (`Apply/Cancel` dialogs), panel geometry/visibility/opacity/floating options, lockscreen controls.
- **Dependencies:** Broad QML surface under `contents/*`, shell containment configuration, widget explorer, lockscreen modules.
- **Integration role:** Acts as the primary localization layer for core desktop-shell UX and system configuration interactions.
- **Risks:** Very high blast radius; includes fuzzy string(s) (“newly-installed widgets”), and some strings describe destructive/irreversible actions where clarity is critical.
- **Study notes:** Treat as top-priority QA target; verify consistency across panel, widgets, activities, and lockscreen terminology plus accessibility text quality.

## `sources/desktop/plasma-desktop/po/bg/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Bulgarian localization for panel toolbox entrypoint.
- **Important symbols/config:** Two strings: accessible name and description for opening panel configuration UI.
- **Dependencies:** `contents/ui/main.qml` panel toolbox component.
- **Integration role:** Localizes the affordance users hit to open panel settings.
- **Risks:** Tiny file but accessibility-critical; wording should match panel and shell config files.
- **Study notes:** Keep exact phrase parity with similar “Open Panel configuration ui” strings elsewhere.

## `sources/desktop/plasma-desktop/po/bg/plasmaactivitymanager.po`
- **Purpose:** Bulgarian localization for activity manager backend time-group labels and activity switch actions.
- **Important symbols/config:** Relative-time plural strings (“Used %1 days/months/hours/minutes ago”) and activity traversal commands (forward/reverse).
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`.
- **Integration role:** Supplies human-readable recency bucketing and shortcut action labels for activity navigation.
- **Risks:** Old translation revision (2022) vs newer POT (2025) implies potential drift; relative-time grammar must remain correct across plural forms.
- **Study notes:** Validate temporal phrasing against other KDE components that display relative times for consistency.

