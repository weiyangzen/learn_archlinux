# Research: sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012814-50c58034dae8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [plasma_applet_org.kde.plasma.digitalclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.digitalclock.po)
- **Purpose:** Galician localization for Digital Clock applet UI (clock, calendar, tooltip, time-zone management, clipboard formats).
- **Key symbols/config:** Rich use of `msgctxt`, plural forms (`nplurals=2`), many `%1/%2` placeholders, and action labels from `CalendarView.qml`, `config*.qml`, `main.qml`, plugin C++ files.
- **Dependencies/integration:** Binds to QML and C++ sources in `plasma-workspace` (calendar/event views, timezone model, clipboard menu, tooltip).
- **Risks:** Several untranslated current entries (`msgstr ""` for time-offset strings and tooltip action), plus very large obsolete (`#~`) tail increases review noise.
- **Study notes:** Prioritize untranslated active entries and placeholder/grammar checks for relative-time strings.

### [plasma_applet_org.kde.plasma.icon.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.icon.po)
- **Purpose:** Localization for the desktop icon applet (file operations/properties).
- **Key symbols/config:** Error strings from `iconapplet.cpp`, UI label from `qml/main.qml`.
- **Dependencies/integration:** Integrates with file-manager behavior (`Open Containing Folder`, properties dialogs).
- **Risks:** Very old PO revision (2017) vs newer POT date; potential terminology drift.
- **Study notes:** Revalidate old translations against current KDE style and punctuation conventions.

### [plasma_applet_org.kde.plasma.lock_logout.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.lock_logout.po)
- **Purpose:** Localization for lock/logout power-session applet actions.
- **Key symbols/config:** Action list in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate) plus config labels.
- **Dependencies/integration:** Hooks into session/power backends and logout screen launcher.
- **Risks:** Active untranslated/fuzzy entries (`Unavailable`, fuzzy action labels) can surface mixed-language UI.
- **Study notes:** Resolve fuzzy markers first; verify consistency with `session-shortcuts-kded.po` wording.

### [plasma_applet_org.kde.plasma.manageinputmethod.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.manageinputmethod.po)
- **Purpose:** Localization for virtual keyboard/input method tray applet.
- **Key symbols/config:** Status-state strings (“unavailable/disabled/visible/show on non-mouse/all devices”) and settings entry-point.
- **Dependencies/integration:** Connected to virtual keyboard service and System Settings KCM.
- **Risks:** Newer options are fuzzy; behavior-state wording must stay precise.
- **Study notes:** Confirm terminology for “non-mouse input” and “all input devices” in Galician UX language.

### [plasma_applet_org.kde.plasma.mediacontroller.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.mediacontroller.po)
- **Purpose:** Localization for media control widget (transport controls, playback rate, shuffle/repeat, player selection).
- **Key symbols/config:** Tooltips with multi-line instructions, `%1` placeholders, contextual actions (`Play`, `Pause`, `Open`, `Quit`).
- **Dependencies/integration:** MPRIS/player integration via applet QML.
- **Risks:** Tooltip action lines should be checked for state accuracy (“middle-click to play/pause” consistency).
- **Study notes:** Validate live behavior-text alignment in paused vs playing states.

### [plasma_applet_org.kde.plasma.notifications.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.notifications.po)
- **Purpose:** Localization for notifications/history/jobs UI.
- **Key symbols/config:** Extensive pluralized counters, progress/speed labels, DND scheduling, global shortcut labels, action/context menus.
- **Dependencies/integration:** QML components + C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`, `fileinfo.cpp`), notification daemon/jobs.
- **Risks:** Multiple fuzzy entries with changed placeholder arity (`%3 of %2` patterns) are high-risk for runtime formatting errors.
- **Study notes:** Audit all fuzzy plural entries with placeholder counts; verify consistency of “Clear history” related strings.

### [plasma_applet_org.kde.plasma.systemmonitor.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.systemmonitor.po)
- **Purpose:** Localization for compact System Monitor applet.
- **Key symbols/config:** Config pages (`Appearance`, `%1 Details`, sensor details) and launch action.
- **Dependencies/integration:** Bridges applet to full System Monitor app.
- **Risks:** Small file but old revision can miss tone/style updates.
- **Study notes:** Low-risk; quick pass for terminology normalization.

### [plasma_applet_org.kde.plasma.systemtray.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.systemtray.po)
- **Purpose:** Localization for System Tray UI/configuration (entry visibility, icon size/spacing/direction, safety warnings).
- **Key symbols/config:** Many `@item:inlistbox`/`@info:usagetip` contexts and touch-mode behavior text.
- **Dependencies/integration:** Tray host behavior, per-item lifecycle, popup/hidden icons UI.
- **Risks:** Several active untranslated and fuzzy entries, especially new visibility modes and direction/spacing labels.
- **Study notes:** Prioritize completion of empty `msgstr` and reconcile old “shown/hidden” vocabulary with new taxonomy.

### [plasma_containmentactions_applauncher.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_containmentactions_applauncher.po)
- **Purpose:** Localization for containment action plugin opening app launcher.
- **Key symbols/config:** `config.ui` option and plugin config title.
- **Dependencies/integration:** Mouse/containment action binding.
- **Risks:** Minimal; short surface.
- **Study notes:** Keep “launcher plugin” wording aligned with other containment-action plugins.

### [plasma_containmentactions_contextmenu.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_containmentactions_contextmenu.po)
- **Purpose:** Localization for desktop context-menu containment actions.
- **Key symbols/config:** Menu entries (KRunner, terminal, lock screen, logout screen, display config, separators, wallpaper actions).
- **Dependencies/integration:** Desktop containment context menu.
- **Risks:** Legacy obsolete strings indicate renamed actions; ensure current wording reflects modern UI.
- **Study notes:** Verify consistency with session-related action labels elsewhere.

### [plasma_containmentactions_switchwindow.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_containmentactions_switchwindow.po)
- **Purpose:** Localization for “switch window” containment action plugin.
- **Key symbols/config:** `config.ui` display mode choices and menu grouping (`All Desktops`).
- **Dependencies/integration:** Desktop/window listing behavior.
- **Risks:** PO revision is very old (2015); likely style drift.
- **Study notes:** Recheck terms for desktop/window against current Plasma Galician glossary.

### [plasma_interactiveconsole.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_interactiveconsole.po)
- **Purpose:** Localization for Plasma scripting interactive console.
- **Key symbols/config:** Toolbar mode toggles (Plasma/KWin), editor/output workflow, load/save/execute/runtime strings.
- **Dependencies/integration:** Scripting engine UI and file dialogs.
- **Risks:** Error/help text quality matters for debugging workflows.
- **Study notes:** Confirm technical wording clarity for script load/execute failures.

### [plasma_lookandfeel_org.kde.lookandfeel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_lookandfeel_org.kde.lookandfeel.po)
- **Purpose:** Localization for logout/reboot/shutdown look-and-feel screens and splash tagline.
- **Key symbols/config:** Countdown plurals, firmware/boot-loader warnings, update-and-restart/shutdown actions, accelerator markers.
- **Dependencies/integration:** Session termination UX in Look-and-Feel package QML.
- **Risks:** Fuzzy entries around UEFI/boot-entry phrasing; these are high-visibility and safety-related messages.
- **Study notes:** Validate translated distinctions: firmware settings vs boot loader menu vs specific boot target.

### [plasma_runner_appstream.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_appstream.po)
- **Purpose:** Localization for KRunner AppStream search (non-installed components).
- **Key symbols/config:** Runner description and “Get %1…” action.
- **Dependencies/integration:** AppStream metadata and software-discovery flow.
- **Risks:** Potential wording issue in “non-installed” translation quality.
- **Study notes:** Ensure search-help text is grammatically correct and user-facing clear.

### [plasma_runner_baloosearch.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_baloosearch.po)
- **Purpose:** Localization for Baloo-based file search runner.
- **Key symbols/config:** Content-type category labels (Audio, Images, Videos, etc.), file action.
- **Dependencies/integration:** Baloo indexer and KRunner results UI.
- **Risks:** `File Search` currently untranslated.
- **Study notes:** Check category nouns for plural/collective consistency.

### [plasma_runner_bookmarksrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_bookmarksrunner.po)
- **Purpose:** Localization for browser bookmarks runner.
- **Key symbols/config:** Query description, list-all trigger (`bookmarks`), action text.
- **Dependencies/integration:** Browser/Konqueror bookmark providers.
- **Risks:** Old revision; trigger-word usability may vary with locale expectations.
- **Study notes:** Verify if localized trigger terms should include Galician synonyms.

### [plasma_runner_calculatorrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_calculatorrunner.po)
- **Purpose:** Localization for calculator runner.
- **Key symbols/config:** Copy action, parser help text, approximation label.
- **Dependencies/integration:** KRunner math parser/evaluator.
- **Risks:** Must preserve operator symbols and `:q:` semantics exactly.
- **Study notes:** Confirm that explanatory string remains concise yet complete.

### [plasma_runner_kill.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_kill.po)
- **Purpose:** Localization for process-kill runner and its configuration UI.
- **Key symbols/config:** SIGTERM/SIGKILL actions, trigger word (`kill`), sorting options, config warnings.
- **Dependencies/integration:** Process listing/termination and KRunner config module.
- **Risks:** Safety-critical semantics; ambiguous wording can cause user mistakes.
- **Study notes:** Recheck imperative verbs (“Terminate”, “Kill”) and config title naturalness.

### [plasma_runner_locations.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_locations.po)
- **Purpose:** Localization for location/path/URL/email target runner.
- **Key symbols/config:** Actions (`Open`, `Launch with`, `Go to`, `Send email`) and query help.
- **Dependencies/integration:** File/network URL handling and launcher associations.
- **Risks:** Old revision and mixed target types can make verbs inconsistent.
- **Study notes:** Validate action verbs by target type (file vs URL vs email).

### [plasma_runner_placesrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_placesrunner.po)
- **Purpose:** Localization for file-manager Places runner.
- **Key symbols/config:** Trigger term `places`, list-all/help strings.
- **Dependencies/integration:** Places model from file manager.
- **Risks:** Old translation; trigger discoverability.
- **Study notes:** Check whether “lugares” remains canonical in current KDE Galician UI.

### [plasma_runner_recentdocuments.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_recentdocuments.po)
- **Purpose:** Localization for recent documents runner.
- **Key symbols/config:** Query help and “Open Containing Folder” action.
- **Dependencies/integration:** Recent-documents history service.
- **Risks:** Minimal; old revision.
- **Study notes:** Confirm punctuation/ellipsis consistency with newer files.

### [plasma_runner_services.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_services.po)
- **Purpose:** Localization for application/services runner and jump-list actions.
- **Key symbols/config:** `"%1 - %2"` combined action/app label and query-description text.
- **Dependencies/integration:** App launcher metadata and service descriptions.
- **Risks:** Old PO revision; fuzzy/obsolete traces suggest renamed categories.
- **Study notes:** Validate “services” scope vs “applications” phrasing for modern KRunner behavior.

### [plasma_runner_sessions.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_sessions.po)
- **Purpose:** Localization for session-management runner commands (logout/shutdown/restart/lock/save/switch user).
- **Key symbols/config:** Keyword lists separated by semicolons, command labels, and action descriptions.
- **Dependencies/integration:** Session/power control backend from KRunner.
- **Risks:** Fuzzy shutdown keyword entry; keyword correctness directly affects command matching.
- **Study notes:** Test localized keyword discoverability and avoid unintended aliases.

### [plasma_runner_shell.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_shell.po)
- **Purpose:** Localization for shell-command runner.
- **Key symbols/config:** “Run in Terminal Window”, query description, `Run %1`.
- **Dependencies/integration:** Command execution pipeline and terminal launcher.
- **Risks:** Old translation may not reflect current security/UX wording expectations.
- **Study notes:** Keep command verbs short and unambiguous.

### [plasma_runner_webshortcuts.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_runner_webshortcuts.po)
- **Purpose:** Localization for web-shortcut/bang search runner.
- **Key symbols/config:** Template `Search %1 for %2`, browser action modes (private/incognito), runner description.
- **Dependencies/integration:** Web shortcut providers and browser invocation.
- **Risks:** Needs consistent terminology for privacy modes across browsers.
- **Study notes:** Confirm that “private” vs “incognito” mapping matches runtime branch logic.

### [plasma_wallpaper_org.kde.color.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_wallpaper_org.kde.color.po)
- **Purpose:** Localization for solid-color wallpaper plugin.
- **Key symbols/config:** Color label and color-picker dialog title.
- **Dependencies/integration:** Wallpaper configuration UI.
- **Risks:** Very small/low risk; old revision only.
- **Study notes:** No major follow-up needed.

### [plasma_wallpaper_org.kde.image.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasma_wallpaper_org.kde.image.po)
- **Purpose:** Localization for image/slideshow wallpaper plugin, CLI tool, and file-manager “Set as Wallpaper” actions.
- **Key symbols/config:** Many mode options (positioning, dynamic switching, slideshow order/timers), CLI error strings, DBus/error reporting.
- **Dependencies/integration:** QML config UIs, `plasma-apply-wallpaperimage`, image backend, file item action plugin, lockscreen config.
- **Risks:** Active untranslated/fuzzy strings around dynamic wallpaper mode and selection actions; high placeholder/ellipsis/context density.
- **Study notes:** Verify newly added light/dark/day-night options and multi-surface targets (Desktop/Lockscreen/Both).

### [plasmashell.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasmashell.po)
- **Purpose:** Core Plasma Shell localization (desktop/panel controls, startup errors, OSD labels, actions, CLI options).
- **Key symbols/config:** Numerous context-heavy strings (`@action`, `@info`, OSD short labels), version-banner labels, crash/startup messages.
- **Dependencies/integration:** `desktopview`, `panelview`, `shellcorona`, `osd`, `main.cpp`, feedback subsystem.
- **Risks:** One active untranslated entry (`qml/OsdItem.qml` `%1%`), and version-specific strings may age quickly.
- **Study notes:** Review OSD brevity/clarity and check consistency with related applet/systemtray wording.

### [plasmashellprivateplugin.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasmashellprivateplugin.po)
- **Purpose:** Localization for private shell plugin components (calendar helpers, widget explorer, timezone selector, session settings).
- **Key symbols/config:** Category taxonomies, compatibility warnings, kcfg labels, timezone selector UI, widget install flows.
- **Dependencies/integration:** Calendar QML, widget explorer backend, session lock settings, timezone map selector.
- **Risks:** Some fuzzy entries in compatibility/error messaging; these strings are diagnostics users rely on.
- **Study notes:** Validate compatibility warning wording for “older/newer Plasma” cases and maintain category naming consistency.

### [plasmawindowed.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/plasmawindowed.po)
- **Purpose:** Localization for `plasmawindowed` app wrapper for plasmoids.
- **Key symbols/config:** CLI options (debugger, shell plugin, applet args, keep-alive in tray) and window close action.
- **Dependencies/integration:** Standalone plasmoid host.
- **Risks:** Low; compact file.
- **Study notes:** Ensure command-line help phrasing remains precise for technical users.

### [session-shortcuts-kded.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/session-shortcuts-kded.po)
- **Purpose:** Localization for KDED session-management global shortcuts.
- **Key symbols/config:** Shortcut action names including “without confirmation” variants.
- **Dependencies/integration:** Global shortcut registration and session backend.
- **Risks:** Safety-sensitive commands; translations must clearly signal confirmation bypass.
- **Study notes:** Cross-check wording against `plasma_runner_sessions.po` and logout UI strings.

### [soliduiserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/gl/soliduiserver.po)
- **Purpose:** Localization for Solid UI server device password prompt.
- **Key symbols/config:** Single active prompt string with `%1` device placeholder.
- **Dependencies/integration:** Device access/auth dialogs.
- **Risks:** Very old PO revision (2009); style/terminology likely outdated.
- **Study notes:** Modernize wording and punctuation while preserving prompt clarity.

