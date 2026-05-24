# Research: sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012022-3e79f027cd6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Spanish locale catalog for the Kickoff launcher applet (applications menu, favorites, categories, search, power/session controls, accessibility strings).
- **Important symbols/config:** Heavy use of `msgctxt` for UI disambiguation (`@action`, `@option`, `@info`, accessibility); plural handling is declared (`nplurals=2`), though this file is mostly singular strings.
- **Dependencies:** Consumed by KDE i18n/gettext at runtime; source references point to QML/JS (`ConfigGeneral.qml`, `main.qml`, `tools.js`).
- **Integration role:** Localizes both config dialog and runtime launcher interactions (sidebar position, view modes, buttons, “New!” badges, KCM entry points).
- **Risks:** Large surface area increases drift risk vs upstream UI changes; context-sensitive duplicates (“Left/Right”, “In a grid/list”) can regress if contexts are altered.
- **Study notes:** Good map of Kickoff feature set from strings alone; useful for tracing user-visible options without opening QML first.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Spanish translations for the Input Method panel applet.
- **Important symbols/config:** Appearance options cover IM list orientation, custom font selection, and panel icon sizing behavior.
- **Dependencies:** QML files (`ConfigAppearance.qml`, `ContextMenu.qml`, `main.qml`) and IM backend actions (reload config, exit IM, per-IM show/hide).
- **Integration role:** Bridges IM framework controls into Plasma panel UI with localized configuration and context menu actions.
- **Risks:** Typo risk visible (`"(Vació)"` likely intended “Vacío”); small catalogs can hide quality issues because fewer review touchpoints.
- **Study notes:** Clear separation of configuration vs operational actions; good candidate for quick l10n QA pass.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Spanish localization for virtual desktop/activity pager.
- **Important symbols/config:** Strings reveal behavior toggles: outlines/icons, per-screen filtering, wrap navigation, layout mode, text mode, and current-desktop click behavior.
- **Dependencies:** QML pager config/runtime (`configGeneral.qml`, `main.qml`), activities and virtual desktop management actions.
- **Integration role:** Localizes both navigation UX and context-menu management workflows (add/remove desktop, configure activities/desktops).
- **Risks:** Dual terminology (activity vs desktop) can confuse translators/users if context shifts; plural tooltip lines must remain grammatically consistent.
- **Study notes:** Strong source for understanding pager feature flags and desktop/activity interaction model.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Spanish strings for the “show activity manager” applet/button.
- **Important symbols/config:** Minimal option set: icon mode (current vs generic), title visibility, tooltip/click affordances.
- **Dependencies:** QML (`ConfigAppearance.qml`, `main.qml`) plus Activities KCM entry.
- **Integration role:** Lightweight launcher into Activity Manager with configurable panel representation.
- **Risks:** Low string count means minor mistranslations have high visibility; trailing-space artifact appears in one source string (“icono genérico de actividad ”).
- **Study notes:** Useful to identify the minimal UX contract for activity-launcher widgets.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Spanish translations for “Show Desktop / Minimize All / Peek” applet.
- **Important symbols/config:** Distinct action states for minimize/restore and peek/stop-peeking; includes accessible active-indicator label.
- **Dependencies:** QML controllers (`MinimizeAllController.qml`, `PeekController.qml`, `main.qml`) and window-manager behavior.
- **Integration role:** Localizes transient desktop exposure controls in panel context.
- **Risks:** Action-pair clarity is critical; any ambiguity can invert user expectation for destructive-feeling actions (minimize all vs restore).
- **Study notes:** Good example of stateful action text design in KDE applets.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Spanish localization for Task Manager applet (appearance, behavior, context menu, tooltips, media controls, recents).
- **Important symbols/config:** Extensive configuration vocabulary (grouping, sorting, click/middle-click/scroll behavior, filtering by desktop/activity/screen, multi-row/column, spacing, launchers behavior).
- **Dependencies:** C++ backend (`backend.cpp`) for recents/places actions, QML for UI and interaction (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`).
- **Integration role:** Central localized layer for task lifecycle, window management commands, and media/session affordances from the panel.
- **Risks:** Very high churn surface; mismatched contexts or outdated strings can break subtle UX semantics. Typography inconsistency risk with apostrophe styles and phrasing in long behavioral sentences.
- **Study notes:** Rich source for reconstructing Task Manager capability matrix without code deep-dive.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Spanish locale file for Trash widget state and menu actions.
- **Important symbols/config:** Core states only (`Emptying…`, item count plural, empty), plus actions (`Open`, `Empty`, settings).
- **Dependencies:** `main.qml` and trash backend status updates.
- **Integration role:** User-facing status and action labels for panel/desktop trash applet.
- **Risks:** Dated metadata (2025 revision) compared with newer files may indicate slower update cadence.
- **Study notes:** Compact and stable; good baseline for plural-form validation.

### `sources/desktop/plasma-desktop/po/es/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Spanish translations for Window List applet.
- **Important symbols/config:** Active-app display mode, hover-open delay (`ms` pluralized), task/window filtering, sort modes.
- **Dependencies:** QML config/runtime (`ConfigGeneral.qml`, `main.qml`), panel orientation constraints.
- **Integration role:** Localizes behavior for a menu/list-based task switcher alternative.
- **Risks:** Constraint text (“vertical panel”, “not on desktop”) must stay synchronized with actual logic to avoid misleading users.
- **Study notes:** Helpful for understanding Window List vs Task Manager feature overlap.

### `sources/desktop/plasma-desktop/po/es/plasma_runner_keys.po`
- **Purpose:** Spanish catalog for KRunner “keys” runner (shortcut search/introspection).
- **Important symbols/config:** One usage-tip description and one action formatting pattern (`%1 - %2`).
- **Dependencies:** `keysrunner.cpp` and KRunner plugin framework.
- **Integration role:** Exposes keyboard shortcut discovery via KRunner queries.
- **Risks:** Minimal strings, so wording precision matters; query token `:q:` must remain intact semantically.
- **Study notes:** Small but functionally important for discoverability workflows.

### `sources/desktop/plasma-desktop/po/es/plasma_runner_kwin.po`
- **Purpose:** Spanish localization for KRunner entry opening KWin debug console.
- **Important symbols/config:** Command label plus explanatory description.
- **Dependencies:** `kwin-runner.cpp`, KWin/Plasma runner integration.
- **Integration role:** Developer/debug affordance surfaced through KRunner.
- **Risks:** Older generator metadata suggests legacy tooling path; small file may miss regular QA.
- **Study notes:** Clear indicator that KRunner includes WM-debug actions, not just user apps.

### `sources/desktop/plasma-desktop/po/es/plasma_runner_plasma-desktop.po`
- **Purpose:** Spanish strings for runner commands opening Plasma/KWin interactive consoles with optional script path.
- **Important symbols/config:** Keyword triggers (`desktop console`, `wm console`, variants with `:q:`), action labels, and descriptions.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner parser, Plasma/KWin console tooling.
- **Integration role:** Command-driven bridge from KRunner to interactive scripting consoles.
- **Risks:** Terminology consistency risk around “script/guion/ruta”; keyword strings are functional and should not be translated in ways that break expectations.
- **Study notes:** Useful for identifying hidden power-user runner keywords.

### `sources/desktop/plasma-desktop/po/es/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major Spanish catalog for Plasma shell desktop/panel UI, widget explorer, configuration dialogs, lock screen, activities UI, and edit mode.
- **Important symbols/config:** Broad set of contexts (`@title`, `@action`, accessibility labels, placeholder/status text), covering panel geometry/visibility/opacity/floating, widget management, shortcuts, lock-screen controls, and error dialogs.
- **Dependencies:** Many QML modules under `contents/` (configuration, explorer, lockscreen, activitymanager, views); ties to KCMs and shell runtime.
- **Integration role:** Primary localization layer for core shell UX; spans both system settings surfaces and day-to-day interaction flows.
- **Risks:** Highest regression risk due to breadth; terminology consistency across subsystems (panel, widgets, lockscreen) is hard. Minor translation glitches can impact accessibility prompts significantly.
- **Study notes:** Best single file for mapping Plasma shell information architecture and user journeys.

### `sources/desktop/plasma-desktop/po/es/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Spanish strings for panel toolbox entry point.
- **Important symbols/config:** Accessible name/description for opening panel configuration UI.
- **Dependencies:** `contents/ui/main.qml` in panel toolbox package.
- **Integration role:** Accessibility-facing wrapper around panel configuration affordance.
- **Risks:** Tiny file; accessibility wording quality has outsized impact.
- **Study notes:** Focused on discoverability and screen-reader clarity rather than broad UI.

### `sources/desktop/plasma-desktop/po/es/plasmaactivitymanager.po`
- **Purpose:** Spanish localization for activity manager backend status strings and activity-switch actions.
- **Important symbols/config:** Relative-time phrasing with plural contexts (months/days/hours/minutes), plus “walk through activities” actions.
- **Dependencies:** C++ backend files (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`).
- **Integration role:** Supplies human-readable recency metadata and switcher command labels used across activity-related UI.
- **Risks:** Time-grammar quality is sensitive; plural correctness is essential for natural output.
- **Study notes:** Good backend-facing l10n sample where strings are model-derived, not just static UI labels.

