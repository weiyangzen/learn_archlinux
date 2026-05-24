# Research: sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012741-a73120b5242d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ca@valencia/klipper.po`
- **Purpose:** Valencian localization for Klipper (clipboard manager): history, action-menu automation, QR/barcode view, edit flow, and shortcuts UI.
- **Important symbols/config:** `klipper.kcfg` keys surfaced in strings (`KeepClipboardContents`, `SyncClipboards`, `IgnoreSelection`, `IgnoreImages`, `URLGrabberEnabled`, `MaxClipItems`, action-related toggles).
- **Dependencies/integration role:** Bridges C++ (`configdialog.cpp`, `historymodel.cpp`, `klipper.cpp`) and QML (`ClipboardMenu.qml`, `BarcodePage.qml`, etc.), including regex/action command tooling (`editactiondialog.cpp`, `editcommanddialog.cpp`).
- **Risks/study notes:** Very broad UX/security surface (command execution from clipboard patterns). Check translation drift for new POT entries vs older `PO-Revision-Date`; verify wording consistency around “selection vs clipboard”.

### `sources/desktop/plasma-workspace/po/ca@valencia/krdb.po`
- **Purpose:** Minimal localization for `krdb` output header text when Plasma generates resource/config artifacts.
- **Important symbols/config:** Single formatted multi-line header in `krdb.cpp:262`.
- **Dependencies/integration role:** Small but visible in generated files/logs; mostly plumbing-level i18n.
- **Risks/study notes:** `PO-Revision-Date` is old vs POT date; low functional risk, but stale translation maintenance signal.

### `sources/desktop/plasma-workspace/po/ca@valencia/krunner.po`
- **Purpose:** Localization of KRunner app shell (CLI flags + QML launcher UI).
- **Important symbols/config:** CLI options in `main.cpp` (`-c`, background, replace instance, plugin filter/list); UI controls in `RunCommand.qml` (configure, pin/keep open, recent queries).
- **Dependencies/integration role:** Connects command-line entrypoint, plugin selection, and QML search interface.
- **Risks/study notes:** Old `PO-Revision-Date` vs newer POT suggests untranslated/new strings risk; confirm plugin terminology consistency.

### `sources/desktop/plasma-workspace/po/ca@valencia/ksecretprompter.po`
- **Purpose:** Localization for wallet password prompt service (unlock/create wallet dialogs).
- **Important symbols/config:** Window titles/labels in `ksecretprompter.cpp`; app metadata and replace-instance option in `main.cpp`.
- **Dependencies/integration role:** Ties into secret-storage/wallet flow and authentication prompting UX.
- **Risks/study notes:** Security-sensitive phrasing; ensure clarity to avoid user confusion during auth prompts.

### `sources/desktop/plasma-workspace/po/ca@valencia/ksmserver.po`
- **Purpose:** Session manager localization (logout/status/errors/startup checks/resource exhaustion notices).
- **Important symbols/config:** Startup permission checks in `main.cpp`; session-resource exhaustion and broken app restore notifications in `server.cpp`.
- **Dependencies/integration role:** XSMP/session lifecycle, lock-screen support flags, remote connection mode.
- **Risks/study notes:** Critical system-state messaging; mistranslation could hide severity of startup/resource failures.

### `sources/desktop/plasma-workspace/po/ca@valencia/libkicker.po`
- **Purpose:** Localization for app launcher/menu models and actions (favorites, recent usage, system actions).
- **Important symbols/config:** Action menus (`Open with`, pin/add actions), model section labels (`Favorites`, `Recent Files`, `Power / Session`).
- **Dependencies/integration role:** Backs Kickoff/Kicker-style launchers and integrates with KRunner trigger, task manager, software center actions.
- **Risks/study notes:** Behavior-affecting strings around hide/unhide and “forget” actions should remain unambiguous.

### `sources/desktop/plasma-workspace/po/ca@valencia/libkmpris.po`
- **Purpose:** Localization for MPRIS global media control shortcuts.
- **Important symbols/config:** Shortcut names for play/pause/next/previous/seek/volume in `kded/mprisservice.cpp`.
- **Dependencies/integration role:** KDED media service + global shortcuts + MPRIS-capable players.
- **Risks/study notes:** Directional wording for seek forward/backward should be double-checked (easy to invert semantically).

### `sources/desktop/plasma-workspace/po/ca@valencia/libkworkspace.po`
- **Purpose:** Session/display manager string localization for user/session listings.
- **Important symbols/config:** `kdisplaymanager.cpp` formats TTY/X login state and session labels.
- **Dependencies/integration role:** Used by session/user switching UIs.
- **Risks/study notes:** Small file but high visibility in multi-user/session contexts.

### `sources/desktop/plasma-workspace/po/ca@valencia/libnotificationmanager.po`
- **Purpose:** Core notification/job-progress localization (jobs, unread summary, DND recap).
- **Important symbols/config:** Pluralized copy metrics in `job_p.cpp`; unread notification summaries in `notifications.cpp`.
- **Dependencies/integration role:** Shared notification backend consumed by notification plasmoid/system tray.
- **Risks/study notes:** Plural/format precision is critical for progress readability.

### `sources/desktop/plasma-workspace/po/ca@valencia/oom_notifier.po`
- **Purpose:** Localization for low-memory kill notifications.
- **Important symbols/config:** Titles/body text in `module.cpp`; “Restart Application” action.
- **Dependencies/integration role:** Communicates kernel OOM kills to end users via notification stack.
- **Risks/study notes:** High-importance incident messaging; wording must clearly distinguish app vs background service termination.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity bar applet localization.
- **Important symbols/config:** Switch action labels and context menu entries (`Show Activity Manager`, configure activities).
- **Dependencies/integration role:** Integrates with Plasma Activities service/UI.
- **Risks/study notes:** Small surface; ensure accelerator markers and activity terminology consistency.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization.
- **Important symbols/config:** Appearance config (`Show seconds hand`, `Show time zone`) and tooltip with current time/date.
- **Dependencies/integration role:** QML config/main display pipeline.
- **Risks/study notes:** Low risk; watch date/time formatting consistency with locale expectations.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Appmenu applet localization (global menu search/display behavior).
- **Important symbols/config:** Search strings, single-button mode, full menu mode, cross-screen behavior options.
- **Dependencies/integration role:** Appmenu model + QML config/delegate.
- **Risks/study notes:** UI discoverability depends on concise option text.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet localization (compact icon behavior + week settings).
- **Important symbols/config:** Calendar version selector, week numbers, compact icon mode.
- **Dependencies/integration role:** QML config screen for calendar plasmoid.
- **Risks/study notes:** Very old revision date indicates probable stale coverage for newer features.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera usage indicator applet localization.
- **Important symbols/config:** Status states (`Active`, `Idle`, `Error`, etc.), tooltip pluralization for camera count.
- **Dependencies/integration role:** Privacy indicator in system tray context.
- **Risks/study notes:** Privacy-sensitive state wording; ensure state names are unmistakable.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Clipboard applet localization (contents view and quick actions).
- **Important symbols/config:** `Clipboard is empty`, `Clear History`, `Configure Clipboard…`.
- **Dependencies/integration role:** Frontend shell around Klipper backend.
- **Risks/study notes:** Old translation revision vs newer POT may miss newer UI strings.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Device notifier applet localization for mount/eject/remove/check/repair flows.
- **Important symbols/config:** Action labels (`Mount and Open`, `Safely remove`), rich error states in `messageinfo.cpp`, device list views in QML.
- **Dependencies/integration role:** Integrates with storage stack/policy auth and file manager actions.
- **Risks/study notes:** High-risk UX: authorization and unmount-blocked messages must be precise to prevent data loss.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Comprehensive digital clock/calendar/timezone localization.
- **Important symbols/config:** Appearance/calendar/timezone options, custom date format docs link, timezone switching, clipboard time conversions.
- **Dependencies/integration role:** QML UI + plugin C++ (`timezonemodel`, `clipboardmenu`) + regional settings hooks.
- **Risks/study notes:** Large i18n surface with many plurals and format placeholders; test edge states (missing timezone warnings, offsets).

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget localization (file-backed desktop icon plasmoid behavior).
- **Important symbols/config:** Error strings for widget folder/file creation, context actions (`Open Containing Folder`, `Properties`).
- **Dependencies/integration role:** Ties icon applet to filesystem and desktop file handling.
- **Risks/study notes:** Mostly operational/error messaging; older revision implies possible missing strings.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/logout applet localization.
- **Important symbols/config:** Action catalog in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate).
- **Dependencies/integration role:** Session/power control shortcuts surfaced as widget actions.
- **Risks/study notes:** Critical action labels; avoid ambiguity between “log out” and “shut down”.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard/input method manager applet localization.
- **Important symbols/config:** Status text (unavailable/disabled/visible) and behavior modes (show on non-mouse/all input).
- **Dependencies/integration role:** Bridges tray controls with virtual keyboard system settings.
- **Risks/study notes:** Small but accessibility-impacting; ensure status wording matches actual state machine.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller plasmoid localization (transport, repeat/shuffle, player selection, tooltip controls).
- **Important symbols/config:** Playback rate UI, action buttons (`Previous`, `Play/Pause`, `Next`, `Stop`, `Quit`), auto-player selection.
- **Dependencies/integration role:** Frontend over MPRIS session data.
- **Risks/study notes:** Dynamic tooltip text with artist/app placeholders should be validated for grammar/order.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Notification center plasmoid localization: actions, job cards, DND controls, history management.
- **Important symbols/config:** Time-relative labels, job progress/plurals, quick reply, DND presets and status reasons.
- **Dependencies/integration role:** UI layer over `libnotificationmanager`, file action menus, global shortcuts.
- **Risks/study notes:** Very high string complexity; pluralization and short-label constraints matter for compact UI.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System monitor widget localization.
- **Important symbols/config:** Appearance/details pages and “Open System Monitor…” action.
- **Dependencies/integration role:** Applet UI that links to full System Monitor app.
- **Risks/study notes:** Limited scope; old revision suggests likely stale vs latest widget capabilities.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray plasmoid localization (entry visibility policy, icon sizing/spacing/direction, safety warnings).
- **Important symbols/config:** Per-item visibility modes, risk acknowledgements for disabling tray icons/core widgets, panel icon scaling.
- **Dependencies/integration role:** Central tray shell controlling many embedded applets/status notifiers.
- **Risks/study notes:** Warning strings are policy-critical; mistranslation could cause users to disable core UX unintentionally.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_containmentactions_applauncher.po`
- **Purpose:** Containment action plugin localization for app launcher behavior.
- **Important symbols/config:** `config.ui` option “Show applications by name”; plugin config title.
- **Dependencies/integration role:** Right-click/containment action plugin settings.
- **Risks/study notes:** Small legacy plugin; older revision likely stale but low impact.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_containmentactions_contextmenu.po`
- **Purpose:** Context menu containment-action localization.
- **Important symbols/config:** Actions like Show KRunner, Open Terminal, Lock Screen, Logout Screen, Display Configuration; configurable separators/other actions.
- **Dependencies/integration role:** Desktop/panel context menu composition.
- **Risks/study notes:** Ordering/wording affects discoverability of core system actions.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_containmentactions_switchwindow.po`
- **Purpose:** Window-switch containment action localization.
- **Important symbols/config:** Config radio options (all windows, per-desktop submenu, current desktop only), “All Desktops”.
- **Dependencies/integration role:** Plugin for window listing from containment triggers.
- **Risks/study notes:** Very old revision; verify compatibility with modern virtual desktop terminology.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_interactiveconsole.po`
- **Purpose:** Interactive scripting console localization (Plasma/KWin modes).
- **Important symbols/config:** Execute/load/save/use templates/output/runtime strings.
- **Dependencies/integration role:** Developer tooling for desktop shell scripting.
- **Risks/study notes:** Error/load/save messages should remain precise for debugging workflows.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Look-and-feel package localization, especially logout/splash screen text.
- **Important symbols/config:** Timed shutdown/restart/logout with update-install variants; multi-user warning; firmware/boot-entry notices.
- **Dependencies/integration role:** Shared QML UX in logout/splash sequences.
- **Risks/study notes:** High-stakes power/session prompts; countdown and consequence wording must be exact.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_appstream.po`
- **Purpose:** KRunner AppStream runner localization (discover non-installed software).
- **Important symbols/config:** Query description and action `Get %1…`.
- **Dependencies/integration role:** Connects KRunner search to software metadata/catalog.
- **Risks/study notes:** Old revision date; verify runner hints still match current behavior.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_baloosearch.po`
- **Purpose:** KRunner file search runner localization.
- **Important symbols/config:** Category labels (`Audio`, `Images`, `Documents`, etc.), `Open Containing Folder`.
- **Dependencies/integration role:** Baloo index-backed search results inside KRunner.
- **Risks/study notes:** Category naming consistency matters for filtering and user trust.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_bookmarksrunner.po`
- **Purpose:** Bookmarks runner localization for browser bookmarks lookup/listing.
- **Important symbols/config:** Trigger keyword `bookmarks`; list/query descriptions.
- **Dependencies/integration role:** Integrates browser/konqueror bookmark sources with KRunner.
- **Risks/study notes:** Very old translation; confirm trigger keywords remain intended for locale users.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_calculatorrunner.po`
- **Purpose:** Calculator runner localization.
- **Important symbols/config:** Math expression description, “Copy to Clipboard”, “Approximation”, function hint.
- **Dependencies/integration role:** KRunner math parsing/evaluation workflow.
- **Risks/study notes:** Mathematical symbol wording should stay exact; copy action is common path.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_kill.po`
- **Purpose:** Process termination runner localization.
- **Important symbols/config:** `SIGTERM`/`SIGKILL` actions, trigger word config (`kill`), sorting options in config UI.
- **Dependencies/integration role:** KRunner + process enumeration + kill actions.
- **Risks/study notes:** Destructive capability; trigger-word and action labels must clearly signal severity.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_locations.po`
- **Purpose:** Location runner localization (files, paths, URLs, email targets).
- **Important symbols/config:** Open/launch/go/send-email action strings.
- **Dependencies/integration role:** URI/path parsing and dispatch through KRunner.
- **Risks/study notes:** Small but broad protocol scope; keep verb choices clear per action type.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_placesrunner.po`
- **Purpose:** Places runner localization for file manager locations.
- **Important symbols/config:** Trigger `places` and query/list descriptions.
- **Dependencies/integration role:** Pulls Places model into KRunner.
- **Risks/study notes:** Old translation; check keyword discoverability.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_recentdocuments.po`
- **Purpose:** Recent documents runner localization.
- **Important symbols/config:** Query description and `Open Containing Folder`.
- **Dependencies/integration role:** Hooks into recent-documents data source for KRunner.
- **Risks/study notes:** Privacy-sensitive feature; wording should not imply persistence beyond actual scope.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_services.po`
- **Purpose:** Services/app-launch runner localization.
- **Important symbols/config:** App/action match description; jump-list formatting `%1 - %2`.
- **Dependencies/integration role:** Desktop services metadata to KRunner results.
- **Risks/study notes:** Old translation revision; ensure concise wording for fast scan in result lists.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_sessions.po`
- **Purpose:** Session-command runner localization (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** Locale keywords lists (semicolon-separated triggers) and command labels.
- **Dependencies/integration role:** Maps natural-language triggers to session management actions in KRunner.
- **Risks/study notes:** Trigger keyword quality directly affects command recognition; high functional impact.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_shell.po`
- **Purpose:** Shell command runner localization.
- **Important symbols/config:** “Run in Terminal Window”, query syntax description, `Run %1`.
- **Dependencies/integration role:** KRunner shell-command execution path.
- **Risks/study notes:** Security/intent clarity is important since actions execute commands.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_runner_webshortcuts.po`
- **Purpose:** Web shortcuts runner localization.
- **Important symbols/config:** Search action templates, private/incognito variants, DuckDuckGo bang hint.
- **Dependencies/integration role:** KRunner to browser/web shortcut engines.
- **Risks/study notes:** Old revision; verify modern browser terminology consistency.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Solid-color wallpaper plugin localization.
- **Important symbols/config:** Color selector labels.
- **Dependencies/integration role:** Wallpaper config UI component.
- **Risks/study notes:** Minimal scope; legacy revision date.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Image/slideshow wallpaper plugin + CLI helper localization.
- **Important symbols/config:** Positioning modes, dynamic light/dark/day-night switching, slideshow ordering/timing, add/get/select actions, CLI error/success for `plasma-apply-wallpaperimage`.
- **Dependencies/integration role:** QML config, image backend plugin, file-item action plugin, DBus/config interactions (`kscreenlockerrc` mention).
- **Risks/study notes:** Large feature surface with many stateful options; validate placeholders and error messages carefully.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasmashell.po`
- **Purpose:** Core Plasma shell localization (startup, OSD, desktop/panel actions, crash/fallback notices).
- **Important symbols/config:** CLI flags in `main.cpp`; preview banner controls; OSD states (audio/network/power/touchpad); panel config visibility actions.
- **Dependencies/integration role:** Primary shell UX across desktop view, shell corona, panel view, renderer notifier.
- **Risks/study notes:** Central high-impact file; includes legacy version-label strings (6.0 pre-release labels) that may age quickly.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell support plugin (calendar helpers, widget explorer, session models, timezone selector, compatibility warnings).
- **Important symbols/config:** Widget category taxonomy, compatibility error messages by Plasma version, lock settings labels in `kscreenlockersettings.kcfg`.
- **Dependencies/integration role:** Shared internal QML/C++ utilities used by multiple shell surfaces.
- **Risks/study notes:** Broad internal dependency fan-out; terminology consistency across categories/filters is important.

### `sources/desktop/plasma-workspace/po/ca@valencia/plasmawindowed.po`
- **Purpose:** Localization for `plasmawindowed` host app.
- **Important symbols/config:** CLI options (debugger, keep-alive in notification area, shell plugin, applet args), window close label.
- **Dependencies/integration role:** Runs plasmoids as standalone windows.
- **Risks/study notes:** Old translation revision vs newer POT may miss current CLI behavior texts.

### `sources/desktop/plasma-workspace/po/ca@valencia/session-shortcuts-kded.po`
- **Purpose:** KDED session shortcut action localization.
- **Important symbols/config:** Named actions for logout/shutdown/reboot with and without confirmation.
- **Dependencies/integration role:** Global session management shortcuts exposed through daemon.
- **Risks/study notes:** Confirmation/no-confirmation distinction must remain explicit.

### `sources/desktop/plasma-workspace/po/ca@valencia/soliduiserver.po`
- **Purpose:** Localization for Solid UI password prompt when accessing protected devices.
- **Important symbols/config:** Single prompt template in `soliduiserver.cpp`.
- **Dependencies/integration role:** Device access/authentication UI bridge in hardware stack.
- **Risks/study notes:** Security prompt clarity is critical; legacy translation age suggests review opportunity.

