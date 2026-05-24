# Research: sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012067-fa1924f72089`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Irish localization for the KImpanel Plasma applet (input method panel UI and settings).
- **Important symbols/config:** Covers `Appearance` config, IM list orientation (`Vertical`/`Horizontal`), custom font chooser, panel icon sizing modes, and context actions (`Configure Input Method`, `Reload Config`, `Exit Input Method`).
- **Dependencies:** Maps to QML sources (`qml/ActionMenu.qml`, `ConfigAppearance.qml`, `ContextMenu.qml`, `main.qml`) and KDE i18n context tags (`msgctxt`, `kde-format`).
- **Integration role:** Supplies runtime strings for input-method UX in panel and config dialogs.
- **Risks:** Translation appears complete for listed entries; main risk is semantic drift if upstream QML behavior changes without translator review.

### `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Irish localization for Pager applet (virtual desktops/activities overview and switching).
- **Important symbols/config:** Strings for layout selection, text display modes, behavior on selecting current desktop/activity, and pluralized window-count tooltips.
- **Dependencies:** Backed by QML (`configGeneral.qml`, `main.qml`) and plural-form logic (`nplurals=5`) for Irish.
- **Integration role:** Drives labels/tooltips in pager settings and runtime desktop/activity controls.
- **Risks:** POT date (2026-04-15) is newer than PO revision date (2026-01-21), indicating possible untranslated new upstream strings outside this excerpt.

### `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Irish translations for the “Show Activity Manager” panel widget.
- **Important symbols/config:** Appearance toggles for icon mode and title display; tooltips for current activity and click action; menu entry for activities config.
- **Dependencies:** QML sources (`ConfigAppearance.qml`, `main.qml`) and Plasma activities subsystem terminology.
- **Integration role:** Localizes a compact launcher/indicator for activity management.
- **Risks:** Small string set, so minor upstream additions can easily create visible English fallbacks if not kept synced.

### `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Irish localization for “Show Desktop” applet (minimize-all and peek behaviors).
- **Important symbols/config:** Distinguishes `Restore Windows` vs `Minimize All Windows`, and `Peek at Desktop` vs stop peek; includes accessibility label for active indicator.
- **Dependencies:** QML controllers (`MinimizeAllController.qml`, `PeekController.qml`, `main.qml`).
- **Integration role:** Provides user-facing action/tooltip text for desktop reveal interactions.
- **Risks:** Behaviorally sensitive wording; mistranslation could invert user expectation between temporary peek and full minimize.

### `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large Irish localization surface for Task Manager applet (appearance, behavior, context menu, tooltips, media/audio controls).
- **Important symbols/config:** Extensive config axes (grouping, sorting, filtering by desktop/activity/screen, scroll behavior, multi-row/column layout, icon spacing); rich context menu actions; pluralized notifications and counts.
- **Dependencies:** Mixed C++ (`backend.cpp`) and many QML files (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`), plus compositor/window-management capabilities.
- **Integration role:** Central localization for one of Plasma’s most interactive components; affects discoverability and correctness of window/media/task operations.
- **Risks:** High regression surface from upstream string churn; potential terminology inconsistency across similar actions; one obsolete (`#~`) entry indicates active evolution and possible stale translations.

### `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Irish localization for Trash widget status and menu actions.
- **Important symbols/config:** Key runtime states (`Emptying…`, item counts with plural rules, `Empty`) and actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** `main.qml` status/action bindings and KDE pluralization.
- **Integration role:** Ensures clear state/action language for destructive operations.
- **Risks:** Low complexity; primary risk is mistranslating destructive action labels, but current terms are explicit.

### `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Irish localization for Window List applet configuration and placeholder/runtime labels.
- **Important symbols/config:** Active-app display mode, hover-open delay, window filtering flags, sort modes, empty-state placeholder.
- **Dependencies:** `ConfigGeneral.qml`, `main.qml`; behavior differs by panel orientation and desktop containment.
- **Integration role:** Localizes configuration UX for an alternative to task manager-style switching.
- **Risks:** Several entries have empty `msgstr` (notably `Sort:` and multiple sort options), causing English fallback in Irish UI; this is a concrete localization gap.

### `sources/desktop/plasma-desktop/po/ga/plasma_runner_keys.po`
- **Purpose:** Irish translations for KRunner “keys” runner (shortcut discovery).
- **Important symbols/config:** Usage tip explains query behavior (`:q:` matching names/descriptions), and label format `%1 - %2`.
- **Dependencies:** C++ plugin (`keysrunner.cpp`) and KRunner runner API string contracts.
- **Integration role:** Localizes command/help text for keyboard shortcut search in launcher.
- **Risks:** Placeholder semantics (`:q:`, `%1/%2`) must remain intact; any accidental alteration breaks clarity.

### `sources/desktop/plasma-desktop/po/ga/plasma_runner_kwin.po`
- **Purpose:** Irish localization for KRunner entry that opens KWin debug console.
- **Important symbols/config:** Action label and descriptive sentence tied to KWin debug console command.
- **Dependencies:** `kwin-runner.cpp`, KRunner integration, KWin availability.
- **Integration role:** Provides localized discoverability for debugging tooling.
- **Risks:** Minimal string count; functional meaning is technical, so wording accuracy matters for non-expert users.

### `sources/desktop/plasma-desktop/po/ga/plasma_runner_plasma-desktop.po`
- **Purpose:** Irish localization for Plasma/KWin interactive console runner keywords and actions.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, and `:q:` variants), descriptions for opening consoles with script paths, explicit action names.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner keyword matching, script-path argument handling.
- **Integration role:** Localized command grammar for developer-oriented runtime tooling.
- **Risks:** Very old PO revision (2009) vs newer POT indicates potential stale terminology and missing newer strings outside excerpt.

### `sources/desktop/plasma-desktop/po/ga/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Broad Irish localization for Plasma shell desktop package (activity manager, widget explorer, panel/desktop configuration, lock screen UI, edit mode).
- **Important symbols/config:** High-value UX strings for panel geometry/visibility/opacity/floating, widget install/uninstall flow, accessibility text, lock-screen controls, activity operations, confirmation dialogs.
- **Dependencies:** Large QML surface under `contents/` plus shell features (activities, lock screen, panel management, KCM links).
- **Integration role:** Core translation file for shell-level desktop interaction and system UI.
- **Risks:** High churn and complexity; at least one untranslated empty entry (`Margins Separator`, opacity-support tooltip) and one `fuzzy` marker (`New!`) indicate incomplete/uncertain localization.

### `sources/desktop/plasma-desktop/po/ga/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Irish localization for panel toolbox entry points.
- **Important symbols/config:** Accessibility name/description for “Configure Panel…” and opening panel config UI.
- **Dependencies:** `contents/ui/main.qml` and panel edit/toolbox interaction.
- **Integration role:** Provides accessible text for panel configuration affordance.
- **Risks:** Tiny file; accessibility wording is key since it is read by assistive tech.

### `sources/desktop/plasma-desktop/po/ga/plasmaactivitymanager.po`
- **Purpose:** Irish localization for activity manager backend time-relative labels and activity switching actions.
- **Important symbols/config:** Humanized recency phrases (`Used %1 days/months/hours/minutes ago`), coarse bucket labels, and switcher actions (`Walk through activities` forward/reverse).
- **Dependencies:** C++ backend (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`) and plural-form correctness.
- **Integration role:** Supplies temporal metadata text in activity pickers/switchers, improving context for activity relevance.
- **Risks:** Subtle linguistic consistency issues (`Used a moment ago` vs `Used a minute ago` both mapped similarly) may reduce precision; plural handling must stay aligned with Irish rules.

