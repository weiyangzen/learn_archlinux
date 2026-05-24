# Research: sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-013058-0a7c2614b44c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/tr/klipper.po`
- **Purpose:** Turkish localization for Klipper (clipboard manager) UI, settings, actions, and QML views.
- **Important symbols/config:** Heavy use of `msgctxt`, plural entries, and `klipper.kcfg` option labels/tooltips (`SyncClipboards`, `MaxClipItems`, action-popup timeout, MIME actions, image/history policies).
- **Dependencies/integration:** Maps strings from C++ (`configdialog.cpp`, `historymodel.cpp`, `klipper.cpp`) and QML delegates/pages; directly affects clipboard applet and action-command workflows.
- **Risks/study notes:** Large, high-churn file with many behavior-critical explanations; placeholder/context drift is a key risk (`%1`, `%v`, `%s`, `%0-%9`, rich-text tags). Contains obsolete blocks (`#~`) useful for migration history.

## `sources/desktop/plasma-workspace/po/tr/krdb.po`
- **Purpose:** Turkish translation for a small krdb-generated header text.
- **Important symbols/config:** Single formatted block with `%1` timestamp/version insertion.
- **Dependencies/integration:** Bound to `krdb.cpp` output used when KDE writes resource/config stubs.
- **Risks/study notes:** Minimal surface area; ensure preserved newlines/comment markers and `%1` placeholder integrity.

## `sources/desktop/plasma-workspace/po/tr/krunner.po`
- **Purpose:** Localization for KRunner executable and main search UI.
- **Important symbols/config:** CLI options (`-c`, background start, plugin filtering/listing), plugin-list header text, QML actions (`Configure`, `Pin`, recent query management).
- **Dependencies/integration:** Crosses `main.cpp`, `view.cpp`, and `qml/RunCommand.qml`; impacts both shell usage and interactive launcher UX.
- **Risks/study notes:** Option/help text must remain precise for terminal users; plugin-name placeholder `%1` and search prompt variants are context-sensitive.

## `sources/desktop/plasma-workspace/po/tr/ksecretprompter.po`
- **Purpose:** Turkish strings for wallet unlock/create password prompt service.
- **Important symbols/config:** Distinct window/title and label contexts for unlock vs create, plus single-instance replacement flag.
- **Dependencies/integration:** Tied to `src/ksecretprompter.cpp` and service `main.cpp`; likely integrated with KWallet/KSecret flows.
- **Risks/study notes:** Security-sensitive wording; avoid ambiguity between authentication, password creation, and wallet target `%1`.

## `sources/desktop/plasma-workspace/po/tr/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (logout/startup/session resource errors).
- **Important symbols/config:** Startup diagnostics, command-line mode options, session-resource exhaustion notifications.
- **Dependencies/integration:** Used by `main.cpp`, `logout.cpp`, `server.cpp`; touches core session lifecycle and recovery messages.
- **Risks/study notes:** Error messaging clarity is critical during boot/session failures; `%1` executable/app references must remain unbroken.

## `sources/desktop/plasma-workspace/po/tr/libkicker.po`
- **Purpose:** Turkish localization for launcher/menu backend (`libkicker`) actions, categories, recents, and power/session entries.
- **Important symbols/config:** Context menus (`Open with`, pinning, hide/unhide, forget recents), model section labels (`Favorites`, `Recent Files`, `Power / Session`).
- **Dependencies/integration:** Shared by app launcher/task menus and recents logic from multiple models (`appsmodel`, `rootmodel`, `systementry`).
- **Risks/study notes:** Terminology consistency across launcher surfaces matters (same action names appear in multiple applets).

## `sources/desktop/plasma-workspace/po/tr/libkmpris.po`
- **Purpose:** Localization for global media control service shortcuts.
- **Important symbols/config:** Shortcut titles for play/pause/seek/volume and shortcut category “Media Controller”.
- **Dependencies/integration:** Consumed by `kded/mprisservice.cpp`; linked to global accelerator registration.
- **Risks/study notes:** Keep labels short/actionable for shortcut settings and OSD-like surfaces.

## `sources/desktop/plasma-workspace/po/tr/libkworkspace.po`
- **Purpose:** Turkish strings for display manager/session listing descriptors.
- **Important symbols/config:** Session format templates (`%1: %2`, `%1 (%2)`), TTY/X login labels, unused slot marker.
- **Dependencies/integration:** Driven by `kdisplaymanager.cpp` in workspace/session tooling.
- **Risks/study notes:** Formatting placeholders represent user/location/session-type tuples; ordering errors would reduce readability.

## `sources/desktop/plasma-workspace/po/tr/libnotificationmanager.po`
- **Purpose:** Localization for notification backend summaries and job/progress wording.
- **Important symbols/config:** Rich pluralized progress patterns for files/items/locations; unread-summary title/action.
- **Dependencies/integration:** Used by notification model internals (`job_p.cpp`, `notifications.cpp`).
- **Risks/study notes:** Plural and placeholder combinations are dense; any mismatch degrades file transfer/job UX.

## `sources/desktop/plasma-workspace/po/tr/oom_notifier.po`
- **Purpose:** Turkish messages for out-of-memory killer notifications.
- **Important symbols/config:** Distinguishes regular app vs background service termination; restart action label.
- **Dependencies/integration:** Bound to `module.cpp` OOM notifier module.
- **Risks/study notes:** Reliability/incident messaging; wording should not imply recoverability when process is already killed.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Localization for Activity Bar applet.
- **Important symbols/config:** Activity switch command and context-menu entries to open/configure activity manager.
- **Dependencies/integration:** QML-only applet (`qml/main.qml`) tied to Plasma Activities subsystem.
- **Risks/study notes:** `%1` activity name interpolation must stay natural in imperative command form.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Turkish strings for analog clock applet configuration and tooltip.
- **Important symbols/config:** Appearance page, seconds hand toggle, timezone display toggle, combined tooltip date/time format.
- **Dependencies/integration:** Config and runtime tooltips in applet QML.
- **Risks/study notes:** Legacy revision (older PO date) vs newer POT suggests potential untranslated/new strings elsewhere.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global application menu applet.
- **Important symbols/config:** Search prompt, single-button/full-menu toggles, cross-screen menu visibility, usage tip.
- **Dependencies/integration:** `appmenumodel.cpp` + applet config QML; ties into appmenu DBus/exported menu support.
- **Risks/study notes:** “single button” and “full menu” semantics affect user expectation; wording should remain explicit.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Turkish config strings for compact calendar applet.
- **Important symbols/config:** Calendar version selector, week numbers, compact icon mode (day vs week number).
- **Dependencies/integration:** Config-only QML strings.
- **Risks/study notes:** Very old PO revision compared with POT; likely stale coverage risk.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Localization for camera-in-use indicator applet.
- **Important symbols/config:** Camera status states (Active/Idle/Error/etc.) and tooltip pluralization for active camera count.
- **Dependencies/integration:** QML applet integrating with camera/session privacy state.
- **Risks/study notes:** Status taxonomy should align with backend states; short status words must remain distinct.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Turkish UI for lightweight clipboard applet wrapper.
- **Important symbols/config:** Empty-state text, clear history, open clipboard configuration.
- **Dependencies/integration:** Frontend applet layered over Klipper functionality.
- **Risks/study notes:** Obsolete QR/action entries show feature movement to other catalogs; keep cross-file consistency with `klipper.po`.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier applet/actions.
- **Important symbols/config:** Mount/eject/safely-remove/repair action set, authorization and busy-state errors, grouped device lists.
- **Dependencies/integration:** C++ action classes + QML representation; tied to Solid/UDisks/polkit workflows.
- **Risks/study notes:** High operational impact; concise imperative wording matters during storage operations and failure recovery.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Comprehensive localization for digital clock, calendar popup, timezones, formatting controls.
- **Important symbols/config:** Many config dimensions (12/24h, date format/custom format docs link, week start, timezone switching, DND date labels).
- **Dependencies/integration:** Multiple QML files plus C++ plugins (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Risks/study notes:** Large and behavior-rich; ensure consistency with analog clock/calendar catalogs and correctness of time-offset plural forms.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for icon widget applet file operations and error reporting.
- **Important symbols/config:** Failure strings for widget folder/file copy, properties/open-containing-folder actions.
- **Dependencies/integration:** `iconapplet.cpp` + applet QML.
- **Risks/study notes:** Path placeholders `%1/%2` appear in failure messages; preserving quoting style helps diagnosis.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Turkish strings for lock/logout applet actions and descriptions.
- **Important symbols/config:** Data-driven action list (`Lock`, `Switch user`, `Shut down`, `Restart`, `Sleep`, `Hibernate`) and tooltips.
- **Dependencies/integration:** `data.js` action metadata + config UI.
- **Risks/study notes:** Must stay aligned with session/power terminology used in `ksmserver`, `sessionrunner`, and look-and-feel logout screens.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Localization for virtual keyboard management applet.
- **Important symbols/config:** States (unavailable/disabled/visible), show behavior policies, settings launcher.
- **Dependencies/integration:** QML applet tied to input-method subsystem and KCM.
- **Risks/study notes:** State labels should be unambiguous since they act as both status and command context.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Turkish strings for media-controller applet playback UI/tooltips.
- **Important symbols/config:** Transport controls, shuffle/repeat, playback rate labels, player-selection mode.
- **Dependencies/integration:** QML views integrated with MPRIS backend.
- **Risks/study notes:** Tooltip multiline guidance (middle-click/scroll) must remain concise and actionable.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Full localization for notifications applet UI, job cards, DND scheduling, and context menus.
- **Important symbols/config:** Extensive pluralized progress/time-remaining strings, action labels, DND presets (“until Monday”, etc.), service availability text.
- **Dependencies/integration:** QML components + `filemenu.cpp` + global shortcuts hooks.
- **Risks/study notes:** Very high string density and reused actions; plural/context correctness is critical for trust in job progress and alert state.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Turkish strings for system monitor applet shell and config tabs.
- **Important symbols/config:** Appearance/details/sensors sections and “Open System Monitor…” action.
- **Dependencies/integration:** Applet QML package likely embedding sensor summaries with launcher into full monitor app.
- **Risks/study notes:** Older revision suggests potential lag vs POT updates.

## `sources/desktop/plasma-workspace/po/tr/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for system tray applet configuration and popup behavior.
- **Important symbols/config:** Per-entry visibility modes, icon size/spacing/direction, risk disclaimers for disabling tray entries (Clipboard/Notifications).
- **Dependencies/integration:** QML config and expanded representation; central to panel UX and plugin host behavior.
- **Risks/study notes:** Advisory text is policy-heavy; translation clarity affects user safety when disabling critical tray components.

## `sources/desktop/plasma-workspace/po/tr/plasma_containmentactions_applauncher.po`
- **Purpose:** Turkish strings for containment action plugin that launches app menus.
- **Important symbols/config:** Config checkbox for sorting apps by name; plugin config title.
- **Dependencies/integration:** `launch.cpp` + `config.ui`, used in desktop/panel mouse action mapping.
- **Risks/study notes:** Small file; terminology should align with main launcher catalogs.

## `sources/desktop/plasma-workspace/po/tr/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for containment right-click context menu plugin.
- **Important symbols/config:** Entries like Show KRunner, Open Terminal, Lock Screen, Display Configuration, separator/other-actions markers.
- **Dependencies/integration:** `menu.cpp`; contributes directly to desktop context menu composition.
- **Risks/study notes:** Marker labels (`[Separator]`, `[Other Actions]`) are structural and should remain clearly non-user-actional.

## `sources/desktop/plasma-workspace/po/tr/plasma_containmentactions_switchwindow.po`
- **Purpose:** Turkish strings for window-switch containment action plugin.
- **Important symbols/config:** Config modes for per-desktop/all-desktop listing and submenu behavior.
- **Dependencies/integration:** `switch.cpp` + `config.ui`; interacts with virtual desktop/window list state.
- **Risks/study notes:** Old revision vs newer POT indicates possible stale translation coverage.

## `sources/desktop/plasma-workspace/po/tr/plasma_interactiveconsole.po`
- **Purpose:** Localization for Plasma/KWin scripting interactive console.
- **Important symbols/config:** Mode toggles (`Plasma`, `KWin`), template/load/use, execute/output/runtime labels.
- **Dependencies/integration:** `interactiveconsole.cpp`; developer tooling in workspace.
- **Risks/study notes:** Technical wording should stay precise for script execution/debug workflows.

## `sources/desktop/plasma-workspace/po/tr/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Strings for lock/logout/splash look-and-feel package.
- **Important symbols/config:** Timed shutdown/restart/logout countdowns, update-install variants, multi-user warnings, firmware/bootloader restart notices.
- **Dependencies/integration:** QML in look-and-feel package (`contents/logout`, `contents/splash`).
- **Risks/study notes:** High-importance confirmation text; plural/countdown correctness is critical to avoid user mistakes.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_appstream.po`
- **Purpose:** Localization for KRunner AppStream runner (discover uninstalled software).
- **Important symbols/config:** Query description using `:q:` trigger syntax and “Get %1…” action label.
- **Dependencies/integration:** `appstreamrunner.cpp`; ties KRunner search to software center/install flow.
- **Risks/study notes:** “non-installed” semantics should remain explicit to avoid confusion with normal app launching.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_baloosearch.po`
- **Purpose:** Turkish strings for Baloo-based file search runner.
- **Important symbols/config:** Category labels (Audio, Images, Documents, etc.) and “Open Containing Folder”.
- **Dependencies/integration:** `baloosearchrunner.cpp`; depends on Baloo index availability.
- **Risks/study notes:** Category terms should remain consistent with Dolphin/Files terminology.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for web-browser bookmarks runner.
- **Important symbols/config:** Trigger/help text for listing/searching bookmarks via `:q:` and keyword `bookmarks`.
- **Dependencies/integration:** `bookmarksrunner.cpp`; integrates browser bookmark backends with KRunner.
- **Risks/study notes:** Duplicate keyword context across browser types should remain stable for discoverability.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_calculatorrunner.po`
- **Purpose:** Turkish strings for calculator runner.
- **Important symbols/config:** Math expression support description (`+ - / * ! ^`), approximation marker, clipboard action.
- **Dependencies/integration:** `calculatorrunner.cpp`; KRunner expression evaluation and result actions.
- **Risks/study notes:** Keep math-function prompt readable for non-technical users while preserving symbol semantics.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner and its config UI.
- **Important symbols/config:** `kill` trigger, SIGTERM/SIGKILL actions, sorting options (CPU usage variants), trigger-word toggle.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Risks/study notes:** Destructive action UX; wording must clearly communicate termination scope and signal type.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_locations.po`
- **Purpose:** Strings for location runner (files, dirs, URLs, email).
- **Important symbols/config:** Match descriptions and action verbs (`Open`, `Go to`, `Send email`, `Launch with`).
- **Dependencies/integration:** `locationrunner.cpp`; bridges filesystem/network URI heuristics in KRunner.
- **Risks/study notes:** Action labels are polymorphic by URI type; translation must preserve that distinction.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “places” runner.
- **Important symbols/config:** Keyword `places`, list-all behavior, query-match description.
- **Dependencies/integration:** `placesrunner.cpp`; integrates file-manager bookmarks/locations.
- **Risks/study notes:** Very concise file; keyword translation impacts command discoverability.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_recentdocuments.po`
- **Purpose:** Turkish strings for recent-documents runner.
- **Important symbols/config:** Query description and action to open containing folder.
- **Dependencies/integration:** `recentdocuments.cpp`; uses recent-files history sources.
- **Risks/study notes:** Very old PO revision; likely candidate for translation refresh checks.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner.
- **Important symbols/config:** App matching description and jump-list result template `%1 - %2`.
- **Dependencies/integration:** `servicerunner.cpp`; core app-launch search experience in KRunner.
- **Risks/study notes:** Separator style in combined labels should remain readable and consistent with UI norms.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_sessions.po`
- **Purpose:** Strings for session-control runner commands.
- **Important symbols/config:** Keyword sets for logout/shutdown/restart/lock/save/switch user; command titles and descriptions.
- **Dependencies/integration:** `sessionrunner.cpp`; maps natural-language triggers to privileged session actions.
- **Risks/study notes:** Trigger terms are critical for command recognition; avoid accidental narrowing of synonym coverage.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, generic shell matching description, execute action.
- **Dependencies/integration:** `shellrunner.cpp`; command lookup/launch via KRunner.
- **Risks/study notes:** Action strings should clearly differentiate direct launch vs terminal launch paths.

## `sources/desktop/plasma-workspace/po/tr/plasma_runner_webshortcuts.po`
- **Purpose:** Turkish strings for web shortcuts runner (including DuckDuckGo bang syntax).
- **Important symbols/config:** Search templates `Search %1 for %2`, private/incognito window variants, provider description.
- **Dependencies/integration:** `webshortcutrunner.cpp`; integrates KDE web shortcuts into KRunner.
- **Risks/study notes:** Private/incognito labels are browser-dependent; dual-string handling is intentional and should be preserved.

## `sources/desktop/plasma-workspace/po/tr/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Localization for solid-color wallpaper plugin config.
- **Important symbols/config:** Color selector label and dialog title.
- **Dependencies/integration:** `contents/ui/config.qml` for color wallpaper module.
- **Risks/study notes:** Minimal; ensure consistency with color-selection wording used in image wallpaper plugin.

## `sources/desktop/plasma-workspace/po/tr/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large Turkish localization for image/slideshow wallpaper plugin and CLI helper.
- **Important symbols/config:** Fill/positioning modes, dynamic wallpaper switching policies, slideshow order/interval/folders, `plasma-apply-wallpaperimage` CLI diagnostics.
- **Dependencies/integration:** QML config UI, plugin backend, file item action plugin, and command-line tool.
- **Risks/study notes:** Broad integration surface; placeholder correctness and mode names are essential for both GUI and scripting automation.

## `sources/desktop/plasma-workspace/po/tr/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (desktop/panel/session OSD, startup errors, edit mode, bug-report prompts).
- **Important symbols/config:** Preview banner controls, OSD labels (audio/network/power profile), panel config visibility, shell CLI flags.
- **Dependencies/integration:** Many core modules (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`).
- **Risks/study notes:** Central UX file with high impact; incorrect short OSD terms or action labels would be immediately user-visible systemwide.

## `sources/desktop/plasma-workspace/po/tr/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin pieces (calendar internals, session settings labels, widget explorer, timezone selector).
- **Important symbols/config:** Widget category taxonomy, compatibility warnings for widget Plasma version mismatches, timezone selector controls.
- **Dependencies/integration:** Cross-module support library used by shell QML/C++ internals.
- **Risks/study notes:** Mixes user-facing and semi-technical warnings; compatibility texts must preserve `%1/%2` version relationships.

## `sources/desktop/plasma-workspace/po/tr/plasmawindowed.po`
- **Purpose:** Turkish strings for `plasmawindowed` tool (run plasmoids in standalone windows).
- **Important symbols/config:** CLI flags for debugger/shell plugin/tray persistence and applet arguments.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks/study notes:** Developer/power-user utility; option text precision matters for scriptability.

## `sources/desktop/plasma-workspace/po/tr/session-shortcuts-kded.po`
- **Purpose:** Localization for session-management global shortcut daemon module.
- **Important symbols/config:** Shortcut names for logout/shutdown/reboot, with/without confirmation, and logout screen.
- **Dependencies/integration:** `main.cpp` registering actions in shortcut infrastructure.
- **Risks/study notes:** Consistency with session runner/applet/logout-screen terminology is important for discoverability.

## `sources/desktop/plasma-workspace/po/tr/soliduiserver.po`
- **Purpose:** Turkish prompt for Solid UI password-required access flows.
- **Important symbols/config:** Single `%1`-based password request string.
- **Dependencies/integration:** `soliduiserver.cpp`; likely used when accessing protected devices/resources.
- **Risks/study notes:** Security prompt clarity and polite imperative form are key; preserve quoted resource name formatting.

