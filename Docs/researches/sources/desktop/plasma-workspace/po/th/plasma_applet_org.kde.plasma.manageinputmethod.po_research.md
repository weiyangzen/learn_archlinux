# Research: sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-013053-5bf418e6468f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/th/kfontinst.po`
- **Purpose:** Thai localization for KDE font-management stack (installer, printer, viewer, KCM, KIO fonts, preview/viewpart, Unicode labels).
- **Important symbols/config:** Covers `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`; includes plural forms (`nplurals=1`) and many UI/action/error strings.
- **Dependencies/integration role:** Bridges Fontconfig/KIO/KCM/QML UI text across font install/move/enable/disable/print/preview flows.
- **Risks:** Very old PO revision date (2010) vs new POT (2026); many `#, fuzzy` and empty/English carryovers indicate likely stale/inaccurate UI.
- **Study notes:** Prioritize fuzzy entries for operational actions/errors first (install/delete/move/permissions), then long help/tooltips and Unicode block/script catalogs.

## `sources/desktop/plasma-workspace/po/th/kio_applications.po`
- **Purpose:** Thai strings for `kio_applications` virtual folder KIO worker.
- **Important symbols/config:** Core labels: “Applications/Programs”, unknown folder error.
- **Dependencies/integration role:** Used by KIO browsing and app-launcher/file-manager views exposing application entries.
- **Risks:** Extremely small catalog but very old translation revision (2008) vs newer POT (2025).
- **Study notes:** Verify terminology consistency between “Applications” and “Programs” in Thai across Plasma shell/file manager.

## `sources/desktop/plasma-workspace/po/th/kio_desktop.po`
- **Purpose:** Thai localization for `kio_desktop` (“Desktop Folder”).
- **Important symbols/config:** Single key UI label from `kio_desktop.cpp`.
- **Dependencies/integration role:** Appears in file dialogs/KIO URLs representing desktop location.
- **Risks:** Minimal surface area, low risk; still should match current desktop terminology used elsewhere.
- **Study notes:** Cross-check with Thai wording in Dolphin/Plasma folder labels.

## `sources/desktop/plasma-workspace/po/th/klipper.po`
- **Purpose:** Major Thai catalog for Klipper clipboard manager (C++ config dialogs + QML applet/UI + actions + shortcuts).
- **Important symbols/config:** `klipper.kcfg` options (history, sync selection/clipboard, ignore images, action popup timing), QML pages (`ClipboardMenu`, `BarcodePage`, `EditPage`), command/action editing dialogs.
- **Dependencies/integration role:** Integrates clipboard history, action automation, notifications, global shortcuts, and QR/code paths in Plasma panel applet.
- **Risks:** PO revision is 2010 while POT is 2026; many fuzzy/new untranslated strings in modern QML/config UX may degrade usability.
- **Study notes:** Review settings semantics carefully (selection vs clipboard behavior) and ensure command-output actions (“Replace/Append/Ignore”) are precise.

## `sources/desktop/plasma-workspace/po/th/krdb.po`
- **Purpose:** Thai translation for KRDB-generated config header comments.
- **Important symbols/config:** Template comment lines about Plasma-generated config file.
- **Dependencies/integration role:** Used when writing theme/color integration config (historically GTK override hints).
- **Risks:** Mostly comments; low runtime risk, but legacy fuzzy obsolete block may confuse maintainers.
- **Study notes:** Keep generated-comment wording aligned with current System Settings labels.

## `sources/desktop/plasma-workspace/po/th/ksmserver.po`
- **Purpose:** Thai localization for Plasma session manager (`ksmserver`) startup/logout/session-resource messages.
- **Important symbols/config:** Startup permission checks, session exit status, XSMP description, lock-mode flags, resource exhaustion notifications.
- **Dependencies/integration role:** Core desktop session lifecycle; visible in startup failure dialogs and runtime notifications.
- **Risks:** Old translation base (2010) with many new untranslated/fuzzy operational strings could hurt diagnostics during session failures.
- **Study notes:** Validate high-impact failure texts first (`No read/write access`, “Plasma unable to start”, resource exhaustion notices).

## `sources/desktop/plasma-workspace/po/th/libkworkspace.po`
- **Purpose:** Thai strings for display/session naming in `kdisplaymanager`.
- **Important symbols/config:** TTY/X login labels, remote host/session formatting.
- **Dependencies/integration role:** Appears in user/session switcher/session-management UI.
- **Risks:** Small file; terminology consistency (“TTY login”, “Unused”, session type formatting) is key.
- **Study notes:** Confirm translated labels remain concise for list views.

## `sources/desktop/plasma-workspace/po/th/oom_notifier.po`
- **Purpose:** Thai localization for out-of-memory notifier module.
- **Important symbols/config:** Notification title/body and restart action when kernel terminates process/service for low memory.
- **Dependencies/integration role:** Consumed by Plasma notifications stack.
- **Risks:** Safety-critical messaging; needs clear wording to avoid user confusion about cause/action.
- **Study notes:** Ensure process/service distinction is preserved in Thai.

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Thai strings for Activity Bar applet.
- **Important symbols/config:** Switch activity action, activity manager/configuration menu entries.
- **Dependencies/integration role:** QML applet context menu and activity switching shortcuts.
- **Risks:** Minor; check ellipsis style consistency (`…` vs `...`).
- **Study notes:** Confirm “Activities” terminology matches System Settings.

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Thai localization for Analog Clock applet config/tooltip.
- **Important symbols/config:** Appearance/general settings, seconds hand, timezone display, tooltip format with current time/date.
- **Dependencies/integration role:** QML config UI and panel widget hover text.
- **Risks:** Low functional risk; wording clarity for toggle options matters.
- **Study notes:** Keep consistent with digital clock/calendar terminology.

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Thai strings for global app menu applet.
- **Important symbols/config:** Search labels, single-button mode, full menu mode, multi-screen menu behavior.
- **Dependencies/integration role:** AppMenu model + QML configuration and menu delegate guidance.
- **Risks:** One untranslated/empty-looking item (`Show menus for apps on different screens`) suggests coverage gap.
- **Study notes:** Verify this string and menu behavior terms with multi-monitor UX.

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Thai localization for calendar applet config.
- **Important symbols/config:** Week numbers, compact icon mode (day-of-month vs week number), calendar version.
- **Dependencies/integration role:** QML config page for panel calendar representation.
- **Risks:** Low; ensure “compact version” wording is understandable.
- **Study notes:** Validate week-number terminology with locale conventions.

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Thai strings for clipboard applet wrapper UI.
- **Important symbols/config:** Content/empty state, clear history, open clipboard config.
- **Dependencies/integration role:** Front-facing applet text layered over Klipper backend.
- **Risks:** Very small catalog; ensure consistency with `klipper.po`.
- **Study notes:** Harmonize “Clear History” and “Clipboard is empty” phrasing across both files.

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Thai localization for device notifier applet including mount/eject/repair/check actions and statuses.
- **Important symbols/config:** Actions (`Mount`, `Eject`, `Safely remove`, `Check for Errors`, `Try to Fix`), detailed error/auth/busy/device-state messages, QML state labels (`Accessing…`, `Removing…`, `Checking…`, `Repairing…`).
- **Dependencies/integration role:** Integrates Solid/UDisks-style storage events with Plasma popup/device list actions.
- **Risks:** Old PO revision (2010) with many fuzzy/untranslated modern strings (repair/error-check workflow) can mislead users in data-safety scenarios.
- **Study notes:** Highest priority: authorization/busy/error messaging and “safe removal” states.

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Thai strings for icon widget applet/file shortcut behavior.
- **Important symbols/config:** Folder creation/copy failure messages, open containing folder, properties.
- **Dependencies/integration role:** C++ applet backend + QML menu entries.
- **Risks:** Low-medium; failure strings should be clear for debugging permissions/path issues.
- **Study notes:** Check wording for “icon widgets folder” technical phrase.

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Thai localization for lock/logout/leave actions widget.
- **Important symbols/config:** `data.js` action titles/descriptions (Lock, Switch user, Shut down, Restart, Log out, Sleep, Hibernate), availability state.
- **Dependencies/integration role:** Applet action grid and tooltips for session/power controls.
- **Risks:** Old 2010 translation with newer strings; mixed legacy/new terminology likely inconsistent.
- **Study notes:** Verify action verbs are distinct and match actual behavior (logout screen vs direct logout).

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Thai strings for virtual keyboard/input method management applet.
- **Important symbols/config:** States: unavailable/disabled/visible/show-on-non-mouse/show-with-all-input.
- **Dependencies/integration role:** QML control over virtual keyboard settings and visibility.
- **Risks:** Two fuzzy strings indicate potential ambiguity in nuanced input-device modes.
- **Study notes:** Confirm “non-mouse input” and “all input devices” wording with accessibility expectations.

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Large Thai catalog for notifications/jobs center (QML components + file menu helpers + global shortcuts).
- **Important symbols/config:** Do-not-disturb durations/rules, job progress/speed summaries, reply field, context menus, unread/active counters, notification-history actions.
- **Dependencies/integration role:** Core Plasma notification UX, file transfer jobs, and shortcut-triggered OSD states.
- **Risks:** PO revision 2010 vs POT 2026; many empty/fuzzy entries in modern QML likely leave mixed-language UI for critical alerts.
- **Study notes:** Prioritize translation of actions (`Close`, `View`, `Clear All`, DND modes), job-state summaries, and reply/send interaction text.

## `sources/desktop/plasma-workspace/po/th/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Thai localization for System Monitor applet.
- **Important symbols/config:** Appearance/sensor details config and “Open System Monitor…” action.
- **Dependencies/integration role:** QML applet display using sensor model values.
- **Risks:** Low; mostly complete and recent.
- **Study notes:** Keep product names (`System Monitor`) consistent where untranslated brand form is desired.

## `sources/desktop/plasma-workspace/po/th/plasma_containmentactions_applauncher.po`
- **Purpose:** Thai strings for containment action plugin launching app menu.
- **Important symbols/config:** Option “Show applications by name”, plugin config title.
- **Dependencies/integration role:** Plasma containment right-click/mouse action mapping.
- **Risks:** Small file; minor style issue around “application” Thai spelling consistency.
- **Study notes:** Align with launcher/menu translations elsewhere.

## `sources/desktop/plasma-workspace/po/th/plasma_containmentactions_contextmenu.po`
- **Purpose:** Thai localization for desktop context menu containment actions.
- **Important symbols/config:** Entries for KRunner, Terminal, Lock Screen, Logout Screen, Display Config, separators/action groups.
- **Dependencies/integration role:** Desktop/panel contextual menu composition.
- **Risks:** Generally updated, but some legacy fuzzy obsolete text shows historical command naming drift.
- **Study notes:** Verify consistency between “Show Logout Screen” and lock/logout applet wording.

## `sources/desktop/plasma-workspace/po/th/plasma_containmentactions_switchwindow.po`
- **Purpose:** Thai strings for switch-window containment action plugin.
- **Important symbols/config:** Display modes (flat list, per-desktop submenu, current desktop only), group labels.
- **Dependencies/integration role:** Context-action plugin invoking window list selection UI.
- **Risks:** Low; mostly stable labels.
- **Study notes:** Confirm “desktop” vs “workspace” term consistency in Thai UI policy.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_appstream.po`
- **Purpose:** Thai localization for KRunner AppStream plugin (discover non-installed components).
- **Important symbols/config:** Query help text and “Get %1…” action.
- **Dependencies/integration role:** KRunner integration with software metadata/catalog.
- **Risks:** Tiny catalog; ensure “components” wording fits package/app context.
- **Study notes:** Validate with Discover/AppStream terminology.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_bookmarksrunner.po`
- **Purpose:** Thai strings for bookmarks KRunner plugin.
- **Important symbols/config:** Query help, keyword trigger `bookmarks`, list-all action text.
- **Dependencies/integration role:** Pulls browser bookmark data into KRunner results.
- **Risks:** Old revision (2010) but small, likely still serviceable.
- **Study notes:** Check if multiple browser scope wording remains accurate.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_calculatorrunner.po`
- **Purpose:** Thai localization for calculator runner.
- **Important symbols/config:** Clipboard copy action, expression help text, approximation label.
- **Dependencies/integration role:** KRunner math parsing/evaluation UI strings.
- **Risks:** Minor typo risk (“คลิบบอร์ด” spelling inconsistency) and legacy punctuation.
- **Study notes:** Confirm symbols/functions description matches current parser features.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_kill.po`
- **Purpose:** Thai strings for process-kill runner and config UI.
- **Important symbols/config:** Actions `SIGTERM`/`SIGKILL`, trigger word `kill`, sort options (CPU usage/inverted/nothing), process metadata.
- **Dependencies/integration role:** KRunner process management + plugin settings UI.
- **Risks:** Safety-sensitive action; translation must clearly distinguish gentle vs force kill.
- **Study notes:** Validate config tooltip clarity and consistent command terminology.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_locations.po`
- **Purpose:** Thai localization for file/network/internet location runner.
- **Important symbols/config:** Query matching help and result actions (`Open`, `Launch with`, `Go to`, `Send email to`).
- **Dependencies/integration role:** KRunner path/URL/email intent routing.
- **Risks:** Low-medium; action verb precision matters for user expectation.
- **Study notes:** Ensure “Launch with %1” doesn’t read as “install with” in Thai.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_placesrunner.po`
- **Purpose:** Thai strings for places runner.
- **Important symbols/config:** Trigger keyword `places`, list/find location descriptions.
- **Dependencies/integration role:** KRunner integration with file manager “Places”.
- **Risks:** Old translation; phrase “ที่หลัก ๆ” may feel dated/unclear.
- **Study notes:** Re-evaluate user-facing term for “Places” to match Dolphin sidebar naming.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_recentdocuments.po`
- **Purpose:** Thai localization for recent-documents runner.
- **Important symbols/config:** Query help and “Open Containing Folder” action.
- **Dependencies/integration role:** KRunner access to recent files history.
- **Risks:** Low; mostly complete.
- **Study notes:** Keep “recent” phrasing consistent across launcher/history UIs.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_services.po`
- **Purpose:** Thai strings for services/app-launch runner.
- **Important symbols/config:** Search help text and jump-list result format `%1 - %2`.
- **Dependencies/integration role:** KRunner application/service discovery and quick actions.
- **Risks:** Small but high visibility in app search.
- **Study notes:** Confirm concise wording for name-or-description matching behavior.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_sessions.po`
- **Purpose:** Thai localization for session/power command runner.
- **Important symbols/config:** Keyword lists for logout/shutdown/restart/lock/save/switch user; result labels for each command.
- **Dependencies/integration role:** KRunner command-intent mapping into session manager actions.
- **Risks:** Some fuzzy entries around keyword lists; incorrect keywords reduce discoverability.
- **Study notes:** Verify Thai users still rely on English trigger keywords; consider if localized aliases exist elsewhere.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_shell.po`
- **Purpose:** Thai strings for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, matching with shell syntax, “Run %1”.
- **Dependencies/integration role:** KRunner execution path for command-line invocations.
- **Risks:** Low; obsolete blocks show removed advanced auth/scheduling UI and should not be reintroduced accidentally.
- **Study notes:** Ensure wording clearly distinguishes search vs execute.

## `sources/desktop/plasma-workspace/po/th/plasma_runner_webshortcuts.po`
- **Purpose:** Thai localization for web-shortcuts runner (including DuckDuckGo bang behavior).
- **Important symbols/config:** Search templates (`Search %1 for %2`), query help, private/incognito search actions.
- **Dependencies/integration role:** KRunner web dispatch via shortcut providers/browser modes.
- **Risks:** Low-medium; private/incognito distinction depends on browser integration wording.
- **Study notes:** Keep consistent ellipsis character and browser privacy terms.

## `sources/desktop/plasma-workspace/po/th/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large Thai catalog for image wallpaper plugin (static/dynamic/slideshow), CLI tool, and file-item action plugin.
- **Important symbols/config:** Positioning modes, dynamic wallpaper switching policies, blur/background color, slideshow ordering/timing/folders, `plasma-apply-wallpaperimage` messages, “Set as Wallpaper” submenu (Desktop/Lockscreen/Both).
- **Dependencies/integration role:** Integrates Plasma wallpaper config UI, command-line wallpaper setter, and file manager context actions.
- **Risks:** Very old revision (2010) vs POT 2026; many fuzzy/untranslated modern strings (dynamic variants, CLI error handling) create inconsistent UX and weak diagnostics.
- **Study notes:** Prioritize modern features: dynamic light/dark/day-night switching, slideshow controls, and CLI error/success paths used by automation/scripts.

