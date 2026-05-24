# Research: sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012818-461e3a8bcf12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/he/kfontinst.po`
- **Purpose:** Hebrew localization for KDE font management stack (`kfontinst`): installer, printer, viewer, KCM, KIO fonts, Unicode preview tools.
- **Important symbols/config:** Heavy use of `%1/%2` placeholders, HTML/KUIT markup, and 4-form Hebrew plurals (`msgstr[0..3]`); includes large taxonomy tables (Unicode blocks/scripts, font weights/styles).
- **Dependencies:** Strings map to `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`.
- **Integration role:** User-facing text for nearly all font workflows (install/move/delete/enable/scan/print/preview).
- **Risks:** Very large catalog increases placeholder/plural drift risk; some historical `fuzzy`/obsolete entries show churn; markup-heavy strings are easy to break.
- **Study notes:** Prioritize validation of placeholders, HTML tags, and plural forms in destructive prompts (delete/move/enable/disable).

## `sources/desktop/plasma-workspace/po/he/kio_applications.po`
- **Purpose:** Hebrew strings for `applications:/` KIO worker.
- **Important symbols/config:** Minimal catalog; key labels are “Applications/Programs” plus unknown-folder error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Naming and error text in app-location browsing.
- **Risks:** PO revision (2023) is much older than POT date (2025), likely missing newer strings.
- **Study notes:** Quick sync candidate; tiny file makes coverage checks easy.

## `sources/desktop/plasma-workspace/po/he/kio_desktop.po`
- **Purpose:** Hebrew localization for desktop-folder KIO worker.
- **Important symbols/config:** Single user-visible string (“Desktop Folder”).
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Labeling desktop location in file/navigation UIs.
- **Risks:** Very small scope, but stale revision vs POT could hide missing entries.
- **Study notes:** Low effort to keep fully up to date.

## `sources/desktop/plasma-workspace/po/he/klipper.po`
- **Purpose:** Hebrew localization for Klipper clipboard manager (widgets, config dialogs, QML UI, action system).
- **Important symbols/config:** Extensive KUIT markup, regex/action terminology, many `%1/%v` placeholders, pluralized timers/history counts.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, QML files.
- **Integration role:** Governs clipboard behavior discoverability (history, auto-actions, QR, editing, DnD-like semantics).
- **Risks:** Some translations appear linguistically incomplete/awkward (e.g., truncated “Keep the selection and clipboard the same” msgstr); old obsolete entries indicate frequent UX changes.
- **Study notes:** Focus QA on kcfg option clarity, action-popup semantics, and `%s/%0..%9` command-template text correctness.

## `sources/desktop/plasma-workspace/po/he/krdb.po`
- **Purpose:** Hebrew text for `krdb`-generated config header comments.
- **Important symbols/config:** Multi-line comment template with `%1` version token.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Affects generated file comment readability only.
- **Risks:** Low runtime impact; mostly cosmetic.
- **Study notes:** Ensure newline/comment formatting preserved exactly.

## `sources/desktop/plasma-workspace/po/he/krunner.po`
- **Purpose:** Hebrew localization for KRunner executable and QML shell.
- **Important symbols/config:** CLI options (`-c`, plugin filters), placeholder search prompts, recent query labels.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** Core command/search launcher UX and CLI discoverability.
- **Risks:** PO revision (2024) trails POT (2026); likely untranslated new options.
- **Study notes:** Validate command-line help consistency and plugin-ID terminology.

## `sources/desktop/plasma-workspace/po/he/ksecretprompter.po`
- **Purpose:** Hebrew strings for wallet unlock/create password prompt service.
- **Important symbols/config:** KUIT `<resource>%1</resource>`, window titles, service metadata.
- **Dependencies:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Integration role:** Security-critical auth prompts for wallet operations.
- **Risks:** Low volume but high sensitivity; wording clarity matters for trust.
- **Study notes:** Verify prompt verbs distinguish unlock vs create flows cleanly.

## `sources/desktop/plasma-workspace/po/he/ksmserver.po`
- **Purpose:** Hebrew localization for session manager startup/logout/error flows.
- **Important symbols/config:** Startup diagnostics, XSMP/session options, resource exhaustion notifications.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** Session lifecycle messaging (start, restore, logout).
- **Risks:** One msgstr remains English (broken app restore warning), signaling incomplete translation; can degrade localized UX.
- **Study notes:** Prioritize fixing untranslated runtime warning and recheck technical terms for session resources.

## `sources/desktop/plasma-workspace/po/he/libkicker.po`
- **Purpose:** Hebrew localization for launcher/menu backend (`libkicker`), favorites/recent/system actions.
- **Important symbols/config:** Menu/action labels, context actions (pin, hide, uninstall), category names.
- **Dependencies:** `actionlist.cpp`, `appsmodel.cpp`, `rootmodel.cpp`, `recentusagemodel.cpp`, `systementry.cpp`.
- **Integration role:** Powers app launcher navigation and quick actions across Plasma menus.
- **Risks:** Broad surface; inconsistent noun gender/number could confuse (“Folders” translated singular in one place).
- **Study notes:** Review consistency across “recent/often used” and system power/session terminology.

## `sources/desktop/plasma-workspace/po/he/libkmpris.po`
- **Purpose:** Hebrew strings for global media control shortcut service.
- **Important symbols/config:** Shortcut titles for play/pause/seek/volume category.
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** User-visible names in shortcut settings and OSD-like contexts.
- **Risks:** Small catalog; terminology consistency with media applet is key.
- **Study notes:** Align verbs with `plasma_applet_org.kde.plasma.mediacontroller.po`.

## `sources/desktop/plasma-workspace/po/he/libkworkspace.po`
- **Purpose:** Hebrew localization for display manager/session listing helper.
- **Important symbols/config:** Session/TTY/X-login formatting `%1: %2`, “Unused”, remote host labels.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Used in switch-user/session chooser flows.
- **Risks:** Format-string order sensitivity; broken placeholders would corrupt session labels.
- **Study notes:** Validate punctuation and readability in composite labels.

## `sources/desktop/plasma-workspace/po/he/libnotificationmanager.po`
- **Purpose:** Hebrew localization for notification/job backend summaries.
- **Important symbols/config:** Complex pluralized transfer phrases and `%1/%2/%3` counters.
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel*.cpp`, `notifications.cpp`.
- **Integration role:** Feeds notification center/job UIs with concise progress text.
- **Risks:** High chance of plural/count grammar mismatch; translation currently reuses same forms in several plural slots.
- **Study notes:** Test Hebrew plural outputs in real copy/move scenarios with varying counts.

## `sources/desktop/plasma-workspace/po/he/oom_notifier.po`
- **Purpose:** Hebrew strings for out-of-memory kill notifications.
- **Important symbols/config:** `<command>%1</command>` markup and restart action.
- **Dependencies:** `module.cpp`.
- **Integration role:** Critical recovery messaging when kernel OOM killer terminates apps/services.
- **Risks:** High user stress context; message clarity/actionability critical.
- **Study notes:** Check terminology consistency for “terminated/killed” vs softer phrasing.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Hebrew localization for activity switcher applet.
- **Important symbols/config:** Activity switch action, manager/configure menu items.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Activity navigation and configuration entry points.
- **Risks:** Small scope; low technical risk.
- **Study notes:** Keep naming consistent with broader Activities KCM text.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Hebrew strings for analog clock applet.
- **Important symbols/config:** Appearance/general toggles, tooltip with time/date placeholders.
- **Dependencies:** `qml/config*.qml`, `qml/main.qml`.
- **Integration role:** Panel clock settings and hover info.
- **Risks:** PO is older than POT; possible missing settings strings.
- **Study notes:** Verify tooltip punctuation and RTL rendering of date/time.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Hebrew localization for global app menu widget.
- **Important symbols/config:** Search labels, display mode toggles, cross-screen menu option.
- **Dependencies:** `appmenumodel.cpp`, QML config/delegate files.
- **Integration role:** Menu-bar integration for applications in Plasma panels.
- **Risks:** UI behavior-sensitive wording (“single button”, “full menu”).
- **Study notes:** Confirm concise translations fit narrow panel context menus.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Hebrew localization for calendar applet config.
- **Important symbols/config:** Week numbers, compact icon display options.
- **Dependencies:** `qml/configGeneral.qml`.
- **Integration role:** Calendar icon/popup behavior tuning.
- **Risks:** Stale PO vs POT may miss recent features.
- **Study notes:** Coordinate wording with digital clock calendar settings to avoid duplication drift.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Hebrew strings for camera usage indicator applet.
- **Important symbols/config:** Camera state labels (active/idle/error/creating/suspended/unknown), plural tooltip for active cameras.
- **Dependencies:** `qml/main.qml`, `qml/FullRepresentation.qml`.
- **Integration role:** Privacy/status signaling for camera activity.
- **Risks:** Header metadata still template-like (missing author fields), suggesting maintenance gaps.
- **Study notes:** Ensure state labels are short and distinct in tiny UI space.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Hebrew localization for clipboard applet shell (not full Klipper internals).
- **Important symbols/config:** Empty state, clear history, open settings.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Quick panel entry to clipboard history and settings.
- **Risks:** PO revision old; many features now moved/renamed in Klipper may diverge.
- **Study notes:** Cross-check strings against `klipper.po` to avoid terminology inconsistency.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Hebrew localization for removable device notifier and actions.
- **Important symbols/config:** Mount/eject/repair actions, busy/auth errors, pluralized blocking-app messages, status microcopy.
- **Dependencies:** `actions/*.cpp`, `messageinfo.cpp`, `qml/*.qml`.
- **Integration role:** Primary UX for storage device safety workflows.
- **Risks:** Safety-critical phrasing; one translation typo has double punctuation (“..”).
- **Study notes:** Validate “remove vs unmount vs eject” semantics and plural app-list messages.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Hebrew localization for digital clock/calendar/time-zone applet.
- **Important symbols/config:** Large config surface (format options, timezone management, custom date format docs link, DnD warnings).
- **Dependencies:** Multiple QML config/pages + plugin C++ (`timezonemodel`, clipboard menu).
- **Integration role:** Central date/time UX in panel and popup.
- **Risks:** High complexity with many option interactions; placeholder-rich offset strings (`%1:%2 earlier/later`) can break easily.
- **Study notes:** Test RTL layout with mixed numeric/time strings and ensure consistency with regional settings labels.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Hebrew localization for icon widget applet/file launcher.
- **Important symbols/config:** Error messages for creating/copying widget desktop files, context properties/open folder.
- **Dependencies:** `iconapplet.cpp`, `qml/main.qml`.
- **Integration role:** Desktop/panel file shortcut behavior.
- **Risks:** Error texts include path placeholders `%1/%2`; must remain unambiguous.
- **Study notes:** Confirm technical messages still understandable to non-technical users.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Hebrew strings for lock/logout control applet.
- **Important symbols/config:** Action names/descriptions defined in `data.js` plus availability states.
- **Dependencies:** `ConfigGeneral.qml`, `data.js`.
- **Integration role:** Quick access to session/power operations from panel.
- **Risks:** Action wording must match `ksmserver`/look-and-feel logout dialogs for consistency.
- **Study notes:** Verify ellipsis style and infinitive/action phrasing consistency.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Hebrew localization for virtual keyboard/input method tray applet.
- **Important symbols/config:** State labels (unavailable/disabled/visible), show-mode toggles, config action.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Touch/input accessibility control point.
- **Risks:** New file (2026); state wording needs precision to avoid confusion between disabled vs hidden.
- **Study notes:** Validate toggle labels against actual backend behavior in Wayland sessions.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Hebrew localization for media controller applet UI.
- **Important symbols/config:** Playback controls, rate/shuffle/repeat, tooltip behavior, player selection.
- **Dependencies:** `main.qml`, `ExpandedRepresentation.qml`, `AlbumArtStackView.qml`.
- **Integration role:** Panel playback controls over MPRIS players.
- **Risks:** Tooltip multi-line instructions and action labels must stay short for constrained UI.
- **Study notes:** Align terms with `libkmpris.po` shortcut labels and avoid duplicate but inconsistent verbs.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Hebrew localization for notification center applet and job cards.
- **Important symbols/config:** Extensive time-relative plurals, progress counters, DND presets, file actions/context menus.
- **Dependencies:** QML components, `fileinfo.cpp`, `filemenu.cpp`, `globalshortcuts.cpp`.
- **Integration role:** End-user notification and transfer management hub.
- **Risks:** Very high plural/placeholder complexity (`%1/%2/%3`), easy to invert count semantics; must be runtime-tested.
- **Study notes:** Regression test with copy jobs, grouped notifications, and DND timer labels.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Hebrew strings for system monitor widget shell/config.
- **Important symbols/config:** Generic config tabs and “Open System Monitor”.
- **Dependencies:** `package/contents/config/*.qml`, `package/contents/ui/main.qml`.
- **Integration role:** Lightweight sensor preview and launch point to full monitor.
- **Risks:** Template-like header metadata implies possible low-maintenance coverage.
- **Study notes:** Ensure `%1 Details` placeholder placement remains natural in Hebrew.

## `sources/desktop/plasma-workspace/po/he/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Hebrew localization for system tray applet and configuration.
- **Important symbols/config:** Visibility policies, icon size/spacing/direction, safety warnings about disabling tray entries.
- **Dependencies:** `qml/ConfigGeneral.qml`, `qml/ExpandedRepresentation.qml`, tray item QML.
- **Integration role:** Controls panel status icon discoverability and behavior.
- **Risks:** Complex policy text; mistranslation can cause users to disable critical tray items unintentionally.
- **Study notes:** Verify long warning KUIT blocks wrap well in RTL and preserve caution tone.

## `sources/desktop/plasma-workspace/po/he/plasma_containmentactions_applauncher.po`
- **Purpose:** Hebrew localization for containment action plugin that launches applications.
- **Important symbols/config:** Single UI option (“show apps by name”) and plugin config title.
- **Dependencies:** `config.ui`, `launch.cpp`.
- **Integration role:** Desktop/panel right-click action plugin configuration.
- **Risks:** Very small file; likely stable.
- **Study notes:** Keep naming consistent with launcher terminology elsewhere (“יישומים”).

## `sources/desktop/plasma-workspace/po/he/plasma_containmentactions_contextmenu.po`
- **Purpose:** Hebrew strings for desktop/context-menu containment actions.
- **Important symbols/config:** KRunner, terminal, lock/logout/display config actions, plugin config labels.
- **Dependencies:** `menu.cpp`.
- **Integration role:** Core right-click desktop menu items.
- **Risks:** Must match actual action destinations; stale wording can mislead.
- **Study notes:** Keep terms aligned with current System Settings module names.

## `sources/desktop/plasma-workspace/po/he/plasma_containmentactions_switchwindow.po`
- **Purpose:** Hebrew localization for switch-window containment action plugin.
- **Important symbols/config:** Display mode radio options and window list labels.
- **Dependencies:** `config.ui`, `switch.cpp`.
- **Integration role:** Right-click/gesture style window-switch access patterns.
- **Risks:** Old revision suggests potential lag with modern desktop concepts.
- **Study notes:** Confirm “desktop” wording matches virtual desktop terminology in Plasma 6.

## `sources/desktop/plasma-workspace/po/he/plasma_interactiveconsole.po`
- **Purpose:** Hebrew strings for Plasma interactive scripting console.
- **Important symbols/config:** Execute/plasma/kwin modes, template loading, runtime output.
- **Dependencies:** `interactiveconsole.cpp`.
- **Integration role:** Developer tooling inside Plasma workspace.
- **Risks:** Technical vocabulary precision matters; mistranslation can hinder script debugging.
- **Study notes:** Validate script load/save error clarity and runtime metric units.

## `sources/desktop/plasma-workspace/po/he/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Hebrew localization for lock/login/logout/splash look-and-feel package texts.
- **Important symbols/config:** Countdown plurals for reboot/shutdown/logout/update, multi-user warning, firmware/bootloader notices, action buttons.
- **Dependencies:** `contents/logout/Logout.qml`, `contents/splash/Splash.qml`.
- **Integration role:** Critical shutdown/restart confirmation UX and boot-related messaging.
- **Risks:** High-impact dialogs; plural/countdown correctness is essential.
- **Study notes:** Re-test all countdown variants and update-install variants under real session states.

## `sources/desktop/plasma-workspace/po/he/plasma_runner_appstream.po`
- **Purpose:** Hebrew strings for AppStream KRunner plugin (discover non-installed components).
- **Important symbols/config:** Query help text (`:q:`) and “Get %1…” action.
- **Dependencies:** `appstreamrunner.cpp`.
- **Integration role:** Integrates software discovery into KRunner search.
- **Risks:** Old PO metadata likely means limited recent maintenance.
- **Study notes:** Check `:q:` syntax explanations stay user-friendly.

## `sources/desktop/plasma-workspace/po/he/plasma_runner_baloosearch.po`
- **Purpose:** Hebrew localization for Baloo file-search runner.
- **Important symbols/config:** Content-type category labels (audio/images/docs/etc.), “Open Containing Folder”.
- **Dependencies:** `baloosearchrunner.cpp`.
- **Integration role:** File indexing/search results in KRunner.
- **Risks:** Category labels must stay concise; plural noun form choice affects UX readability.
- **Study notes:** Validate category translations against Baloo/KRunner filters.

## `sources/desktop/plasma-workspace/po/he/plasma_runner_bookmarksrunner.po`
- **Purpose:** Hebrew strings for browser bookmarks runner.
- **Important symbols/config:** Query help, “bookmarks” trigger/list command.
- **Dependencies:** `bookmarksrunner.cpp`.
- **Integration role:** Bookmark retrieval in KRunner.
- **Risks:** Trigger keyword translation can affect discoverability.
- **Study notes:** Confirm localized command aliases still intuitive for Hebrew users.

## `sources/desktop/plasma-workspace/po/he/plasma_runner_calculatorrunner.po`
- **Purpose:** Hebrew localization for calculator runner.
- **Important symbols/config:** Operation help text, copy result action, approximation label.
- **Dependencies:** `calculatorrunner.cpp`.
- **Integration role:** Inline arithmetic in KRunner.
- **Risks:** Mathematical symbol text must be exact; mistranslation can imply wrong supported operators.
- **Study notes:** Test Hebrew punctuation with formula input examples.

## `sources/desktop/plasma-workspace/po/he/plasma_runner_kill.po`
- **Purpose:** Hebrew localization for process-kill runner and its config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word `kill`, sort mode options, process ID display.
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Integration role:** Administrative quick action from KRunner.
- **Risks:** Potentially destructive; wording should clearly differentiate soft vs force kill.
- **Study notes:** Review the tooltip translation in sort config for naturalness/accuracy.

## `sources/desktop/plasma-workspace/po/he/plasma_runner_locations.po`
- **Purpose:** Hebrew strings for location/path runner (files, network locations, URLs, email).
- **Important symbols/config:** Action verbs: open, launch with app, go to, send email.
- **Dependencies:** `locationrunner.cpp`.
- **Integration role:** Unified path/URI matching in KRunner.
- **Risks:** Ambiguous action verbs could confuse open-vs-launch behavior.
- **Study notes:** Validate `%1` insertion in action strings across file/url/mail targets.

## `sources/desktop/plasma-workspace/po/he/plasma_runner_placesrunner.po`
- **Purpose:** Hebrew localization for “Places” runner.
- **Important symbols/config:** Trigger command `places`, query/help text.
- **Dependencies:** `placesrunner.cpp`.
- **Integration role:** Quick access to file manager places in KRunner.
- **Risks:** Small file; low risk except discoverability of trigger keyword.
- **Study notes:** Keep terminology in sync with Dolphin “Places” panel naming.

## `sources/desktop/plasma-workspace/po/he/plasma_runner_recentdocuments.po`
- **Purpose:** Hebrew strings for recent-documents runner.
- **Important symbols/config:** Search help and containing-folder action.
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** Recent file recall in KRunner.
- **Risks:** Typo in translation (“שיומוש”) indicates QA gap.
- **Study notes:** Correct linguistic errors and verify clarity around recency scope.

## `sources/desktop/plasma-workspace/po/he/plasma_runner_services.po`
- **Purpose:** Hebrew localization for service/application runner.
- **Important symbols/config:** App matching help text and jump-list result format `%1 - %2`.
- **Dependencies:** `servicerunner.cpp`.
- **Integration role:** Main app launching/searching channel in KRunner.
- **Risks:** Old revision vs newer POT implies missing newer system entries.
- **Study notes:** Confirm app/system module naming consistency (e.g., settings vs information entries).

