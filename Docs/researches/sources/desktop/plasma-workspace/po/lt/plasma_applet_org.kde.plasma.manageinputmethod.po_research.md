# Research: sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012892-c64e7fcc3547`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.lock_logout.po`
- Purpose: Lithuanian UI strings for the Lock/Logout Plasma applet (lock, switch user, shutdown, restart, logout, sleep/hibernate).
- Important symbols/configuration: Header metadata (`POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms` with 4-form Lithuanian rule), contextual entries (`msgctxt` like `Suspend to RAM`), and many obsolete `#~` historical strings.
- Dependencies: KDE i18n/Gettext pipeline; source refs in `data.js`, `config.qml`, `ConfigGeneral.qml`.
- Integration role: Supplies localized labels/tooltips/actions for session/power controls in panel/widget UI.
- Risks: Action wording ambiguity (e.g., sleep/hibernate), punctuation/casing drift between old/new strings, and placeholder/context misuse can mislead destructive actions.
- Study notes: Compare active vs obsolete strings to track UX evolution from “Leave…” era to current explicit power/session verbs.

### `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.manageinputmethod.po`
- Purpose: Lithuanian strings for virtual keyboard/input-method applet UI.
- Important symbols/configuration: States (`unavailable`, `disabled`, `visible`) and toggles (“Show on non-mouse input”, “Show with all input devices”); auto-generated translator metadata.
- Dependencies: `qml/main.qml`, KDE i18n.
- Integration role: Localizes status/menu actions for configuring and showing virtual keyboards.
- Risks: State labels are close semantically; mistranslation could invert meaning for accessibility-related behavior.
- Study notes: Check consistency with other keyboard-related modules (lockscreen/OSD/system settings wording).

### `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.mediacontroller.po`
- Purpose: Lithuanian localization for media controller applet (playback controls, rates, tooltips).
- Important symbols/configuration: Context-heavy strings (`Pause` vs `Play`, `%1x`, `-%1` remaining time), multi-line tooltip templates with `%1/%2`.
- Dependencies: QML files (`AlbumArtStackView.qml`, `ExpandedRepresentation.qml`, `main.qml`), MPRIS-oriented media UI stack.
- Integration role: User-facing playback widget text in panel/expanded view.
- Risks: Placeholder ordering and tooltip line breaks; mistranslating control verbs can cause wrong expectations during playback.
- Study notes: Validate terminology consistency across applet, lockscreen media controls, and look-and-feel components.

### `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.notifications.po`
- Purpose: Lithuanian strings for notifications widget/service UI, including jobs/progress and Do Not Disturb.
- Important symbols/configuration: Extensive pluralized metrics (`%1 files`, `%1 min remaining`), contextual actions (`Reply`, `Clear`, `View`, `Configure`), and shortcut/OSD strings.
- Dependencies: Mixed QML + C++ (`components/*.qml`, `filemenu.cpp`, `globalshortcuts.cpp`, `main.qml`).
- Integration role: Core localization layer for notification center, history, job tracking, and DND state feedback.
- Risks: High placeholder/plural density; short-form time strings and `%` counters are error-prone and visible in critical status UI.
- Study notes: This is a high-impact PO for translation QA; prioritize plural correctness and consistency of action verbs.

### `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.systemmonitor.po`
- Purpose: Lithuanian strings for the System Monitor applet wrapper/config.
- Important symbols/configuration: Minimal set (“Appearance”, “Sensors Details”, “Open System Monitor…”), `%1: %2` sensor format.
- Dependencies: `package/contents/config/*.qml`, `package/contents/ui/main.qml`.
- Integration role: Localizes applet title, summary text, and launch action into full System Monitor.
- Risks: Low volume but `%1 Details` and `%1: %2` must keep placeholder semantics.
- Study notes: Small file; easy candidate for regression checks after upstream string changes.

### `sources/desktop/plasma-workspace/po/lt/plasma_applet_org.kde.plasma.systemtray.po`
- Purpose: Lithuanian localization for System Tray applet and its configuration UI.
- Important symbols/configuration: Visibility policy terms, icon size/spacing/direction controls, and warning KUIT tips about disabling tray items/widgets.
- Dependencies: `qml/ConfigGeneral.qml`, tray representation QML components.
- Integration role: Drives localized configuration and runtime controls for tray behavior and hidden items popup.
- Risks: Safety-warning text must stay precise; mistranslation can encourage unsupported disabling of critical tray components.
- Study notes: Verify KUIT tags (`<application>`, `<nl/>`) survive exactly and keep warning tone.

### `sources/desktop/plasma-workspace/po/lt/plasma_containmentactions_applauncher.po`
- Purpose: Lithuanian strings for containment action plugin that launches applications.
- Important symbols/configuration: One config checkbox (“Show applications by name”) and plugin configuration title.
- Dependencies: `config.ui`, `launch.cpp`.
- Integration role: Localizes desktop/panel mouse-action plugin settings for app launcher behavior.
- Risks: Very small file; translation drift mainly from outdated wording vs current launcher UX.
- Study notes: Confirm naming aligns with other “Application Launcher” strings in shell and widget explorer.

### `sources/desktop/plasma-workspace/po/lt/plasma_containmentactions_contextmenu.po`
- Purpose: Lithuanian localization for containment context-menu action plugin.
- Important symbols/configuration: Core entries like “Show KRunner”, “Open Terminal”, “Lock Screen”, separators and grouping labels.
- Dependencies: `menu.cpp`.
- Integration role: Text shown in right-click/containment contextual actions on desktop/panel.
- Risks: Mislabeling system actions (logout/display config) affects discoverability and trust.
- Study notes: Obsolete strings show renamed actions (“Run Command...”, “Leave…”); useful for historical mapping.

### `sources/desktop/plasma-workspace/po/lt/plasma_containmentactions_switchwindow.po`
- Purpose: Lithuanian strings for window-switch containment action plugin.
- Important symbols/configuration: Config radio options for window grouping scope (all, per desktop submenu, current desktop only).
- Dependencies: `config.ui`, `switch.cpp`.
- Integration role: Localized menu/config for window switching actions tied to containment events.
- Risks: Desktop scope labels must be unambiguous; wrong phrasing changes mental model of window lists.
- Study notes: Compare with KWin/task switcher terminology for “desktop” vs “all desktops.”

### `sources/desktop/plasma-workspace/po/lt/plasma_interactiveconsole.po`
- Purpose: Lithuanian localization for Plasma interactive scripting console.
- Important symbols/configuration: Mode switches (`Plasma`, `KWin`), file operations (`Load`, `Save Script File`), execution output/runtime messages.
- Dependencies: `interactiveconsole.cpp`.
- Integration role: Localized developer/debug tooling UI for scripting shell components.
- Risks: Technical verbs (“execute”, “runtime”, load failures) should remain precise for debugging workflows.
- Study notes: Auto-generated translator metadata suggests potential need for human polish of technical phrasing.

### `sources/desktop/plasma-workspace/po/lt/plasma_lookandfeel_org.kde.lookandfeel.po`
- Purpose: Lithuanian strings for look-and-feel package elements, especially logout/splash screens.
- Important symbols/configuration: Countdown plurals for restart/shutdown/logout; update-install variants; firmware/boot-loader notices; button labels with accelerators.
- Dependencies: `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- Integration role: Critical session-transition UI text shown during power/logout flows.
- Risks: High-stakes wording around shutdown/restart/update actions; plural/accelerator mistakes can confuse destructive choices.
- Study notes: Validate consistency with lock/logout applet and session runner command terms.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_appstream.po`
- Purpose: Lithuanian strings for AppStream KRunner plugin (discover non-installed components).
- Important symbols/configuration: Description with `:q:` query token, action label `Get %1…`.
- Dependencies: `appstreamrunner.cpp`.
- Integration role: Localized search provider descriptions/results in KRunner.
- Risks: `:q:` semantics must remain clear; “Get” wording impacts user expectation (install vs view details).
- Study notes: Short file; easy to align with Discover/AppStream product vocabulary.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_baloosearch.po`
- Purpose: Lithuanian localization for Baloo-based file search runner.
- Important symbols/configuration: Result categories (`Audio`, `Images`, `Documents`, etc.) and action “Open Containing Folder”.
- Dependencies: `baloosearchrunner.cpp`, Baloo index/search backend.
- Integration role: User-facing KRunner category and action text for indexed file results.
- Risks: Category noun plurality/case consistency; mistranslation affects filtering readability.
- Study notes: Includes translator placeholder entries (`Your names/emails`) converted to actual values; normal KDE pattern.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_bookmarksrunner.po`
- Purpose: Lithuanian strings for bookmarks KRunner plugin.
- Important symbols/configuration: Query help text and keyword `bookmarks` (context-tagged).
- Dependencies: `bookmarksrunner.cpp`, browser/Konqueror bookmark sources.
- Integration role: Localizes trigger/help text for bookmark listing/search in KRunner.
- Risks: Command keyword translation must stay searchable and intuitive.
- Study notes: Very old revision date vs newer POT implies potential stale wording risk.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_calculatorrunner.po`
- Purpose: Lithuanian localization for calculator runner.
- Important symbols/configuration: Math-expression capability description, `Copy to Clipboard`, and “Approximation” marker.
- Dependencies: `calculatorrunner.cpp`.
- Integration role: Labels for KRunner math results and actions.
- Risks: Mathematical symbol list and approximation semantics must remain exact.
- Study notes: Check terminology parity with Calculator/KCalc UX (“approximation” vs “rounded result”).

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_kill.po`
- Purpose: Lithuanian strings for process-termination runner and its config.
- Important symbols/configuration: Actions `Send SIGTERM/SIGKILL`, trigger word `kill`, sorting options in config UI.
- Dependencies: `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- Integration role: Localized process kill commands/results in KRunner and plugin settings.
- Risks: Security/safety-critical wording; accidental hard-kill expectations if SIGTERM/SIGKILL distinctions blur.
- Study notes: Tooltip text indicates uncertain setting effect; worth checking upstream behavior/docs.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_locations.po`
- Purpose: Lithuanian localization for location/path runner.
- Important symbols/configuration: Supports local files, network paths, internet sites, and email actions (`Send email to %1`).
- Dependencies: `locationrunner.cpp`.
- Integration role: KRunner fallback/open actions for URI-like queries.
- Risks: “Launch with %1” vs “Open %1” distinction may be subtle in translation.
- Study notes: Good cross-check target with `placesrunner` and `shellrunner` wording.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_placesrunner.po`
- Purpose: Lithuanian strings for “places” runner (file manager locations).
- Important symbols/configuration: Trigger word `places` and descriptions for list/search behavior.
- Dependencies: `placesrunner.cpp`, file manager places model.
- Integration role: KRunner integration for quick access to bookmarked/system locations.
- Risks: Minimal; primary risk is discoverability if keyword translation is unnatural.
- Study notes: Old PO revision may lag current places terminology.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_recentdocuments.po`
- Purpose: Lithuanian localization for recent documents runner.
- Important symbols/configuration: Query description and “Open Containing Folder” action.
- Dependencies: `recentdocuments.cpp`, recent-documents data source.
- Integration role: KRunner access to recently used files.
- Risks: Limited; consistency with file-related runners is the main concern.
- Study notes: Obsolete singular “Recent Document” hints older result labeling.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_services.po`
- Purpose: Lithuanian strings for app/service runner (application discovery + jump-list actions).
- Important symbols/configuration: Formatted result `%1 - %2` and description matching app name/description.
- Dependencies: `servicerunner.cpp`, desktop service metadata.
- Integration role: Core KRunner app-launch search localization.
- Risks: Formatting punctuation and action/app ordering must remain clear in result list.
- Study notes: Short active set; many old category strings now obsolete.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_sessions.po`
- Purpose: Lithuanian localization for session-management runner commands.
- Important symbols/configuration: Keyword sets for logout/shutdown/restart/lock/save/switch user; command labels and descriptions.
- Dependencies: `sessionrunner.cpp`, session management APIs.
- Integration role: Enables natural-language KRunner control of session/power operations.
- Risks: High impact if trigger keywords or command semantics are mistranslated; could trigger wrong power action.
- Study notes: Contains transliterated/non-diacritic variants for robustness; useful localization strategy pattern.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_shell.po`
- Purpose: Lithuanian strings for shell command runner.
- Important symbols/configuration: “Run in Terminal Window”, command matching description, `Run %1`.
- Dependencies: `shellrunner.cpp`, shell command execution integration.
- Integration role: Localized command execution affordances in KRunner.
- Risks: Ambiguous execution wording can blur preview vs execute intent.
- Study notes: Very old revision date; review for terminology freshness and security clarity.

### `sources/desktop/plasma-workspace/po/lt/plasma_runner_webshortcuts.po`
- Purpose: Lithuanian localization for web shortcut runner (including DuckDuckGo bangs).
- Important symbols/configuration: Template “Search %1 for %2”, browser-open description with `:q:`, private/incognito variants.
- Dependencies: `webshortcutrunner.cpp`, browser launch integration.
- Integration role: Localized web query actions in KRunner.
- Risks: Private/incognito distinction depends on browser backend; translation should avoid overpromising privacy guarantees.
- Study notes: Check consistency with browser localization for “private/incognito window.”

### `sources/desktop/plasma-workspace/po/lt/plasma_wallpaper_org.kde.color.po`
- Purpose: Lithuanian strings for solid-color wallpaper plugin config.
- Important symbols/configuration: Two labels only (`Color:`, `Select Background Color`).
- Dependencies: `contents/ui/config.qml`.
- Integration role: Localizes minimal wallpaper color chooser UI.
- Risks: Low; mostly consistency with other color-picker labels.
- Study notes: Small, stable, easy smoke-test file.

### `sources/desktop/plasma-workspace/po/lt/plasma_wallpaper_org.kde.image.po`
- Purpose: Lithuanian localization for image/slideshow wallpaper plugin and CLI/file-action helpers.
- Important symbols/configuration: Fill modes, dynamic wallpaper switching policies, slideshow ordering/interval plurals, folder/image management actions, and error/success diagnostics in `plasma-apply-wallpaperimage.cpp`.
- Dependencies: QML UI packages (`imagepackage`, `slideshowpackage`), C++ helper tools/plugins (`plasma-apply-wallpaperimage.cpp`, `imagebackend.cpp`, file item action plugin).
- Integration role: End-to-end localization for wallpaper selection, slideshow config, command-line apply tool, and file-manager context actions.
- Risks: High placeholder/tag density (`%1`, KUIT `<nl/>`), technical error text accuracy, and plural/time-unit correctness.
- Study notes: One of the densest wallpaper PO files; prioritize QA on command-line error strings and dynamic wallpaper options.

### `sources/desktop/plasma-workspace/po/lt/plasmashell.po`
- Purpose: Lithuanian core strings for `plasmashell` runtime, OSD messages, panel/desktop actions, startup errors, and CLI options.
- Important symbols/configuration: Version banner labels, preview-banner hide workflow, OpenGL failure messages, many OSD short-status strings (audio/wifi/bluetooth/power profile), action labels for shell/global shortcuts.
- Dependencies: Multiple C++ sources (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.).
- Integration role: Central localization for shell behavior, diagnostics, and interactive controls.
- Risks: Very high product visibility; mistranslated error/action strings can block troubleshooting or mislead power/network status.
- Study notes: Contains both stable and release-phase strings (Dev/Beta/RC); verify terms stay aligned as versioning code evolves.

### `sources/desktop/plasma-workspace/po/lt/plasmashellprivateplugin.po`
- Purpose: Lithuanian localization for private shell plugin components (calendar, widget explorer, session-private settings, timezone selector, battery naming).
- Important symbols/configuration: Applet category taxonomy, compatibility warnings for widget Plasma versions, timezone selection labels, screen lock setting labels from KConfig schema.
- Dependencies: Mixed QML/C++ across `calendar/*`, `shellprivate/*`, `sessionsprivate/*`, `timezoneselector/*`.
- Integration role: Provides text for many “internal” shell UI surfaces not in primary plasmashell PO.
- Risks: Large semantic spread; version-compatibility warnings and settings descriptions need precise technical wording.
- Study notes: Good map of subsystem boundaries inside shell-private plugin; useful anchor for deeper source study.

### `sources/desktop/plasma-workspace/po/lt/plasmawindowed.po`
- Purpose: Lithuanian strings for `plasmawindowed` executable (run plasmoids in standalone windows).
- Important symbols/configuration: CLI options for debugger/shell plugin/keep-alive/system tray behavior and applet arguments.
- Dependencies: `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- Integration role: Localizes desktop utility used for testing/embedding widgets outside normal shell containment.
- Risks: Option descriptions must be exact for developers/power users; stale translation may misdescribe runtime behavior.
- Study notes: Small but technical; verify “Notification Area” terminology consistency with System Tray translation.

### `sources/desktop/plasma-workspace/po/lt/session-shortcuts-kded.po`
- Purpose: Lithuanian localization for KDED session-management shortcuts module.
- Important symbols/configuration: Shortcut action names including confirmed/unconfirmed logout/shutdown/reboot variants.
- Dependencies: `main.cpp` in session-shortcuts module; global shortcut registration.
- Integration role: User-visible action names in shortcut settings and invocation feedback.
- Risks: “Without Confirmation” wording is safety-critical.
- Study notes: Keep exact parallel structure across the three destructive actions for clarity.

### `sources/desktop/plasma-workspace/po/lt/soliduiserver.po`
- Purpose: Lithuanian strings for Solid UI server prompts (device password request).
- Important symbols/configuration: Single active prompt with `%1` device placeholder.
- Dependencies: `soliduiserver.cpp`, Solid hardware/device stack.
- Integration role: Localized authentication prompt when accessing protected devices.
- Risks: Minimal volume, but placeholder and imperative phrasing must be clear for security prompts.
- Study notes: Obsolete entries indicate older “new device detected” interaction model no longer active.

