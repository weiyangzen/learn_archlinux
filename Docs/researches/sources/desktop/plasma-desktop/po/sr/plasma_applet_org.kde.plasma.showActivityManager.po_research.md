# Research: sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012284-a08065a0247f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Serbian localization for the Kickoff launcher applet (applications, favorites, places, search, session/power actions, launcher config UI).
- **Important symbols/config:** Dense use of `msgctxt` for UI semantics (`@action`, `@label`, `@info`, accessibility text); Serbian plural rule (`nplurals=4`); many new strings tied to `ConfigGeneral.qml`, `Footer.qml`, `Header.qml`, delegates, and places categories.
- **Dependencies:** Source strings come from QML/JS (`ConfigGeneral.qml`, `main.qml`, `code/tools.js`), KDE i18n runtime, and activities/desktop/session features.
- **Integration role:** Provides all visible text for Kickoff behavior and configuration in Serbian, including accessibility cues and context menus.
- **Risks:** `PO-Revision-Date` (2017) is much older than `POT-Creation-Date` (2026-05-20); many empty `msgstr` and `#, fuzzy` entries indicate incomplete/possibly stale translations.
- **Study notes:** Prioritize untranslated accessibility/config strings and fuzzy entries with changed capitalization/punctuation (`…`, “On the Current Activity”, “Show in Favorites”) to reduce UX inconsistency.

## `sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Serbian localization for the KIMPanel applet (input method panel/menu/configuration).
- **Important symbols/config:** Context-tagged strings for appearance config (orientation, custom font, panel icon sizing), context menu actions, and placeholder labels.
- **Dependencies:** QML files under `qml/` (`ConfigAppearance.qml`, `ContextMenu.qml`, `ActionMenu.qml`, `main.qml`), input method framework integration.
- **Integration role:** Supplies localized labels for IM switching UI and panel controls.
- **Risks:** Revision lag (2017 vs POT 2026-01-08), several fuzzy/empty translations, and terminology drift around “input method” phrasing.
- **Study notes:** Verify consistency of IM terminology and font/panel-size options; confirm placeholders like `(Empty)` remain context-correct.

## `sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Serbian localization for virtual desktop/activity pager.
- **Important symbols/config:** Config options for outlines/icons/layout/text display/current-desktop selection behavior; pluralized tooltip lines for window counts.
- **Dependencies:** `qml/configGeneral.qml`, `qml/main.qml`; desktop/activity subsystems and pager tooltip generation.
- **Integration role:** Localized text for pager settings, context menu actions, and runtime desktop/activity tooltips.
- **Risks:** Very old revision (2016) vs POT 2026-04-15, many fuzzy flags, and mixed “activity vs desktop” context that can mistranslate if `msgctxt` ignored.
- **Study notes:** Recheck all dual-mode strings (“activity/desktop” variants) and plural forms for tooltip summaries.

## `sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Serbian localization for the “Show Activity Manager” applet.
- **Important symbols/config:** Appearance config strings for icon mode and title visibility; tooltip/help text for current activity and launcher action.
- **Dependencies:** `qml/config.qml`, `qml/ConfigAppearance.qml`, `qml/main.qml`; activity manager KCM action.
- **Integration role:** Handles user-facing text for compact activity-switcher widget and its settings.
- **Risks:** Revision is from 2012; several fuzzy entries; likely outdated tone/terminology versus current Plasma UI language.
- **Study notes:** Validate current Serbian wording for “current activity icon/name” and context-menu activity configuration action.

## `sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Serbian localization for show-desktop/minimize-all/peek-desktop applet.
- **Important symbols/config:** Distinct action pairs (`Restore Windows` vs `Minimize All Windows`, `Peek at Desktop` vs stop peeking) and tooltip subtitles.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`; window manager behavior for minimize/peek.
- **Integration role:** Provides action text and accessibility labeling for desktop-exposure controls.
- **Risks:** Fuzzy mappings suggest legacy “Show Desktop” semantics were repurposed; inaccurate strings can invert action meaning.
- **Study notes:** Confirm action-state correctness in translation, especially toggled labels/tooltips.

## `sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Serbian localization for Task Manager applet (tasks, grouping, sorting, previews/tooltips, media controls, context menu actions).
- **Important symbols/config:** Very large string surface from `backend.cpp` and multiple QML config/context/tooltip files; extensive `msgctxt` use for sentence-completion options and accessibility/usagetip text; pluralized notification/tooltips.
- **Dependencies:** Task manager backend, windowing/activities/desktops, media session controls, recent files/places providers, compositor capabilities.
- **Integration role:** Core localization layer for one of Plasma’s most complex interactive widgets.
- **Risks:** High regression risk due to many fuzzy/empty entries; old revision (2017) vs POT 2026-04-15; ambiguous sentence-fragment options may break grammar if context mishandled.
- **Study notes:** Audit by feature cluster (grouping/sorting, input behavior, context menu window ops, audio controls, accessibility). Prioritize untranslated plurals and sentence-fragment options.

## `sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Serbian localization for Trash widget state and menu actions.
- **Important symbols/config:** Status/action distinction for “Empty” via `msgctxt`; pluralized item count; menu entries (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** `main.qml`; trash backend state machine (emptying, count reporting).
- **Integration role:** Exposes trash state and actions on panel/desktop widget.
- **Risks:** Older revision (2016) vs POT 2025-11-27; fuzzy entries around “Empty” can cause verb/state confusion.
- **Study notes:** Keep strict translation separation between noun/state and action verb for emptying.

## `sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Serbian localization for Window List applet configuration and placeholders.
- **Important symbols/config:** Options for active-app label mode, hover-open delay (`ms` plurals), window filtering and sort strategies.
- **Dependencies:** `config.qml`, `ConfigGeneral.qml`, `main.qml`; window model and panel/desktop form-factor logic.
- **Integration role:** Localized configuration UX for window list behavior and ordering.
- **Risks:** Multiple untranslated plural forms (`%1 ms`) and old revision (2016) can leave mixed-language UI.
- **Study notes:** Validate adaptive messages tied to panel orientation/desktop mode and ensure timing-unit plural entries are filled.

## `sources/desktop/plasma-desktop/po/sr/plasma_runner_kwin.po`
- **Purpose:** Serbian localization for KRunner plugin that opens KWin debug console.
- **Important symbols/config:** Two key strings from `kwin-runner.cpp` (command label + description).
- **Dependencies:** KRunner runner plugin interface and KWin debug console availability.
- **Integration role:** Makes runner command discoverable/understandable in Serbian.
- **Risks:** Small surface area, low complexity; primary risk is terminology consistency for “debug console.”
- **Study notes:** Confirm preferred Serbian naming for KWin/Plasma WM debugging tools.

## `sources/desktop/plasma-desktop/po/sr/plasma_runner_plasma-desktop.po`
- **Purpose:** Serbian localization for Plasma desktop/KWin interactive-console runner keywords and descriptions.
- **Important symbols/config:** Keyword entries (`desktop console`, `wm console`, variants with `:q:`) plus action descriptions for script-path usage.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner query parsing, Plasma/KWin interactive consoles.
- **Integration role:** Localizes command triggers and help text for scripting/debug workflows.
- **Risks:** Keyword translation must remain aligned with runner matching behavior; outdated revision (2012) may not reflect current UX patterns.
- **Study notes:** Check whether translated keywords are intended for matching or display-only in this runner implementation before changing them.

## `sources/desktop/plasma-desktop/po/sr/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major Serbian localization catalog for Plasma shell desktop/panel/lockscreen/widget explorer/activity manager/config dialogs.
- **Important symbols/config:** Extremely broad QML coverage (`contents/configuration/*`, `contents/explorer/*`, `contents/lockscreen/*`, etc.); heavy accessibility and action context annotations; many modern UI strings (floating panels, opacity modes, uninstall workflows, lockscreen controls).
- **Dependencies:** Plasma shell UI framework, panel/desktop containment, lockscreen, KCM integration, widget store/install flow, activity subsystem.
- **Integration role:** Central translation file shaping most shell-level user-visible text in Serbian.
- **Risks:** High due to scale + stale revision (2017) vs POT 2026-04-29; many fuzzy/empty entries likely produce mixed Serbian/English across critical shell surfaces.
- **Study notes:** Triage by subsystem (panel config, widget explorer, lockscreen, activity manager). Prioritize accessibility strings and destructive-action labels (`Delete/Remove/Uninstall`) for clarity/safety.

## `sources/desktop/plasma-desktop/po/sr/plasmaactivitymanager.po`
- **Purpose:** Serbian localization for activity-manager backend time-group labels and activity-switch actions.
- **Important symbols/config:** Relative-time plural strings in `sortedactivitiesmodel.cpp`; action names in `switcherbackend.cpp` for forward/reverse activity walking.
- **Dependencies:** Activity history model and activity switcher backend.
- **Integration role:** Provides human-readable recency grouping and switcher action labels.
- **Risks:** Time phrasing and plural morphology are sensitive; incorrect forms degrade recency UX comprehension.
- **Study notes:** Revalidate plural categories against Serbian `Plural-Forms` and ensure consistent lowercase/style with surrounding activity UI.

