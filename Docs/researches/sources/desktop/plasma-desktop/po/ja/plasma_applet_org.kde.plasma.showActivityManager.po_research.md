# Research: sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012132-346ebdfb3dea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose**: Japanese localization for the Kicker application launcher applet (menu UI, config UI, accessibility text, badges, actions).
- **Important symbols/configuration**: `msgctxt`-heavy strings for `ConfigGeneral.qml`, `DashboardRepresentation.qml`, `Item*Delegate.qml`, `main.qml`; metadata includes `Plural-Forms: nplurals=1`.
- **Dependencies**: Source references to QML/JS (`code/tools.js`, `ConfigGeneral.qml`, `MenuRepresentation.qml`), KDE i18n extraction pipeline (`kde-format`, `kde-kuit-format`).
- **Integration role**: Provides user-visible JP strings for launcher behavior toggles (categories/search/appearance) and action menus.
- **Risks**: Many `#, fuzzy` entries and several empty `msgstr` values (`Reset to default icon`, Dark Mode texts, “New!” badges), so Japanese UI can regress to English or stale wording.
- **Study notes**: Compare with kickoff file for newer phrasing patterns (e.g., newly-installed hyphenation and accessibility context quality).

## `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose**: Japanese localization for Kickoff launcher (full launcher with sidebar, tabs, buttons, icon/label controls).
- **Important symbols/configuration**: Rich accessibility/help text (`@info:whatsthis`, tooltips), new icon/menu-label controls, sidebar position and layout mode options.
- **Dependencies**: QML files such as `ConfigGeneral.qml`, `Footer.qml`, `Header.qml`, `LeaveButtons.qml`, delegates; KDE localization tooling.
- **Integration role**: Covers modern launcher UX including compact mode, search plugin config, favorites/app display modes, power/session controls.
- **Risks**: Some `fuzzy` entries remain around “newly-installed” wording; mixed legacy “New!” translation style may reduce consistency.
- **Study notes**: This file appears more up to date than Kicker (2026 revision, newer Lokalize); useful baseline for terminology normalization.

## `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose**: Japanese strings for input method panel widget (IM list orientation, font, context menu actions).
- **Important symbols/configuration**: `ConfigAppearance.qml` options for vertical/horizontal list, custom font, panel icon sizing behavior.
- **Dependencies**: QML UI files (`ActionMenu.qml`, `ContextMenu.qml`, `main.qml`), IM framework integration implied by menu actions (configure/reload/exit IM).
- **Integration role**: Localizes IM panel controls in Plasma panel context.
- **Risks**: Old revision date (2022) vs 2026 POT; several `fuzzy` and empty translations (`%1 %2 pt`) indicate drift.
- **Study notes**: High-priority refresh candidate due to age gap and accessibility-context updates in source.

## `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.pager.po`
- **Purpose**: Japanese localization for virtual desktop/activity pager widget.
- **Important symbols/configuration**: Layout (`Default/Horizontal/Vertical`), text display modes, navigation behavior, current desktop/activity click behavior, context menu actions.
- **Dependencies**: `qml/configGeneral.qml`, `qml/main.qml`; plural messages for window counts.
- **Integration role**: Drives pager config UI and tooltips for desktop/activity switching.
- **Risks**: Many `fuzzy` flags; some new strings untranslated (e.g., “Switch to %1”), likely fallback to English.
- **Study notes**: Terminology must stay consistent with taskmanager/windowlist for desktop/activity filters.

## `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose**: Localization for activity-manager launcher applet (icon/title display options + tooltip/menu action).
- **Important symbols/configuration**: `ConfigAppearance.qml` radio/checkbox controls for icon mode and current activity name visibility.
- **Dependencies**: Small QML set (`config.qml`, `ConfigAppearance.qml`, `main.qml`), activity system integration.
- **Integration role**: Labels the compact applet that opens Activity Manager.
- **Risks**: Old PO revision and several `fuzzy` entries; `&Configure Activities…` currently untranslated.
- **Study notes**: Small file, easy to complete fully; good quick-win for translation coverage.

## `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose**: Japanese strings for “Show Desktop” applet modes (minimize-all vs peek).
- **Important symbols/configuration**: Controller-level action/tooltip pairs in `MinimizeAllController.qml` and `PeekController.qml`, accessibility label in `main.qml`.
- **Dependencies**: QML controllers driving window state operations.
- **Integration role**: Localizes core desktop visibility toggles in panel widget.
- **Risks**: Potential nuance mismatch (“Peek at Desktop” translated as “ウィンドウを隠す”); should verify behavioral accuracy.
- **Study notes**: Recently updated (2026) and mostly complete; focus on semantic precision rather than missing entries.

## `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose**: Large JP localization for Task Manager backend + UI (config, tooltips, context menus, media controls, task actions).
- **Important symbols/configuration**: Extensive `ConfigAppearance.qml` / `ConfigBehavior.qml` settings for grouping, sorting, filtering, click/scroll behavior, multi-row/column behavior.
- **Dependencies**: C++ backend (`backend.cpp`) and many QML components (`Task.qml`, `ContextMenu.qml`, `ToolTipInstance.qml`, etc.), compositor capability checks.
- **Integration role**: Critical translation surface for one of Plasma’s primary interaction components.
- **Risks**: Mixed fuzzy/duplicate source variants (e.g., previews vs tooltips text), possible mistranslation (“By horizontal window position” rendered as height-related wording), typo in “ダウロード”.
- **Study notes**: High-impact QA target; prioritize behavior-sensitive strings and action verbs to avoid UX confusion.

## `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.trash.po`
- **Purpose**: Localization for Trash applet status and menu actions.
- **Important symbols/configuration**: Status states (`Emptying…`, item count plurals, `Empty`), actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies**: Single `main.qml` flow with async state display.
- **Integration role**: Provides compact but frequently seen filesystem utility text in panel/desktop.
- **Risks**: Old 2022 revision with several `fuzzy` tags; may miss newer context semantics.
- **Study notes**: Low-volume file, straightforward modernization candidate.

## `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose**: Japanese localization for Window List widget configuration and empty-state/window title strings.
- **Important symbols/configuration**: Display mode for active app (`Icon and name/Icon/Name`), hover-open delay (`ms`), window filtering and sorting criteria.
- **Dependencies**: `ConfigGeneral.qml`, `main.qml`; integration with window model and panel orientation constraints.
- **Integration role**: Controls discoverability/usability of classic window list behavior in Plasma panels.
- **Risks**: Many empty `msgstr` values (major untranslated surface), old PO revision, fuzzy strings.
- **Study notes**: Coverage gap is obvious; likely visible English fallback in JP locale today.

## `sources/desktop/plasma-desktop/po/ja/plasma_runner_kwin.po`
- **Purpose**: Localization for KRunner plugin that opens KWin debug console.
- **Important symbols/configuration**: Two key strings in `kwin-runner.cpp` (action title + description).
- **Dependencies**: KRunner plugin infrastructure and KWin console availability.
- **Integration role**: Enables discoverable JP command/action text in runner results.
- **Risks**: Minor typo risk (“デバック” vs “デバッグ” in description) affects polish.
- **Study notes**: Small file; quality depends on technical term accuracy.

## `sources/desktop/plasma-desktop/po/ja/plasma_runner_plasma-desktop.po`
- **Purpose**: JP localization for Plasma desktop/KWin interactive console runner keywords and descriptions.
- **Important symbols/configuration**: Keyword entries (`desktop console`, `wm console`, `:q:` variants) and action labels.
- **Dependencies**: `plasma-desktop-runner.cpp`, KRunner keyword matching semantics.
- **Integration role**: Localized discoverability for developer/debug console entrypoints from runner.
- **Risks**: Old revision; keyword translations may affect search behavior expectations if users type JP vs fixed command tokens.
- **Study notes**: Verify whether these keywords are intended to remain English tokens; avoid over-localizing command-critical strings.

## `sources/desktop/plasma-desktop/po/ja/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose**: Core JP localization for Plasma desktop shell UI (activities, widget explorer, applet config, panel settings, lock screen, edit mode).
- **Important symbols/configuration**: Very broad coverage across `contents/configuration/*`, `contents/explorer/*`, `contents/lockscreen/*`, panel geometry/visibility/opacity/floating options.
- **Dependencies**: Extensive QML component graph across shell, containment, explorer, lockscreen, panel toolbox behavior.
- **Integration role**: Central translation file for major desktop-shell interactions and system UI.
- **Risks**: High blast radius; a few fuzzy or potentially inaccurate strings (e.g., tooltip saying action “can be undone” while JP says cannot), plus untranslated/new entries like `Margins Separator` and opacity-support tooltip.
- **Study notes**: Must be reviewed with UI behavior validation, not string-only pass, due to critical system settings semantics.

## `sources/desktop/plasma-desktop/po/ja/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose**: JP localization for panel toolbox entrypoint (“Configure Panel…”).
- **Important symbols/configuration**: Accessibility name/description in `contents/ui/main.qml`.
- **Dependencies**: Panel toolbox QML and panel configuration UI launcher.
- **Integration role**: Tiny but accessibility-relevant bridge into panel settings.
- **Risks**: Old revision, fuzzy markers on both strings.
- **Study notes**: Small file; good candidate for quick a11y-focused cleanup.

## `sources/desktop/plasma-desktop/po/ja/plasmaactivitymanager.po`
- **Purpose**: Localization for activity manager backend timing labels and activity switcher actions.
- **Important symbols/configuration**: Relative-time buckets in `sortedactivitiesmodel.cpp` (months/days/hours/minutes), switcher commands in `switcherbackend.cpp`.
- **Dependencies**: C++ activity model/switcher logic and pluralization behavior (`nplurals=1` Japanese form).
- **Integration role**: Supplies human-readable recency metadata and keyboard-driven activity switching text.
- **Risks**: Old revision relative to POT; time-phrase consistency may diverge from other KDE components.
- **Study notes**: Semantic consistency check recommended for temporal phrasing style across Plasma modules.

