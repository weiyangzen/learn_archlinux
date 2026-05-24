# Research: sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012774-55b5a045d1c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/eo/libkicker.po`
- **Purpose:** Esperanto catalog for `libkicker` (application launcher/start menu model/actions).
- **Important symbols/config:** Strings from `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`; includes favorites, recent files/places/apps, power/session actions.
- **Dependencies/integration:** Consumed by KDE i18n at runtime for Kicker/Kickoff UI and model labels.
- **Risks:** Multiple `#, fuzzy` entries and at least one empty translation (`Places`) can cause fallback-to-English or misleading wording.
- **Study notes:** Review recent additions around “Recent Places/Often Used Places” and “Forget Folder/Forget All Folders” consistency.

### `sources/desktop/plasma-workspace/po/eo/libkmpris.po`
- **Purpose:** Esperanto localization for `libkmpris` media control shortcuts.
- **Important symbols/config:** Shortcut titles in `kded/mprisservice.cpp` (play/pause, next/previous, seek ±5s/±30s, stop, volume).
- **Dependencies/integration:** Used by MPRIS KDED service and global shortcut UI/category naming.
- **Risks:** New seek-related strings are `fuzzy`; shortcut text quality affects discoverability/usability.
- **Study notes:** Verify imperative phrasing consistency across all shortcut labels.

### `sources/desktop/plasma-workspace/po/eo/libkworkspace.po`
- **Purpose:** Esperanto strings for workspace/session display manager descriptions.
- **Important symbols/config:** `kdisplaymanager.cpp` session/location labels (`TTY login`, `Unused`, remote X login, `%1 (%2)` formatting).
- **Dependencies/integration:** Used in session/login management views where active sessions are listed.
- **Risks:** Very old PO revision date vs newer POT suggests potential staleness despite low string count.
- **Study notes:** Validate `%1/%2` placeholders and session terminology clarity.

### `sources/desktop/plasma-workspace/po/eo/libnotificationmanager.po`
- **Purpose:** Esperanto translation for core notification/job text generation.
- **Important symbols/config:** `job_p.cpp` pluralized copy/move progress templates; `notifications.cpp` unread/DND summary strings.
- **Dependencies/integration:** Shared backend library feeding notifications applet and job progress UI.
- **Risks:** Fuzzy plural-related updates (“Unread Notification”, DND message variants, “Show Notifications”) can break grammatical number agreement.
- **Study notes:** Re-check plural forms for Esperanto (`nplurals=2; plural=n != 1`) across all `%1` counts.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Esperanto UI for Activity Bar applet.
- **Important symbols/config:** `qml/main.qml` strings for activity switching and activity manager/config actions.
- **Dependencies/integration:** Loaded by Plasma applet package `org.kde.plasma.activitybar`.
- **Risks:** Low; tiny catalog, mostly action labels.
- **Study notes:** Confirm accelerator marker in `&Configure Activities…` works naturally in Esperanto.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Esperanto strings for analog clock applet config and tooltip.
- **Important symbols/config:** Appearance/general config options and tooltip sentence with `%1` time `%2` date.
- **Dependencies/integration:** QML config pages and runtime tooltip rendering.
- **Risks:** Typo in translation (`etas` in date tooltip) and possible wording mismatch for “seconds hand.”
- **Study notes:** Prioritize tooltip grammar because it is user-visible on frequent hover.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Esperanto localization for global app menu applet.
- **Important symbols/config:** Search labels, appearance options, single-button/full-menu toggles, multi-screen menu visibility.
- **Dependencies/integration:** Appmenu model (`appmenumodel.cpp`) + QML config and menu delegate.
- **Risks:** One untranslated string (`Show menus for apps on different screens`) leaves mixed-language UI.
- **Study notes:** Ensure “Appearance” term consistency across applets (`Aspekto` vs `Apero` variations elsewhere).

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Esperanto config strings for compact calendar applet.
- **Important symbols/config:** Calendar version, week numbers, compact icon content (day/week).
- **Dependencies/integration:** Calendar applet configuration pages.
- **Risks:** Low; straightforward options, no fuzzy markers shown.
- **Study notes:** Check consistency with digital clock calendar options to avoid duplicate but differing terms.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Esperanto strings for camera-usage indicator applet.
- **Important symbols/config:** Device status states (Active/Idle/Error/etc.), plural tooltip for cameras in use.
- **Dependencies/integration:** Uses PipeWire/camera state surfaced via QML indicator.
- **Risks:** State labels are security-sensitive UX; mistranslation could hide urgency.
- **Study notes:** Confirm `%1` plural form and status word distinction (“Idle” vs “Unknown”).

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Esperanto strings for clipboard applet.
- **Important symbols/config:** Main view labels (contents empty, clear history, configure); many obsolete `#~` legacy entries.
- **Dependencies/integration:** Clipboard plasmoid UI.
- **Risks:** Active catalog small, but historical removed features (QR code) indicate potential upstream churn.
- **Study notes:** Ignore obsolete entries for runtime, but useful for migration/history analysis.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Esperanto localization for removable-device notifier applet/actions.
- **Important symbols/config:** Mount/eject/remove/repair/check flows; device status/errors; QML state text (checking/repairing/accessing/removing).
- **Dependencies/integration:** Tied to Solid/UDisks actions, policy/auth error reporting, device popup UI.
- **Risks:** Several fuzzy/untranslated critical messages (`Check for Errors`, `Unknown error type`) and some apparent typos in existing translations.
- **Study notes:** High-priority review area because these messages drive safe-removal and error-recovery behavior.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Esperanto localization for digital clock applet and calendar popup.
- **Important symbols/config:** Extensive config options (time/date format, timezone behavior, regional settings, add-ons, tooltip/help text).
- **Dependencies/integration:** QML UI + plugin helpers (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Risks:** Multiple untranslated/fuzzy new strings (time-offset phrases, tips, add-ons headings) can produce mixed-language UX.
- **Study notes:** Validate placeholder-heavy strings and long explanatory tooltips first.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Esperanto strings for icon widget/applet operations.
- **Important symbols/config:** Error messages for folder/file setup, properties, open containing folder.
- **Dependencies/integration:** `iconapplet.cpp` and QML main view.
- **Risks:** Minor spelling issue (“Proprecoj for %1” mix language).
- **Study notes:** Ensure file-operation failure strings remain clear for troubleshooting.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Esperanto UI for lock/logout applet actions.
- **Important symbols/config:** Action names/descriptions from `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate).
- **Dependencies/integration:** Plasmoid shown in panels/menu; session management backend.
- **Risks:** Untranslated/fuzzy labels (`Unavailable`, “Switch user…”, “Shut down”, “Log out”) and terminology inconsistency (restart/reboot).
- **Study notes:** Harmonize wording with `session-shortcuts-kded.po` and `plasmashell.po`.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Esperanto strings for virtual keyboard/input-method control applet.
- **Important symbols/config:** Configure action, unavailable/disabled/visible states, show-policy toggles.
- **Dependencies/integration:** QML applet interacting with virtual keyboard subsystem.
- **Risks:** New policy strings are fuzzy; behavior text must be precise for touch/non-mouse scenarios.
- **Study notes:** Keep “Virtual Keyboard:” prefix style consistent across state labels.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Esperanto localization for media controller applet.
- **Important symbols/config:** Transport controls, playback rate, shuffle/repeat, tooltip interaction hints, player selection.
- **Dependencies/integration:** Integrates with MPRIS players and panel controls.
- **Risks:** Untranslated action (`Choose player automatically`) and nuanced tooltip instructions requiring accurate verbs.
- **Study notes:** Verify consistency with `libkmpris.po` terms for shared media concepts.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Esperanto strings for notifications applet frontend.
- **Important symbols/config:** Action buttons, relative time labels, job details/progress/speed, DND controls, notification counts/history actions.
- **Dependencies/integration:** Works with `libnotificationmanager` backend and global shortcuts.
- **Risks:** Several fuzzy/untranslated strings (speed labels, active notifications, clear-history shortcut, fullscreen focus status) may degrade UX precision.
- **Study notes:** Cross-check placeholder renumbering updates (`%3 of %2`) for correctness.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Esperanto localization for system monitor applet wrapper/config.
- **Important symbols/config:** Appearance/details tabs, sensor summary format `%1: %2`, open full system monitor action.
- **Dependencies/integration:** Plasmoid front-end for system monitoring stack.
- **Risks:** Low; small catalog and mostly stable labels.
- **Study notes:** Confirm `%1 Details` remains natural across translated sensor names.

### `sources/desktop/plasma-workspace/po/eo/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Esperanto strings for system tray applet and configuration UI.
- **Important symbols/config:** Entry visibility modes, icon sizing/spacing/direction, risk warnings for disabling tray items, expanded popup text.
- **Dependencies/integration:** Core panel tray container for status notifier items and embedded applets.
- **Risks:** Many new strings untranslated/fuzzy, including safety warnings and visibility options; could confuse critical configuration.
- **Study notes:** Prioritize translating long caution texts and accessibility description (`Grid with %1 items…`).

### `sources/desktop/plasma-workspace/po/eo/plasma_containmentactions_applauncher.po`
- **Purpose:** Esperanto strings for desktop containment action plugin (app launcher action).
- **Important symbols/config:** `config.ui` option “Show applications by name”; plugin configure title.
- **Dependencies/integration:** Mouse/containment action plugin system.
- **Risks:** Low.
- **Study notes:** Terminology should align with launcher wording in `libkicker.po`.

### `sources/desktop/plasma-workspace/po/eo/plasma_containmentactions_contextmenu.po`
- **Purpose:** Esperanto localization for containment context menu actions.
- **Important symbols/config:** KRunner, terminal, lock/logout, display configuration, separators/wallpaper actions.
- **Dependencies/integration:** Desktop right-click menu plugin.
- **Risks:** Minor terminology drift (“[Spaco]” for separator may be semantically off).
- **Study notes:** Ensure menu meta-items read naturally and distinguish real commands vs placeholders.

### `sources/desktop/plasma-workspace/po/eo/plasma_containmentactions_switchwindow.po`
- **Purpose:** Esperanto strings for window-switch containment action plugin.
- **Important symbols/config:** Config modes for listing windows across desktops; plugin configure title; “All Desktops”.
- **Dependencies/integration:** Desktop action for quick window switching.
- **Risks:** Small typo risk (`labrotablo` typo in one string).
- **Study notes:** Verify desktop/window terminology consistency with KWin/plasma norms.

### `sources/desktop/plasma-workspace/po/eo/plasma_interactiveconsole.po`
- **Purpose:** Esperanto localization for Plasma interactive scripting console.
- **Important symbols/config:** Execute mode toggles (Plasma/KWin), templates, load/use, open/save scripts, output/runtime.
- **Dependencies/integration:** Developer/debug tool for shell scripting execution.
- **Risks:** Medium for technical users; mistranslations of script actions can mislead.
- **Study notes:** Keep terminology aligned with developer docs (“Execute”, “Runtime”, “Output”).

### `sources/desktop/plasma-workspace/po/eo/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Esperanto strings for logout/restart/shutdown UX in default Look-and-Feel package.
- **Important symbols/config:** Countdown/plural forms, update+reboot/shutdown actions, warnings about other logged-in users, firmware/bootloader notices.
- **Dependencies/integration:** Rendered in logout/splash QML.
- **Risks:** Fuzzy strings around UEFI/boot-entry phrasing; these are high-stakes system actions.
- **Study notes:** Re-verify pluralization and imperative button labels for clarity under time pressure.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_appstream.po`
- **Purpose:** Esperanto strings for AppStream KRunner plugin.
- **Important symbols/config:** Runner description (“non-installed components”), action `Get %1…`.
- **Dependencies/integration:** KRunner search provider integrating software discovery center.
- **Risks:** Low; tiny catalog.
- **Study notes:** Confirm phrasing of `:q:` placeholder explanations.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_baloosearch.po`
- **Purpose:** Esperanto localization for Baloo file-search runner.
- **Important symbols/config:** Runner name “File Search”, category labels (Audio/Images/Videos/Documents/etc.), “Open Containing Folder”.
- **Dependencies/integration:** KRunner + Baloo indexing/search backend.
- **Risks:** Untranslated runner title; category wording impacts search filters perception.
- **Study notes:** Keep category nouns plural and consistent with file manager taxonomy.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_bookmarksrunner.po`
- **Purpose:** Esperanto strings for bookmarks runner.
- **Important symbols/config:** Runner help text and `bookmarks` keyword/list action.
- **Dependencies/integration:** KRunner plugin reading browser/konqueror bookmarks.
- **Risks:** Low.
- **Study notes:** Keyword translations affect discoverability; verify expected trigger terms.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_calculatorrunner.po`
- **Purpose:** Esperanto localization for calculator runner.
- **Important symbols/config:** Copy-result action, syntax help text, approximation label.
- **Dependencies/integration:** KRunner expression evaluator.
- **Risks:** Low functional risk; wording should remain mathematically precise.
- **Study notes:** Ensure symbol list and examples are clear for novice users.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_kill.po`
- **Purpose:** Esperanto strings for process-kill runner and config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word, sorting options, process ID display.
- **Dependencies/integration:** KRunner process management plugin.
- **Risks:** High-impact action; translation ambiguity could cause accidental termination.
- **Study notes:** Review terms for “terminate/kill” consistency and confirm warning tooltip meaning.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_locations.po`
- **Purpose:** Esperanto localization for location/path runner.
- **Important symbols/config:** Help text, actions (open/launch/go/send email).
- **Dependencies/integration:** KRunner matching local paths, network locations, URLs.
- **Risks:** Existing translation contains grammatical issues/formatting artifact (`\t`-like insertion).
- **Study notes:** Clean up readability in the main runner description first.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_placesrunner.po`
- **Purpose:** Esperanto strings for file-manager places runner.
- **Important symbols/config:** `places` trigger/listing/help text.
- **Dependencies/integration:** KRunner plugin over KDE Places model.
- **Risks:** Very old revision date may hide stale terminology.
- **Study notes:** Confirm trigger keyword still expected in current KRunner UX.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_recentdocuments.po`
- **Purpose:** Esperanto localization for recent documents runner.
- **Important symbols/config:** Search description and “Open Containing Folder” action.
- **Dependencies/integration:** KRunner + recent-documents source.
- **Risks:** Low; simple catalog.
- **Study notes:** Align “recent” vocabulary with `libkicker`/notifications usage.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_services.po`
- **Purpose:** Esperanto strings for application/service runner.
- **Important symbols/config:** Jump-list result format `%1 - %2`; runner description for name/description matching.
- **Dependencies/integration:** KRunner app launcher backend.
- **Risks:** Low; placeholder ordering must remain intact.
- **Study notes:** Ensure `%1/%2` action-app order is preserved in translation.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_sessions.po`
- **Purpose:** Esperanto localization for session-control runner.
- **Important symbols/config:** Keyword triggers for logout/shutdown/restart/lock/save/switch; command labels.
- **Dependencies/integration:** KRunner session management actions.
- **Risks:** Fuzzy change in shutdown keywords (`poweroff`) may reduce trigger coverage if not validated.
- **Study notes:** Verify semicolon-separated keyword format and no whitespace issues.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_shell.po`
- **Purpose:** Esperanto strings for shell-command runner.
- **Important symbols/config:** “Run in Terminal Window”, matching description, “Run %1”.
- **Dependencies/integration:** KRunner command execution provider.
- **Risks:** Low-medium because execution actions should be unambiguous.
- **Study notes:** Keep imperative action wording short and clear.

### `sources/desktop/plasma-workspace/po/eo/plasma_runner_webshortcuts.po`
- **Purpose:** Esperanto localization for web shortcuts runner.
- **Important symbols/config:** Query action format `Search %1 for %2`, bang-syntax help, private/incognito search actions.
- **Dependencies/integration:** KRunner web search providers and browser invocation.
- **Risks:** Different browser privacy-mode wording may need consistent terminology.
- **Study notes:** Validate “DuckDuckGo bang syntax” translation for user recognition.

### `sources/desktop/plasma-workspace/po/eo/plasma_wallpaper_org.kde.color.po`
- **Purpose:** Esperanto strings for solid-color wallpaper plugin.
- **Important symbols/config:** Color chooser label/action.
- **Dependencies/integration:** Wallpaper configuration UI.
- **Risks:** Minimal.
- **Study notes:** Terminology should match wallpaper-image plugin color options.

### `sources/desktop/plasma-workspace/po/eo/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Esperanto localization for image/slideshow wallpaper plugin and CLI helper.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policy, slideshow ordering/timing, file/folder management, CLI error/success messages.
- **Dependencies/integration:** QML configs, `plasma-apply-wallpaperimage`, wallpaper file item actions, lockscreen/desktop target selection.
- **Risks:** Multiple untranslated/fuzzy new UI strings (dynamic wallpaper and selection actions); several technical errors/warnings require precise translation.
- **Study notes:** High-value review for `%1` placeholders and operational error texts used in command-line workflows.

### `sources/desktop/plasma-workspace/po/eo/plasmashell.po`
- **Purpose:** Esperanto core shell localization (desktop/panel/global OSD/system actions).
- **Important symbols/config:** Version banners, edit mode actions, startup errors, OSD statuses (audio/wifi/bluetooth/touchpad/power profile), panel warnings, screen naming, activity/task shortcuts.
- **Dependencies/integration:** Central `plasmashell` executable and QML/C++ UI paths.
- **Risks:** Some old hardcoded version strings (e.g., Plasma 6.0 variants) and untranslated percentage in `qml/OsdItem.qml`.
- **Study notes:** This is a high-impact file; prioritize consistency for frequent OSD/status messages.

### `sources/desktop/plasma-workspace/po/eo/plasmashellprivateplugin.po`
- **Purpose:** Esperanto strings for shared private plugin components (calendar, widget explorer, sessions, timezone selector, battery labels).
- **Important symbols/config:** Widget compatibility warnings, applet categories, widget install flow errors, timezone selector labels/actions, session-lock settings labels.
- **Dependencies/integration:** Reused by shell internals and applet configuration surfaces.
- **Risks:** Many untranslated/fuzzy new timezone and category strings; compatibility warnings must stay exact.
- **Study notes:** Check category naming harmonization and technical phrasing in compatibility diagnostics.

### `sources/desktop/plasma-workspace/po/eo/plasmawindowed.po`
- **Purpose:** Esperanto localization for `plasmawindowed` standalone plasmoid host.
- **Important symbols/config:** App metadata/options (debugger, keep-alive in notification area, shell plugin, applet args), close action.
- **Dependencies/integration:** CLI and windowed shell wrapper around plasmoids.
- **Risks:** Low; mainly developer/power-user surface.
- **Study notes:** Ensure option descriptions remain faithful to CLI behavior.

### `sources/desktop/plasma-workspace/po/eo/session-shortcuts-kded.po`
- **Purpose:** Esperanto strings for session-management global shortcut daemon.
- **Important symbols/config:** Actions for logout screen, logout/shutdown/reboot with/without confirmation.
- **Dependencies/integration:** KDED module exposing global shortcuts.
- **Risks:** Low-medium because destructive actions need unmistakable wording.
- **Study notes:** Align command terms with session runner and lock/logout applet.

### `sources/desktop/plasma-workspace/po/eo/soliduiserver.po`
- **Purpose:** Esperanto localization for Solid UI server prompts.
- **Important symbols/config:** Password-required device access prompt.
- **Dependencies/integration:** Device authentication/dialog layer for storage access.
- **Risks:** Very old PO revision; grammar issue in prompt (“postulas pasvorto”) and polite form consistency.
- **Study notes:** Small file but security-relevant prompt; worth quick modernization pass.

