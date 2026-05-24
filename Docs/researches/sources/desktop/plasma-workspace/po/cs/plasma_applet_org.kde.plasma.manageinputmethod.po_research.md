# Research: sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012743-e8fe2608d8ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/cs/ksecretprompter.po`
- Purpose: Czech localization for `ksecretprompter`, covering wallet unlock/create prompts and CLI metadata.
- Important symbols/configuration: `%1` wallet name placeholder in `<resource>` markup; app option string “Replace an existing instance”.
- Dependencies: `src/ksecretprompter.cpp`, `src/main.cpp`, KDE i18n/kuit formatting.
- Integration role: User-facing authentication text for wallet operations in Plasma session flows.
- Risks: Placeholder/markup breakage (`<resource>%1</resource>`) or mistranslation can confuse security-sensitive prompts.
- Study notes: Verify action wording consistency between unlock vs create wallet paths.

## `sources/desktop/plasma-workspace/po/cs/ksmserver.po`
- Purpose: Czech strings for KDE session manager (`ksmserver`) startup, session exit, and resource-exhaustion notifications.
- Important symbols/configuration: Access error messages for `%1` paths; session-manager options; server warnings about exhausted restoration resources.
- Dependencies: `logout.cpp`, `main.cpp`, `server.cpp`, XSMP/session management stack.
- Integration role: Core messages for Plasma startup diagnostics, logout state, and session restoration failures.
- Risks: Misleading phrasing in install/startup failures can hinder troubleshooting; `%1` executable lists must remain intact.
- Study notes: Focus on new resource-exhaustion text in `server.cpp` (top consumers, broken app restore path).

## `sources/desktop/plasma-workspace/po/cs/libkicker.po`
- Purpose: Localization for launcher/menu library (`libkicker`) including favorites, recent usage, system actions.
- Important symbols/configuration: Labels for app actions (pin, hide, uninstall/manage add-ons), models (`Favorites`, `Recent Files`, `Power / Session`), internal warning `KICKER_FAVORITES_MODEL`.
- Dependencies: Multiple models (`actionlist.cpp`, `rootmodel.cpp`, `recentusagemodel.cpp`, `systementry.cpp`).
- Integration role: Supplies strings used by app launcher widgets and menu-based navigation in Plasma.
- Risks: Many near-duplicate “Forget…” actions increase ambiguity; technical internal warning string may leak to users.
- Study notes: Check consistency between “Recent” vs “Often Used” variants and singular/plural action phrasing.

## `sources/desktop/plasma-workspace/po/cs/libkmpris.po`
- Purpose: Czech translations for MPRIS service shortcut names and media control category.
- Important symbols/configuration: Shortcut titles for play/pause, next/previous, seek ±5s/±30s, stop, volume controls.
- Dependencies: `kded/mprisservice.cpp`, global shortcuts infrastructure.
- Integration role: Human-readable labels in shortcut settings and media OSD/control surfaces.
- Risks: Inconsistent terminology (“media playback” vs “media”) can reduce discoverability in settings.
- Study notes: Confirm identical wording patterns for symmetric forward/backward seek actions.

## `sources/desktop/plasma-workspace/po/cs/libkworkspace.po`
- Purpose: Localization for display/session descriptors in `libkworkspace`.
- Important symbols/configuration: Session formatting patterns `%1: %2`, `%1 (%2)`, remote X login text.
- Dependencies: `kdisplaymanager.cpp`, display manager/session enumeration.
- Integration role: Backend-generated session/location strings shown in user/session switching contexts.
- Risks: Old PO revision date suggests potential drift from newer source semantics.
- Study notes: Validate “Unused” and remote login strings against current DM/session UI behavior.

## `sources/desktop/plasma-workspace/po/cs/libnotificationmanager.po`
- Purpose: Czech strings for notification/job backend (`libnotificationmanager`), especially file operation progress.
- Important symbols/configuration: Heavy plural logic (`%1/%2/%3`), DND unread summary, “Show Notifications” action.
- Dependencies: `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel*.cpp`, `notifications.cpp`.
- Integration role: Shared notification text consumed by notification UI frontends.
- Risks: Complex plural forms for files/items are error-prone; PO revision predates POT date, so untranslated additions are possible.
- Study notes: Audit Czech plural correctness in mixed “file/item/folder” contexts and unknown-amount cases.

## `sources/desktop/plasma-workspace/po/cs/oom_notifier.po`
- Purpose: Localization for out-of-memory notifier module.
- Important symbols/configuration: `%1` command name in kernel-termination messages; restart action label.
- Dependencies: `module.cpp`, Linux OOM-kill signaling context.
- Integration role: Informs users that a process/service was killed due to low memory and suggests mitigation.
- Risks: This is a high-stakes diagnostic surface; ambiguous wording may hide root cause (kernel OOM vs app crash).
- Study notes: Confirm distinction between foreground app and background service variants.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.activitybar.po`
- Purpose: Czech UI text for Activity Bar applet.
- Important symbols/configuration: “Switch to activity %1”, context-menu actions for activity manager/configuration.
- Dependencies: `qml/main.qml`, activities subsystem.
- Integration role: Small but critical interaction labels for activity switching widget.
- Risks: Mnemonic usage (`&`) and activity naming placeholders must remain valid.
- Study notes: Validate wording for both direct switch and configuration pathways.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.analogclock.po`
- Purpose: Localization for Analog Clock applet config and tooltip.
- Important symbols/configuration: toggles for seconds hand/time zone; tooltip template with `%1` time and `%2` date.
- Dependencies: QML config/main files.
- Integration role: Provides user-visible configuration and hover text for analog clock.
- Risks: Older PO revision may lag recent options; tooltip punctuation/style consistency.
- Study notes: Verify translated “General” grouping and tooltip readability in compact layouts.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.appmenu.po`
- Purpose: Czech strings for Application Menu applet and settings.
- Important symbols/configuration: Search labels, single-button mode, cross-screen menu visibility, delegate usage tip.
- Dependencies: `appmenumodel.cpp`, QML config/delegate files.
- Integration role: Text for global appmenu behavior and discovery.
- Risks: Configuration options can be subtle; wording must clearly distinguish menu scope and button mode.
- Study notes: Check ellipsis style consistency (`…` vs `...`) with project conventions.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.calendar.po`
- Purpose: Localization for calendar applet compact/general settings.
- Important symbols/configuration: week numbers, calendar version, compact icon content mode.
- Dependencies: QML config files.
- Integration role: Controls what calendar icon/popup displays in panel.
- Risks: Very old translation revision likely misses modern option nuance.
- Study notes: Re-check phrases tied to icon compact mode semantics.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.cameraindicator.po`
- Purpose: Czech text for camera usage indicator applet.
- Important symbols/configuration: camera states (Active/Idle/Error/Creating/Suspended/Unknown), plural tooltip for cameras in use.
- Dependencies: `qml/FullRepresentation.qml`, `qml/main.qml`, camera monitoring backend.
- Integration role: Privacy/status indicator in system tray.
- Risks: State labels must be crisp; typo/spacing issues (e.g., “Vytvářím ” trailing space) can leak into UI.
- Study notes: Validate plural forms for `%1 cameras are in use` and state terminology consistency.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.clipboard.po`
- Purpose: Localization for Clipboard applet popup and actions.
- Important symbols/configuration: empty-state text, “Clear History”, “Configure Clipboard…”.
- Dependencies: `qml/main.qml`, clipboard manager.
- Integration role: Main quick-access strings for clipboard history UI.
- Risks: Older revision may miss newer clipboard features; action wording should align with system tray warnings.
- Study notes: Check consistency with system tray’s clipboard-disable warning terminology.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.devicenotifier.po`
- Purpose: Czech translations for removable-device notifier actions, statuses, and errors.
- Important symbols/configuration: mount/eject/safely remove/repair actions; authorization errors; busy-device app list pluralization; short in-progress states.
- Dependencies: action classes, `messageinfo.cpp`, QML device views.
- Integration role: Primary UX for plugging, mounting, checking, and safely removing storage devices.
- Risks: Safety-critical messaging; mistranslation can cause unsafe unplugging or misunderstanding auth failures.
- Study notes: Review contradiction/typo risks (mount vs unmount wording), and kept obsolete string at file end.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.digitalclock.po`
- Purpose: Large Czech localization for Digital Clock applet (clock, calendar, time zones, formatting).
- Important symbols/configuration: many config options (12/24h, date format, manual font style, first day of week, extra time zones, scrolling zone switch), tooltip and offset text.
- Dependencies: multiple QML files plus C++ plugins (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- Integration role: Core panel clock/calendar experience and date-time configuration UX.
- Risks: High complexity with many placeholders/plurals and long tooltips; mistakes directly affect everyday usability.
- Study notes: Prioritize QA on time-zone switching guidance, custom format doc link text, and offset phrasing (`later/earlier`).

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.icon.po`
- Purpose: Localization for icon widget/applet actions and file-operation errors.
- Important symbols/configuration: folder creation/copy failures with `%1/%2`; properties/open-containing-folder.
- Dependencies: `iconapplet.cpp`, QML main.
- Integration role: Desktop icon widget management feedback.
- Risks: Error messages are operational; unclear text can obscure filesystem permission problems.
- Study notes: Verify property title “Properties for %1” across file/folder/icon targets.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.lock_logout.po`
- Purpose: Czech strings for lock/logout applet and its action catalog.
- Important symbols/configuration: `data.js` action names/descriptions (lock, switch user, shutdown, restart, logout, sleep, hibernate) plus unavailable state.
- Dependencies: QML config and JS action data.
- Integration role: Quick power/session controls in panel.
- Risks: Must remain semantically aligned with actual session actions and other session-related applets/runners.
- Study notes: Compare consistency with `plasma_runner_sessions.po` and `ksmserver.po` terminology.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.manageinputmethod.po`
- Purpose: Localization for virtual keyboard/input method management applet.
- Important symbols/configuration: state labels (unavailable/disabled/visible), behavior toggles, settings opener.
- Dependencies: `qml/main.qml`, virtual keyboard subsystem.
- Integration role: User control over on-screen keyboard availability and trigger mode.
- Risks: “non-mouse input” vs “all input devices” wording needs precision to prevent confusion.
- Study notes: Keep terminology synchronized with OSD strings in `plasmashell.po`.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.mediacontroller.po`
- Purpose: Czech UI text for media controller applet (compact + expanded).
- Important symbols/configuration: transport controls, shuffle/repeat, playback rate labels, tooltip gestures (middle-click, scroll), player auto-selection.
- Dependencies: QML files (`AlbumArtStackView`, `ExpandedRepresentation`, `main`), MPRIS data source.
- Integration role: Frontend media playback control in tray/panel.
- Risks: Gesture tooltip text appears inconsistent (pause/play wording); could mislead user behavior.
- Study notes: Verify paused/playing tooltip action verbs and consistency with global media shortcuts.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.notifications.po`
- Purpose: Main notification applet localization: popup controls, job progress UI, DND scheduling, global shortcut feedback.
- Important symbols/configuration: many plural forms, compact countdown strings, “Do not disturb until …”, file menu actions, running jobs summaries.
- Dependencies: QML components, `fileinfo.cpp`, `filemenu.cpp`, `globalshortcuts.cpp`.
- Integration role: Primary notification center and job-monitor UI in Plasma.
- Risks: Very high string volume and plural complexity; mistranslation affects core status readability.
- Study notes: Audit short-status capitalization consistency and punctuation around DND tooltips.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.systemmonitor.po`
- Purpose: Localization for System Monitor applet wrapper/config.
- Important symbols/configuration: appearance/sensor details pages and “Open System Monitor…”.
- Dependencies: QML config/UI package.
- Integration role: Lightweight panel entry into full system monitor.
- Risks: Minor, mostly naming clarity for detail pages.
- Study notes: Check `%1 Details` grammar for Czech inflection in dynamic sensor names.

## `sources/desktop/plasma-workspace/po/cs/plasma_applet_org.kde.plasma.systemtray.po`
- Purpose: Czech text for system tray applet settings, categories, expansion behavior, and safety warnings.
- Important symbols/configuration: visibility modes per entry, icon size/spacing/direction, risk-acknowledgement dialogs for disabling tray icons/clipboard/notifications.
- Dependencies: QML config/expanded representation.
- Integration role: Governs global tray presentation and per-item policy.
- Risks: Advisory text is policy-critical; mistranslation can cause users to disable essential functionality unintentionally.
- Study notes: Validate terminology consistency for panel icon size/spacing and touch-mode auto behavior.

## `sources/desktop/plasma-workspace/po/cs/plasma_containmentactions_applauncher.po`
- Purpose: Localization for containment action plugin that opens application launcher.
- Important symbols/configuration: config checkbox “Show applications by name”, plugin configure title.
- Dependencies: `config.ui`, `launch.cpp`.
- Integration role: Desktop/right-click or containment action customization path.
- Risks: Very old translation; likely stale phrasing against modern launcher naming.
- Study notes: Confirm plugin naming aligns with current “Application Launcher” branding.

## `sources/desktop/plasma-workspace/po/cs/plasma_containmentactions_contextmenu.po`
- Purpose: Czech strings for contextual menu containment actions.
- Important symbols/configuration: actions like KRunner, Terminal, Lock Screen, Logout Screen, Display Configuration; structural tokens `[Separator]`, `[Other Actions]`.
- Dependencies: `menu.cpp`.
- Integration role: Builds right-click menu action set for desktop containment.
- Risks: Structural marker strings must remain recognizable and not user-confusing.
- Study notes: Re-check capitalization consistency between action titles and similar shell actions.

## `sources/desktop/plasma-workspace/po/cs/plasma_containmentactions_switchwindow.po`
- Purpose: Localization for switch-window containment action plugin.
- Important symbols/configuration: display mode options (single list, per-desktop submenu, current desktop only), “All Desktops”.
- Dependencies: `config.ui`, `switch.cpp`.
- Integration role: Context menu based quick window switching behavior.
- Risks: Very old translation may not reflect newer virtual desktop terminology.
- Study notes: Validate “desktop” term consistency with current Plasma UI (“virtual desktop” vs “desktop”).

## `sources/desktop/plasma-workspace/po/cs/plasma_interactiveconsole.po`
- Purpose: Czech strings for Plasma/KWin scripting interactive console.
- Important symbols/configuration: mode tabs, load/save script file, execute/runtime output, script load failure.
- Dependencies: `interactiveconsole.cpp`.
- Integration role: Developer tooling surface for runtime scripting.
- Risks: Error/IO wording should remain precise for debugging workflows.
- Study notes: Confirm toolbar labels distinguish Plasma scripting vs KWin scripting clearly.

## `sources/desktop/plasma-workspace/po/cs/plasma_lookandfeel_org.kde.lookandfeel.po`
- Purpose: Localization for logout/shutdown/restart screen (Look-and-Feel package), including countdowns and update-install actions.
- Important symbols/configuration: plural countdown templates, warnings about other logged-in users, firmware/bootloader entry hints, immediate-action button variants.
- Dependencies: `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- Integration role: Final confirmation UX for session termination and reboot targets.
- Risks: High-impact actions; unclear wording can cause accidental shutdown/restart misunderstanding.
- Study notes: Validate singular/plural countdown fluency and “Install updates + power action” button brevity.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_appstream.po`
- Purpose: Czech strings for KRunner AppStream runner (discover non-installed components).
- Important symbols/configuration: query help text with `:q:`, action “Get %1…”.
- Dependencies: `appstreamrunner.cpp`, AppStream/software center integration.
- Integration role: Bridges search results to software installation workflows.
- Risks: Old translation may not match modern software center branding.
- Study notes: Confirm “Get …” maps naturally to current installer app wording.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_baloosearch.po`
- Purpose: Localization for file search runner backed by Baloo.
- Important symbols/configuration: content categories (Audio/Images/Videos/Documents/etc.), “Open Containing Folder”.
- Dependencies: `baloosearchrunner.cpp`, Baloo index/search backend.
- Integration role: KRunner file discovery with category filtering.
- Risks: Category nouns must be plural/collective correctly; mistranslation weakens result grouping clarity.
- Study notes: Re-check file type labels against file manager taxonomy.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_bookmarksrunner.po`
- Purpose: Czech text for bookmarks search/list KRunner plugin.
- Important symbols/configuration: query description, trigger keyword `bookmarks`, list-all action.
- Dependencies: `bookmarksrunner.cpp`, browser bookmark providers.
- Integration role: Quick browser bookmark access via KRunner.
- Risks: Duplicate keyword entries may diverge over time if one side updates.
- Study notes: Ensure trigger terms remain intuitive for Czech users.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_calculatorrunner.po`
- Purpose: Localization for calculator runner commands/results.
- Important symbols/configuration: math-expression help (`+ - / * ! ^`), “Copy to Clipboard”, approximation marker.
- Dependencies: `calculatorrunner.cpp`.
- Integration role: Inline calculations in launcher/runner UI.
- Risks: Help text symbol list must match actual parser support.
- Study notes: Verify approximation label placement and capitalization in result UI.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_kill.po`
- Purpose: Czech strings for process termination runner and config UI.
- Important symbols/configuration: actions `SIGTERM`/`SIGKILL`, trigger word `kill`, sort options (CPU usage variants), process ID label.
- Dependencies: `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- Integration role: Administrative process control from KRunner.
- Risks: Dangerous action surface; wording should clearly distinguish graceful vs forceful termination.
- Study notes: ToolTip text indicates uncertain effect; worth reviewing upstream for clarity/accuracy.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_locations.po`
- Purpose: Localization for location/URL/path runner.
- Important symbols/configuration: actions “Open”, “Launch with %1”, “Go to %1”, “Send email to %1”.
- Dependencies: `locationrunner.cpp`.
- Integration role: Interprets path-like queries and routes them to apps/network handlers.
- Risks: Ambiguous verbs (open/go/launch) may overlap; must map to correct action types.
- Study notes: Check email action phrasing for locale conventions.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_placesrunner.po`
- Purpose: Czech text for Places runner listing file-manager locations.
- Important symbols/configuration: trigger `places`, list/find descriptions with `:q:`.
- Dependencies: `placesrunner.cpp`.
- Integration role: Quick navigation to bookmarked places via KRunner.
- Risks: Very old translation; potential terminology drift from current Dolphin/Places naming.
- Study notes: Validate that “místa” aligns with current UI labels.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_recentdocuments.po`
- Purpose: Localization for recent-documents runner.
- Important symbols/configuration: “Open Containing Folder”, description of recent name matching.
- Dependencies: `recentdocuments.cpp`.
- Integration role: Access recent files quickly from KRunner.
- Risks: Minimal, mostly consistency with other “Open Containing Folder” strings.
- Study notes: Keep wording aligned with file search and notification file actions.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_services.po`
- Purpose: Czech strings for service/application runner.
- Important symbols/configuration: jump-list result pattern `%1 - %2`; app name/description match help text.
- Dependencies: `servicerunner.cpp`.
- Integration role: Launch/search installed apps and app actions.
- Risks: Old translation may not reflect modern launcher phrasing.
- Study notes: Confirm punctuation around `%1 - %2` remains idiomatic and readable.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_sessions.po`
- Purpose: Localization for session-control runner commands.
- Important symbols/configuration: trigger keyword sets for logout/shutdown/restart/lock/save/switch user; corresponding command labels.
- Dependencies: `sessionrunner.cpp`, session management APIs.
- Integration role: Natural-language KRunner commands for power/session actions.
- Risks: Trigger synonyms must be accurate and non-conflicting; high-impact operations.
- Study notes: Cross-check wording with lock/logout applet and session-shortcuts module.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_shell.po`
- Purpose: Czech text for shell command runner.
- Important symbols/configuration: “Run in Terminal Window”, query syntax description, “Run %1”.
- Dependencies: `shellrunner.cpp`.
- Integration role: Command execution path in KRunner.
- Risks: Old translation, but low complexity; action verb precision still important.
- Study notes: Ensure terminal-run option wording is distinct from direct execution.

## `sources/desktop/plasma-workspace/po/cs/plasma_runner_webshortcuts.po`
- Purpose: Localization for web shortcuts/“bang” query runner.
- Important symbols/configuration: “Search %1 for %2”, help for DuckDuckGo bang syntax, private/incognito action text.
- Dependencies: `webshortcutrunner.cpp`, browser invocation integration.
- Integration role: Web search dispatch from KRunner.
- Risks: Browser-specific private/incognito label differences can confuse users.
- Study notes: Validate dual private/incognito labels against actual browser backend behavior.

## `sources/desktop/plasma-workspace/po/cs/plasma_wallpaper_org.kde.color.po`
- Purpose: Czech strings for solid-color wallpaper plugin config.
- Important symbols/configuration: color selector labels.
- Dependencies: `contents/ui/config.qml`.
- Integration role: Minimal wallpaper configuration UI.
- Risks: Very old but tiny surface; low risk.
- Study notes: Keep terminology consistent with image wallpaper background color selector.

## `sources/desktop/plasma-workspace/po/cs/plasma_wallpaper_org.kde.image.po`
- Purpose: Large localization for image/slideshow wallpaper plugin and CLI wallpaper setter.
- Important symbols/configuration: positioning modes, dynamic wallpaper switching strategy, blur/background color, add/get/select slides, slideshow ordering/intervals, file-item “Set as Wallpaper” actions, CLI error/success messages.
- Dependencies: QML packages, `plasma-apply-wallpaperimage.cpp`, `plugin/imagebackend.cpp`, file-item action plugin.
- Integration role: End-to-end wallpaper selection, slideshow behavior, and command-line integration.
- Risks: Extensive placeholders/plurals and technical errors; mistranslation can break user understanding of destructive actions (remove), fill modes, or CLI diagnostics.
- Study notes: Review “single quote in filename” error clarity and consistency between desktop/lockscreen/both actions.

## `sources/desktop/plasma-workspace/po/cs/plasmashell.po`
- Purpose: Core Czech localization for `plasmashell` itself: startup/version banners, OSD messages, panel/desktop actions, error notifications.
- Important symbols/configuration: many dynamic labels (`KDE Plasma %1` variants), crash/startup options, preview-banner hide flow, OSD states (audio, wifi, bluetooth, power profile), panel configuration toggles.
- Dependencies: broad C++ surfaces (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.).
- Integration role: Foundational user-facing text across the Plasma shell runtime.
- Risks: Central and high-visibility; stale/statically versioned strings (e.g., hardcoded 6.0 variants) may age badly if not maintained.
- Study notes: Validate consistency for action verbs (“show/hide/activate”) and technical warnings (NVIDIA/X11 performance note).

## `sources/desktop/plasma-workspace/po/cs/plasmashellprivateplugin.po`
- Purpose: Localization for private shell plugin components (calendar internals, session settings labels, widget explorer, timezone selector, compatibility warnings).
- Important symbols/configuration: widget category taxonomy, compatibility warning templates `%1/%2`, timezone selectors, session lock settings descriptions.
- Dependencies: multiple internal modules (`calendar/*`, `sessionsprivate/*`, `shellprivate/*`, `timezoneselector/*`).
- Integration role: Supports shared internal UI pieces used by shell applets/config views.
- Risks: Large taxonomy and technical compatibility messages require precise wording; mistranslation may obscure compatibility remediation path.
- Study notes: Pay attention to “user-installed/recently installed” filter semantics and timezone selector accessibility labels.

## `sources/desktop/plasma-workspace/po/cs/plasmawindowed.po`
- Purpose: Czech strings for `plasmawindowed` executable (running a plasmoid in a standalone window).
- Important symbols/configuration: CLI options, tray-persistence behavior when window closes, applet/argument description.
- Dependencies: `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- Integration role: Developer/power-user utility for testing or desktop-independent plasmoid usage.
- Risks: Option descriptions must be unambiguous for CLI users.
- Study notes: Confirm consistency with `plasmashell` option wording for debugger/shell plugin options.

## `sources/desktop/plasma-workspace/po/cs/session-shortcuts-kded.po`
- Purpose: Localization for session-management global shortcuts daemon module.
- Important symbols/configuration: shortcut actions for logout/shutdown/reboot with and without confirmation.
- Dependencies: `main.cpp`, KDED global shortcut registration.
- Integration role: Exposes direct session control shortcuts in shortcut settings and runtime.
- Risks: High-impact actions; “without confirmation” text must remain explicit.
- Study notes: Ensure terminology matches runner and logout-screen labels.

## `sources/desktop/plasma-workspace/po/cs/soliduiserver.po`
- Purpose: Czech translation for Solid UI server password prompt on device/resource access.
- Important symbols/configuration: `%1` resource name in password-required message.
- Dependencies: `soliduiserver.cpp`, Solid hardware/service access flow.
- Integration role: Legacy but important authentication prompt path for protected resources.
- Risks: Very old translation metadata; security prompt wording should be modern and clear.
- Study notes: Verify tone/clarity for password request and consistency with wallet/secret prompts.

