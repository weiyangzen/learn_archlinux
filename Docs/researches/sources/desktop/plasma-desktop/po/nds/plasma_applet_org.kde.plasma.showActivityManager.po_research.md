# Research: sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012158-163e80072c60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.kimpanel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.kimpanel.po)
- Purpose: Low Saxon (`nds`) localization catalog for the Plasma input-method panel applet UI and config screens.
- Important symbols/configuration: Standard PO header (`Language: nds`, `Plural-Forms: nplurals=2; plural=n != 1;`), many `msgctxt` accessibility/UI-role contexts, and multiple `#, fuzzy` entries.
- Dependencies: Strings are consumed by QML files (`qml/ActionMenu.qml`, `ConfigAppearance.qml`, `ContextMenu.qml`, `main.qml`) via KDE i18n tooling.
- Integration role: Provides runtime translated labels/tooltips/menu actions in Plasma’s kimpanel applet; empty `msgstr` falls back to source language.
- Risks: Header revision is old (2014) while POT is 2026; many untranslated empty `msgstr`; fuzzy mappings may be semantically wrong under new contexts.
- Study notes: Prioritize reviewing fuzzy entries with changed `msgctxt`; verify placeholder/accessibility strings first because mistranslation affects usability.

## [sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.pager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.pager.po)
- Purpose: Low Saxon localization for the virtual desktop/activity pager widget.
- Important symbols/configuration: Dense use of context-qualified strings for config options, tooltip plurals, and menu actions; includes obsolete historical entries marked `#~`.
- Dependencies: Bound to pager QML (`configGeneral.qml`, `main.qml`) and KDE plural handling (`msgid_plural` + `msgstr[0/1]`).
- Integration role: Localizes pager configuration UX, desktop/activity switching prompts, and context menu actions in panel widget UI.
- Risks: Many strings are untranslated or fuzzy despite 2026 POT; old translations may reflect “desktop-only” terminology and not newer “activity + desktop” dual model.
- Study notes: Compare activity-vs-desktop paired messages carefully; ensure sentence-completion options remain grammatically valid in Low Saxon.

## [sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.showActivityManager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.showActivityManager.po)
- Purpose: Localization for the applet that opens/shows Activity Manager and related appearance options.
- Important symbols/configuration: PO header with 2011 revision, context-heavy strings for icon/title toggles and tooltips.
- Dependencies: QML references (`ConfigAppearance.qml`, `main.qml`) and Plasma activity subsystem naming.
- Integration role: Translates compact applet tooltip/action text and configuration labels for activity display behavior.
- Risks: Significant untranslated content due to stale catalog; fuzzy entries currently reuse generic “Show Activity Manager” wording in places where more specific phrasing is expected.
- Study notes: Audit tooltip specificity (`Current activity is %1`, click hints) since these are user-guidance strings.

## [sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.showdesktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.showdesktop.po)
- Purpose: Localization for “Show Desktop” behaviors (minimize-all and peek modes).
- Important symbols/configuration: Strings split across controllers (`MinimizeAllController.qml`, `PeekController.qml`) with explicit action vs tooltip contexts.
- Dependencies: Consumed by QML controllers and accessibility labels in `main.qml`.
- Integration role: Supplies labels for toggling desktop visibility state and explanatory subtitles.
- Risks: Most new strings are untranslated; legacy obsolete entries show terminology drift from old “Show Desktop” phrasing.
- Study notes: Keep distinction clear between persistent minimize-all and temporary peek semantics to avoid behavior confusion.

## [sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.taskmanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.taskmanager.po)
- Purpose: Large localization catalog for Task Manager (panel tasks, grouping/sorting, tooltips, context menus, media/audio controls, recent files/places).
- Important symbols/configuration: Mix of C++ (`backend.cpp`) and many QML files; extensive contextualization (`@option:check`, `@item:inlistbox`, accessibility/usagetip strings); plural blocks and dynamic `%1` placeholders.
- Dependencies: KDE i18n + Plasma Task Manager backend, compositor capability checks, virtual desktop/activity systems, media/session controls.
- Integration role: Central translation layer for almost all task interaction surfaces, from settings dialogs to per-task context actions.
- Risks: High untranslated volume and many fuzzy strings; contextual mismatch risk is high because short labels (“Sort”, “Does nothing”, “Mute”) appear in multiple semantic locations.
- Study notes: Validate placeholder-bearing strings (`%1`, `%1%`, plural counts) and menu accelerator markers (`&`) to avoid broken shortcuts or malformed runtime text.

## [sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.trash.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.trash.po)
- Purpose: Localization for Trash widget status and menu actions.
- Important symbols/configuration: Status-state strings (emptying, empty, item count plural), action menu entries (`Open`, `Empty`, settings).
- Dependencies: `main.qml` state machine and KDE pluralization.
- Integration role: Provides end-user status text shown directly on widget/tooltip and context menu.
- Risks: Fuzzy flags on key status/action strings; old multiline legacy strings in obsolete section may not match current concise UI.
- Study notes: Confirm count messages and transient state (“Emptying…”) tone consistency, as this widget is state-heavy with short texts.

## [sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.windowlist.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.windowlist.po)
- Purpose: Localization for Window List widget configuration and empty-state messaging.
- Important symbols/configuration: Config options for active-app display mode, hover-open delay (`%1 ms` plural/suffix), filtering and sorting strategies.
- Dependencies: `ConfigGeneral.qml`, `main.qml`, and runtime panel orientation/desktop-placement constraints.
- Integration role: Translates both configuration UX and runtime placeholder/window title labels (“No open windows”, “Plasma Desktop”).
- Risks: Many empty translations; contextual guidance strings depend on layout mode and could become misleading if mistranslated.
- Study notes: Keep consistency with Task Manager terminology (desktop/activity/screen filters) to reduce cross-widget cognitive friction.

## [sources/desktop/plasma-desktop/po/nds/plasma_runner_plasma-desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/nds/plasma_runner_plasma-desktop.po)
- Purpose: Localization for KRunner plugin that opens Plasma/KWin interactive consoles, including keyword triggers.
- Important symbols/configuration: Keyword-like `msgctxt` strings (`desktop console`, `wm console`, variants with `:q:`) plus action descriptions.
- Dependencies: `plasma-desktop-runner.cpp`, KRunner keyword matching, script-path argument handling.
- Integration role: Determines discoverability and localized invocation hints for developer-oriented runner commands.
- Risks: Keyword translation can affect command discoverability; changing translated trigger phrases may break user habits.
- Study notes: Treat keyword strings as quasi-API for users; verify whether locale-specific trigger words are intended to be translated in this module.

## [sources/desktop/plasma-desktop/po/nds/plasma_shell_org.kde.plasma.desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/nds/plasma_shell_org.kde.plasma.desktop.po)
- Purpose: Broad shell-level localization for Plasma Desktop UI: activities, widget explorer, panel settings, lock screen, configuration dialogs, edit mode.
- Important symbols/configuration: Very large QML surface across `contents/...`; heavy use of accessibility/usagetip contexts, plural forms, accelerators (`&`), and placeholder `%1` substitutions.
- Dependencies: Plasma shell components (activity manager, containment config, panel config, widget explorer, lockscreen) plus KDE i18n runtime.
- Integration role: Acts as the translation backbone for core desktop-shell interactions and system configuration workflows.
- Risks: Stale 2014 translation versus 2026 POT yields many untranslated/fuzzy entries; high impact because this file covers primary shell UX and accessibility strings.
- Study notes: Triage by user-critical paths first: lock screen/auth prompts, panel settings actions, and widget explorer controls; then handle broader configuration copy and obsolete `#~` cleanup strategy.

