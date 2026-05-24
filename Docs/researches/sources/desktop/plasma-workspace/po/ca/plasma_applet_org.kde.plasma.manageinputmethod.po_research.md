# Research: sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012725-f010d3ec480b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/ca/klipper.po`
- **Purpose:** Catalan UI strings for Klipper (clipboard manager), including config dialog, action system, history UI, and QML delegates.
- **Important symbols/config:** `klipper.kcfg` keys (history size, sync selection/clipboard, ignore images, popup timeout), action/command placeholders (`%s`, `%0..%9`), menu actions (`Clear Clipboard History`, `Show Barcode`, etc.).
- **Dependencies/integration:** Bound to `configdialog.cpp`, `editactiondialog.cpp`, `historymodel.cpp`, `declarative/qml/*`; integrates Klipper core + applet UI + shortcuts.
- **Risks:** Large surface area for translation drift; many behavioral tooltips can mislead users if stale/inaccurate.
- **Study notes:** Contains many obsolete (`#~`) strings, useful to track feature removals (old barcode types, window exclusion UI).

## `sources/desktop/plasma-workspace/po/ca/krdb.po`
- **Purpose:** Minimal Catalan localization for `krdb` (resource/db export helper).
- **Important symbols/config:** Single template header text emitted by `krdb.cpp`.
- **Dependencies/integration:** Tied directly to `krdb.cpp` output generation.
- **Risks:** Very low; only one user-visible string.
- **Study notes:** Despite new POT date, translation revision is old; easy maintenance target.

## `sources/desktop/plasma-workspace/po/ca/krunner.po`
- **Purpose:** Catalan strings for KRunner app binary and Run Command QML shell.
- **Important symbols/config:** CLI flags (`-c` behavior, plugin filtering/listing), UI actions (`Configure`, `Pin`, `Recent Queries`).
- **Dependencies/integration:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`; bridges command-line and QML launcher UX.
- **Risks:** CLI/help text mismatches can break discoverability for automation users.
- **Study notes:** PO revision is older than POT; likely partial untranslated/new strings elsewhere.

## `sources/desktop/plasma-workspace/po/ca/ksecretprompter.po`
- **Purpose:** Localization for wallet/password prompt service (`Unlock Wallet`, `Create Wallet`).
- **Important symbols/config:** Window titles + authentication labels in `src/ksecretprompter.cpp`; app metadata in `src/main.cpp`.
- **Dependencies/integration:** KWallet secret prompt flow; likely DBus/service-triggered prompts.
- **Risks:** Security UX wording must be precise; ambiguity can reduce trust.
- **Study notes:** New file (2026), small and focused.

## `sources/desktop/plasma-workspace/po/ca/ksmserver.po`
- **Purpose:** Catalan strings for Plasma session manager (`ksmserver`) startup/log out/session restore.
- **Important symbols/config:** Permission checks, startup failure diagnostics, remote/locked/no-lockscreen options, session-resource exhaustion notifications.
- **Dependencies/integration:** `main.cpp`, `logout.cpp`, `server.cpp`; central to session lifecycle.
- **Risks:** Error/help text quality directly impacts troubleshooting on broken login/session states.
- **Study notes:** Includes deprecated strings for `$HOME` checks and old shutdown labels, useful for historical behavior changes.

## `sources/desktop/plasma-workspace/po/ca/libkicker.po`
- **Purpose:** Localization for app launcher/menu backend (`libkicker`) actions, models, and system entries.
- **Important symbols/config:** Favorites/recent categories, “Forget …” actions, system power/session commands, KRunner entry.
- **Dependencies/integration:** `actionlist.cpp`, `appsmodel.cpp`, `rootmodel.cpp`, `systementry.cpp`; feeds Kickoff/Application Launcher widgets.
- **Risks:** Mislabeling destructive actions (`Forget All`, shutdown) can cause UX errors.
- **Study notes:** Good map of menu taxonomy (Applications, Places, Files, Power/Session).

## `sources/desktop/plasma-workspace/po/ca/libkmpris.po`
- **Purpose:** Catalan strings for global media-control shortcut service (MPRIS).
- **Important symbols/config:** Shortcut names for play/pause/next/prev/seek/volume category “Media Controller”.
- **Dependencies/integration:** `kded/mprisservice.cpp`; global shortcuts + MPRIS clients.
- **Risks:** Notable directionality issue in Catalan translations for seek forward/backward labels (looks swapped).
- **Study notes:** Small file; high impact on shortcut clarity.

## `sources/desktop/plasma-workspace/po/ca/libkworkspace.po`
- **Purpose:** Localization for display manager/session listing labels.
- **Important symbols/config:** Session formatting patterns (`%1: TTY login`, `%1 (%2)`), remote X login labels.
- **Dependencies/integration:** `kdisplaymanager.cpp`; used in user/session switching contexts.
- **Risks:** Formatting placeholders must remain exact; broken `%1/%2` harms session list readability.
- **Study notes:** Compact but format-string heavy.

## `sources/desktop/plasma-workspace/po/ca/libnotificationmanager.po`
- **Purpose:** Backend notification/job-progress localization.
- **Important symbols/config:** Pluralized copy/move job templates, unread-notification summary, DND summary action.
- **Dependencies/integration:** `job_p.cpp`, `jobsmodel*`, `notifications.cpp`; consumed by notifications applet.
- **Risks:** Plural/context accuracy critical for progress reporting correctness.
- **Study notes:** Shares semantics with `plasma_applet_org.kde.plasma.notifications.po`; consistency matters.

## `sources/desktop/plasma-workspace/po/ca/oom_notifier.po`
- **Purpose:** Strings for out-of-memory kill notifier module.
- **Important symbols/config:** Titles/info for killed app/service, restart action.
- **Dependencies/integration:** `module.cpp`; likely triggered by kernel OOM events.
- **Risks:** Must clearly separate foreground app kill vs background service kill; user guidance affects recovery.
- **Study notes:** New and concise; operationally important for low-memory diagnostics.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity bar applet UI strings.
- **Important symbols/config:** Activity switch label and context menu entries (`Show Activity Manager`, configure activities).
- **Dependencies/integration:** `qml/main.qml`; hooks into Plasma Activities subsystem.
- **Risks:** Low; mostly menu labels.
- **Study notes:** Small file, likely stable.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization.
- **Important symbols/config:** Appearance/general config, seconds hand and timezone toggles, tooltip with current time/date.
- **Dependencies/integration:** `qml/config*.qml`, `qml/main.qml`; ties into date/time service.
- **Risks:** Low; mostly preference labels.
- **Study notes:** Simple companion to digital clock but much smaller scope.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Application menu applet translations.
- **Important symbols/config:** Search field labels, single-button/full menu behavior, cross-screen menu display.
- **Dependencies/integration:** `appmenumodel.cpp`, `qml/configGeneral.qml`, `qml/MenuDelegate.qml`.
- **Risks:** UX ambiguity if “single button/full menu” wording is unclear.
- **Study notes:** Configuration text reveals appmenu behavior modes.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet (compact/basic) localization.
- **Important symbols/config:** Week numbers, compact icon content options (day vs week number).
- **Dependencies/integration:** `qml/configGeneral.qml`; likely reused by clock popup calendar.
- **Risks:** Old PO revision suggests potential missing new options.
- **Study notes:** Good for comparing legacy calendar option set vs newer digital clock calendar UI.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera-in-use indicator applet strings.
- **Important symbols/config:** Camera states (`Active`, `Idle`, `Error`, etc.), tooltip plural for cameras in use.
- **Dependencies/integration:** `qml/FullRepresentation.qml`, `qml/main.qml`; integrates with camera/device status backend.
- **Risks:** Privacy-sensitive messaging; status wording must be unambiguous.
- **Study notes:** PO is old relative to POT; check for untranslated new states/features.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Thin wrapper applet strings for clipboard widget shell.
- **Important symbols/config:** Main labels (`Clipboard Contents`, `Clear History`, `Configure Clipboard…`).
- **Dependencies/integration:** `qml/main.qml`; front-end entrypoint over Klipper features.
- **Risks:** Many old strings moved to `klipper.po`; stale file can mask missing feature text.
- **Study notes:** Contains many obsolete entries from earlier embedded QR/edit/history UI.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Removable device notifier applet localization.
- **Important symbols/config:** Mount/eject/repair actions, device status/error messages, accessibility/status text in QML, popup behavior.
- **Dependencies/integration:** `actions/*.cpp`, `messageinfo.cpp`, `qml/*.qml`; relies on Solid/UDisks/polkit flows.
- **Risks:** Safety-critical wording (`Don’t unplug yet`, authorization failures) must be precise.
- **Study notes:** Rich error taxonomy useful for tracing mount/unmount UX paths.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Full digital clock applet localization (clock, calendar, time zones, formatting).
- **Important symbols/config:** Time/date display modes, timezone switching, calendar options, font/manual style controls, DND-style warnings for missing timezone.
- **Dependencies/integration:** Multiple QML config pages + plugin helpers (`timezonemodel`, `clipboardmenu`).
- **Risks:** Large and complex; translation drift likely across many toggles/tooltips.
- **Study notes:** Includes advanced behavior notes (local/system timezone distinction, scrolling to switch timezone).

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** “Icon widget” localization for desktop icon plasmoid.
- **Important symbols/config:** File operation failures, properties/open-containing-folder actions.
- **Dependencies/integration:** `iconapplet.cpp`, `qml/main.qml`.
- **Risks:** Error strings should preserve source/target path placeholders.
- **Study notes:** Small but operational for file/icon handling diagnostics.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/logout applet action labels and descriptions.
- **Important symbols/config:** Action list from `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate).
- **Dependencies/integration:** Applet config + session management commands.
- **Risks:** Power/session action mistranslation can cause user mistakes.
- **Study notes:** Contains obsolete configurable action-list strings from older UI.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard management applet strings.
- **Important symbols/config:** States (`unavailable/disabled/visible`) and show policies (non-mouse input/all devices).
- **Dependencies/integration:** `qml/main.qml`; likely tied to input method framework/Wayland virtual keyboard.
- **Risks:** State wording impacts accessibility workflows.
- **Study notes:** Newer file with clean, focused state model.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller applet UI (playback, rate, shuffle/repeat, player selection).
- **Important symbols/config:** Transport controls, playback rate menu, tooltip gestures (middle-click, scroll volume).
- **Dependencies/integration:** `ExpandedRepresentation.qml`, `main.qml`; front-end over MPRIS.
- **Risks:** Gesture/tooltips must match actual behavior; mismatch harms discoverability.
- **Study notes:** Useful cross-check with `libkmpris.po` shortcut terminology.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Notifications applet and job UI localization.
- **Important symbols/config:** Reply field, job controls (pause/resume/cancel), DND presets, notification history/group controls, shortcut OSD labels.
- **Dependencies/integration:** `components/*.qml`, `filemenu.cpp`, `globalshortcuts.cpp`, `main.qml`.
- **Risks:** High UX impact; many plural/time-relative strings need exact formatting.
- **Study notes:** Core reference for notification interaction model in Plasma 6.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System monitor widget labels and config pages.
- **Important symbols/config:** Appearance/details/sensors detail sections, open full System Monitor action.
- **Dependencies/integration:** package QML under `package/contents/*`.
- **Risks:** Low; concise UI text.
- **Study notes:** Acts as launcher/summary rather than full monitoring UI.

## `sources/desktop/plasma-workspace/po/ca/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray applet + config localization.
- **Important symbols/config:** Visibility policies (`Show when relevant`, `Never show`), icon size/spacing/direction, risk warnings for disabling tray icons/clipboard/notifications.
- **Dependencies/integration:** `qml/ConfigGeneral.qml`, expanded/hidden-items views.
- **Risks:** Configuration warnings are behavior-critical; inaccurate translations can cause support churn.
- **Study notes:** Strong example of explanatory/risk-focused UI copy in KDE.

## `sources/desktop/plasma-workspace/po/ca/plasma_containmentactions_applauncher.po`
- **Purpose:** Desktop containment action plugin (app launcher action) strings.
- **Important symbols/config:** `showAppsByName` checkbox and plugin config title.
- **Dependencies/integration:** `config.ui`, `launch.cpp`; desktop mouse-action plugin system.
- **Risks:** Low.
- **Study notes:** Minimal plugin-specific translation surface.

## `sources/desktop/plasma-workspace/po/ca/plasma_containmentactions_contextmenu.po`
- **Purpose:** Context menu containment action plugin localization.
- **Important symbols/config:** Menu entries (KRunner, terminal, lock screen, logout, display config) and plugin configuration labels.
- **Dependencies/integration:** `menu.cpp`; desktop right-click action stack.
- **Risks:** Command labels must align with actual system actions.
- **Study notes:** Includes tokenized pseudo-items (`[Other Actions]`, `[Separator]`) used in config UI.

## `sources/desktop/plasma-workspace/po/ca/plasma_containmentactions_switchwindow.po`
- **Purpose:** Window-switch containment action plugin strings.
- **Important symbols/config:** UI modes for listing windows (flat/submenu/current desktop), “All Desktops”.
- **Dependencies/integration:** `config.ui`, `switch.cpp`.
- **Risks:** Old translation revision may miss modern desktop/workspace terminology updates.
- **Study notes:** Useful for understanding legacy desktop-scoped window menu behaviors.

## `sources/desktop/plasma-workspace/po/ca/plasma_interactiveconsole.po`
- **Purpose:** Plasma interactive scripting console localization.
- **Important symbols/config:** Execute mode switches (`Plasma`, `KWin`), load/save script, runtime/output messages.
- **Dependencies/integration:** `interactiveconsole.cpp`; developer tooling for scripting shell.
- **Risks:** File error strings and runtime messages should remain explicit for debugging.
- **Study notes:** Small but important for power users/dev workflows.

## `sources/desktop/plasma-workspace/po/ca/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package strings, primarily logout/splash screen.
- **Important symbols/config:** Countdown variants (restart/shutdown/logout, with updates), multi-user warnings, firmware/boot-entry restart context, action button labels.
- **Dependencies/integration:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- **Risks:** Session-ending prompts are high-stakes; wording clarity and plural handling are critical.
- **Study notes:** Includes obsolete login/lock-screen strings showing prior shared scope.

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_appstream.po`
- **Purpose:** KRunner AppStream runner localization (find/install non-installed components).
- **Important symbols/config:** Query description and `Get %1…` action label.
- **Dependencies/integration:** `appstreamrunner.cpp`; ties KRunner to software-center/appstream metadata.
- **Risks:** Misleading phrasing can blur “search installed” vs “discover installable”.
- **Study notes:** Tiny but integration-significant runner.

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_baloosearch.po`
- **Purpose:** KRunner file search runner localization.
- **Important symbols/config:** Category filters (Audio, Images, Documents, etc.), “Open Containing Folder”.
- **Dependencies/integration:** `baloosearchrunner.cpp`; depends on Baloo indexing.
- **Risks:** Category names should match backend filter behavior.
- **Study notes:** Updated recently; likely reliable baseline among runner POs.

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_bookmarksrunner.po`
- **Purpose:** Runner for web browser bookmarks.
- **Important symbols/config:** Trigger/list keyword `bookmarks`, query help text.
- **Dependencies/integration:** `bookmarksrunner.cpp`; browser bookmark providers.
- **Risks:** Very old revision; possible modern behavior gaps not reflected.
- **Study notes:** Useful for keyword-driven runner discovery.

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_calculatorrunner.po`
- **Purpose:** Calculator runner localization.
- **Important symbols/config:** Math expression description, “Copy to Clipboard”, approximation marker.
- **Dependencies/integration:** `calculatorrunner.cpp`; expression parser/evaluator backend.
- **Risks:** Expression syntax examples must stay aligned with parser capabilities.
- **Study notes:** Clear, user-facing functional description text.

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_kill.po`
- **Purpose:** Process-termination runner localization.
- **Important symbols/config:** Actions (`SIGTERM`, `SIGKILL`), trigger word `kill`, sorting config labels.
- **Dependencies/integration:** `killrunner.cpp`, `killrunner_config.*`; process model and KCM UI.
- **Risks:** Security/safety sensitive; accidental termination risk if wording ambiguous.
- **Study notes:** Contains legacy caveat tooltip (“not sure this will take effect”).

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_locations.po`
- **Purpose:** Runner for paths/URLs/emails/network locations.
- **Important symbols/config:** Actions (`Open`, `Launch with`, `Go to`, `Send email to`).
- **Dependencies/integration:** `locationrunner.cpp`; file manager + URL handling + mailto integration.
- **Risks:** Action verb must reflect real dispatch target to avoid surprises.
- **Study notes:** Broad matching scope (local + network + internet).

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_placesrunner.po`
- **Purpose:** Runner for file-manager “Places”.
- **Important symbols/config:** Trigger keyword `places`, list and match descriptions.
- **Dependencies/integration:** `placesrunner.cpp`; KIO places model.
- **Risks:** Minimal.
- **Study notes:** Very compact functional runner.

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_recentdocuments.po`
- **Purpose:** Runner for recently used documents.
- **Important symbols/config:** Query description and “Open Containing Folder”.
- **Dependencies/integration:** `recentdocuments.cpp`; recent-documents provider.
- **Risks:** Old revision may miss newer privacy/clear-history semantics.
- **Study notes:** Small and straightforward.

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_services.po`
- **Purpose:** Application/service runner localization.
- **Important symbols/config:** Search description and jump-list result formatting `%1 - %2`.
- **Dependencies/integration:** `servicerunner.cpp`; desktop files/services metadata.
- **Risks:** Format placeholder correctness is important for action/application disambiguation.
- **Study notes:** PO revision old versus POT; check for missing modern strings.

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_sessions.po`
- **Purpose:** Session-control runner localization (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** Keyword aliases lists (semicolon-separated), command labels.
- **Dependencies/integration:** `sessionrunner.cpp`; invokes session management actions.
- **Risks:** Keyword translation directly affects discoverability and accidental triggering.
- **Study notes:** Recently revised; good source for Catalan command synonyms.

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_shell.po`
- **Purpose:** Shell-command runner strings.
- **Important symbols/config:** “Run in Terminal Window”, query description, “Run %1”.
- **Dependencies/integration:** `shellrunner.cpp`; command execution and terminal launcher.
- **Risks:** Ambiguous command labels could mask execution context (terminal vs direct).
- **Study notes:** Core runner for power users; concise wording preferred.

## `sources/desktop/plasma-workspace/po/ca/plasma_runner_webshortcuts.po`
- **Purpose:** Web shortcut runner localization.
- **Important symbols/config:** Search templates (`Search %1 for %2`), DuckDuckGo bang syntax help, private/incognito actions.
- **Dependencies/integration:** `webshortcutrunner.cpp`; browser + web shortcuts providers.
- **Risks:** Private/incognito wording should match actual browser mode used.
- **Study notes:** Includes both generic provider text and DDG-specific feature hint.

## `sources/desktop/plasma-workspace/po/ca/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin localization.
- **Important symbols/config:** Background color label and chooser title.
- **Dependencies/integration:** `contents/ui/config.qml`.
- **Risks:** Minimal.
- **Study notes:** Tiny legacy-stable plugin PO.

## `sources/desktop/plasma-workspace/po/ca/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Image/slideshow wallpaper plugin + CLI tool localization.
- **Important symbols/config:** Fill/positioning modes, dynamic wallpaper switching policy, slideshow ordering/interval/folders, file actions, `plasma-apply-wallpaperimage` CLI diagnostics.
- **Dependencies/integration:** `imagepackage`/`slideshowpackage` QML, `plugin/imagebackend.cpp`, file-item action plugin, CLI helper binary.
- **Risks:** Large feature set; translation drift likely; CLI error clarity crucial for scripting users.
- **Study notes:** Richest wallpaper PO; includes both GUI and command-line workflows.

## `sources/desktop/plasma-workspace/po/ca/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (desktop view, panel/shell actions, OSD, startup errors).
- **Important symbols/config:** Edit mode toggles, preview-banner controls, shell CLI flags, OSD states (audio/wifi/bluetooth/touchpad/power profile), panel warnings.
- **Dependencies/integration:** `desktopview.cpp`, `main.cpp`, `osd.cpp`, `shellcorona.cpp`, `panelview.cpp`.
- **Risks:** High-impact strings across core shell UX; version banner and critical failure text must be accurate.
- **Study notes:** Shows many runtime/system state notifications; central reference file.

## `sources/desktop/plasma-workspace/po/ca/plasmashellprivateplugin.po`
- **Purpose:** Internal Plasma shell plugin localization for shared components (calendar, widget explorer, timezone selector, session private settings).
- **Important symbols/config:** Widget categories/filters, compatibility warnings, calendar navigation labels, timezone selector labels, `kscreenlockersettings.kcfg` entries.
- **Dependencies/integration:** Multiple modules (`calendar/*`, `shellprivate/*`, `sessionsprivate/*`, QML selector components).
- **Risks:** Broad integration surface; category/compatibility text errors degrade widget management UX.
- **Study notes:** Key “infrastructure” PO spanning many private shell helper modules.

## `sources/desktop/plasma-workspace/po/ca/plasmawindowed.po`
- **Purpose:** Plasma Windowed mode localization (run plasmoids as standalone windows).
- **Important symbols/config:** CLI options (QML debugger, keep-alive in tray, shell plugin, applet args), close action text.
- **Dependencies/integration:** `main.cpp`, `plasmawindowedcorona.cpp`, `plasmawindowedview.cpp`.
- **Risks:** CLI/help mismatch affects developer/power-user tooling.
- **Study notes:** Small but useful for standalone plasmoid testing workflows.

## `sources/desktop/plasma-workspace/po/ca/session-shortcuts-kded.po`
- **Purpose:** KDED module shortcut/action labels for session management.
- **Important symbols/config:** Actions for logout screen, logout/shutdown/reboot (with/without confirmation).
- **Dependencies/integration:** `main.cpp`; registers global/session shortcuts.
- **Risks:** Wrong labels can cause unsafe shortcut invocation confusion.
- **Study notes:** Clear mapping between shortcut action IDs and user-facing names.

## `sources/desktop/plasma-workspace/po/ca/soliduiserver.po`
- **Purpose:** Solid UI server password prompt localization for protected devices/resources.
- **Important symbols/config:** Single prompt template with `%1` resource name.
- **Dependencies/integration:** `soliduiserver.cpp`; storage/device authentication flows.
- **Risks:** Security-sensitive prompt clarity; placeholder integrity mandatory.
- **Study notes:** Minimal file, high trust relevance despite tiny scope.

