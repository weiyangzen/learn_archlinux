# Research: sources/desktop/plasma-workspace/po/ug/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-013074-1fbece48ead5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ug/klipper.po`
- **Purpose:** Uyghur localization for Klipper (clipboard manager), covering config dialogs, popup actions, history UI, QR/barcode pages, and command/action editing flows.
- **Important symbols/config:** Rich use of `msgctxt` (`@info`, `@action:button`, `@title:column`), plural entries (`%v entry/%v entries`), and config-backed strings from `klipper.kcfg` (history size, sync clipboards, MIME actions, popup timeout).
- **Dependencies:** Bound to C++/QML sources (`configdialog.cpp`, `historymodel.cpp`, `klipper.cpp`, `declarative/qml/*`) and KConfig schema (`klipper.kcfg`).
- **Integration role:** Drives nearly all user-facing clipboard behavior text in Plasma for Uyghur users.
- **Risks:** Very large file with many legacy obsolete entries (`#~`), plus wording consistency risk across “selection vs clipboard” semantics and action-command terminology.
- **Study notes:** Prioritize checking placeholders (`%1`, `%v`, `%s`, `%0..%9`), tooltip technical accuracy, and consistency between UI labels and explanatory text.

### `sources/desktop/plasma-workspace/po/ug/krdb.po`
- **Purpose:** Uyghur localization for `krdb`’s generated header/comment text about Plasma-created settings files.
- **Important symbols/config:** Single active msgid (header comment template with `%1`), plus obsolete legacy guidance block.
- **Dependencies:** `krdb.cpp`; likely written into generated config fragments.
- **Integration role:** Minimal but visible in generated files/logical metadata comments.
- **Risks:** Low functional risk; main risk is stale/obsolete guidance text retained as historical entries.
- **Study notes:** Verify `%1` date/version interpolation and that active string matches current Plasma wording.

### `sources/desktop/plasma-workspace/po/ug/ksmserver.po`
- **Purpose:** Localization for session manager/server messaging (logout lifecycle, startup failures, session resource exhaustion).
- **Important symbols/config:** Startup diagnostics (`No write/read access`), session-state messages, notifications about broken apps exhausting restoration resources.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`; ties into XSMP/session management UX.
- **Integration role:** Critical system-session UX text during login/logout and failure states.
- **Risks:** One visible untranslated/empty string (`"Starts the session in locked mode"` has blank `msgstr`), plus sensitive error messaging where mistranslation can mislead recovery actions.
- **Study notes:** Audit all startup/error strings first; ensure empty translation is resolved.

### `sources/desktop/plasma-workspace/po/ug/libkicker.po`
- **Purpose:** Localization for Kickoff/Kicker app launcher models, actions, favorites, recent usage, and system entry actions.
- **Important symbols/config:** Actions like pin/add/hide/uninstall, model category labels (`Favorites`, `Recent Files`, `Power / Session`), and menu behavior strings.
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`.
- **Integration role:** Core app launcher taxonomy and context-menu language for Uyghur desktop navigation.
- **Risks:** Contains `#, fuzzy` entries (e.g., “Forget Folder”, “Forget All Folders”, “Recent Places/Often Used Places”), indicating potentially unreviewed translations.
- **Study notes:** Review fuzzy entries and category naming consistency (“Places/Folders/Files”) to avoid menu ambiguity.

### `sources/desktop/plasma-workspace/po/ug/libkworkspace.po`
- **Purpose:** Localization for display manager/session location descriptions (TTY/X login labels).
- **Important symbols/config:** Context-sensitive format strings (`%1: %2`, `%1 (%2)`, remote host labels).
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Supports session/user switcher display metadata.
- **Risks:** Low volume but high clarity need; malformed placeholders would degrade session listing readability.
- **Study notes:** Confirm context-dependent variants read naturally in Uyghur when `%1/%2` are user/host/session-type values.

### `sources/desktop/plasma-workspace/po/ug/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock applet configuration and tooltip.
- **Important symbols/config:** Settings for second hand/timezone display and tooltip with `%1` time + `%2` date.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Small but visible widget configuration/localized tooltip text.
- **Risks:** Low; ensure punctuation and placeholder order remain correct in tooltip sentence.
- **Study notes:** Validate compactness and readability of time/date tooltip phrasing.

### `sources/desktop/plasma-workspace/po/ug/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier actions, status, errors, and QML device list.
- **Important symbols/config:** Mount/eject/repair flows, authorization errors, busy-device diagnostics, and status verbs (“Accessing…”, “Removing…”, “Checking…”).
- **Dependencies:** `actions/*`, `messageinfo.cpp`, `qml/DeviceItem.qml`, `qml/main.qml`, `qml/FullRepresentation.qml`.
- **Integration role:** Critical storage safety UX (safe removal, repair, mount failures).
- **Risks:** Includes `fuzzy` entries in short status verbs; this is high-impact because concise states are user decision cues.
- **Study notes:** Re-check all transient-status strings and plural app-list blocker message for grammatical correctness under real runtime values.

### `sources/desktop/plasma-workspace/po/ug/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet action list and tooltips.
- **Important symbols/config:** `data.js` action names/descriptions for lock, switch user, shutdown, restart, logout, sleep, hibernate.
- **Dependencies:** `config.qml`, `ConfigGeneral.qml`, `data.js`.
- **Integration role:** Front-door power/session control widget text.
- **Risks:** Medium semantic risk in power-state terms (sleep/hibernate/logout), where precise wording matters.
- **Study notes:** Validate consistency with `ksmserver`/`libkicker` equivalents to avoid conflicting action names across Plasma.

### `sources/desktop/plasma-workspace/po/ug/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for notification center, job progress UI, Do Not Disturb controls, and shortcuts feedback.
- **Important symbols/config:** Time-relative strings, remaining duration labels, job counters, “Clear Notification History”, DND schedules (`Until Monday`, etc.).
- **Dependencies:** Many QML components (`components/*`, `FullRepresentation.qml`, `main.qml`) plus `globalshortcuts.cpp`, `filemenu.cpp`, `fileinfo.cpp`.
- **Integration role:** High-traffic UI for system and app notifications.
- **Risks:** Multiple `fuzzy` entries in job progress format strings and shortcut labels; placeholder index shifts (`%3 of %2`) can break clarity if mistranslated.
- **Study notes:** Prioritize fuzzy and pluralized progress strings; verify index mapping with updated source format.

### `sources/desktop/plasma-workspace/po/ug/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop/right-click contextual action plugin.
- **Important symbols/config:** Commands like show KRunner, open terminal, lock screen, logout screen, display config; plugin configuration labels.
- **Dependencies:** `menu.cpp`.
- **Integration role:** Shapes desktop context menu action discoverability.
- **Risks:** Low functional risk; medium UX risk if action wording diverges from global terminology.
- **Study notes:** Keep labels aligned with corresponding applets/runners for consistency.

### `sources/desktop/plasma-workspace/po/ug/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for switch-window containment action plugin and its config UI.
- **Important symbols/config:** Three display modes (flat list, per-desktop submenu, current desktop only), “All Desktops”.
- **Dependencies:** `config.ui`, `switch.cpp`.
- **Integration role:** Controls alternative window-switch interaction from containment actions.
- **Risks:** Low; mostly option-label clarity.
- **Study notes:** Ensure desktop-scoping terms are distinct and intuitive.

### `sources/desktop/plasma-workspace/po/ug/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for KRunner bookmark search/list runner.
- **Important symbols/config:** Query placeholder `:q:`, keyword trigger “bookmarks”.
- **Dependencies:** `bookmarksrunner.cpp`.
- **Integration role:** Enables localized discovery/help text for browser bookmark search in KRunner.
- **Risks:** Low; keyword translation can affect discoverability.
- **Study notes:** Confirm trigger/description wording matches KRunner conventions in other runners.

### `sources/desktop/plasma-workspace/po/ug/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner prompts and result actions.
- **Important symbols/config:** Supported math symbols mention, action “Copy to Clipboard”, approximation qualifier.
- **Dependencies:** `calculatorrunner.cpp`.
- **Integration role:** KRunner calculation UX and result interpretation.
- **Risks:** Low-medium; technical phrasing should remain concise and precise.
- **Study notes:** Check math symbol formatting and approximation label tone.

### `sources/desktop/plasma-workspace/po/ug/plasma_runner_kill.po`
- **Purpose:** Localization for process-termination runner and its config UI.
- **Important symbols/config:** SIGTERM/SIGKILL actions, trigger word `kill`, sort options (`CPU usage`, inverted, none).
- **Dependencies:** `killrunner.cpp`, `killrunner_config.cpp`, `killrunner_config.ui`.
- **Integration role:** Exposes process-kill workflow via KRunner.
- **Risks:** Medium due to destructive action context; wording must clearly distinguish gentle vs force kill.
- **Study notes:** Validate imperative strings and that trigger-word settings are unambiguous.

### `sources/desktop/plasma-workspace/po/ug/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (local, network, internet paths).
- **Important symbols/config:** Actions “Open/Launch with/Go to/Send email”.
- **Dependencies:** `locationrunner.cpp`.
- **Integration role:** General path/URL/email intent handling in KRunner.
- **Risks:** Low; ambiguity between open/launch/go could affect user expectations.
- **Study notes:** Ensure verb choices map cleanly to resulting action types.

### `sources/desktop/plasma-workspace/po/ug/plasma_runner_placesrunner.po`
- **Purpose:** Localization for file-manager “Places” runner keyword and descriptions.
- **Important symbols/config:** Trigger `places`, list and match behavior.
- **Dependencies:** `placesrunner.cpp`.
- **Integration role:** Integrates KRunner with Dolphin/KIO places locations.
- **Risks:** Low; keyword discoverability is primary.
- **Study notes:** Confirm “places” translation remains recognizable to users familiar with Plasma UI labels.

### `sources/desktop/plasma-workspace/po/ug/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** Query pattern `:q:` and action “Open Containing Folder”.
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** Supports quick reopening/navigation of recent files through KRunner.
- **Risks:** Low.
- **Study notes:** Verify consistency with same label used in notifications/libkicker/wallpaper files.

### `sources/desktop/plasma-workspace/po/ug/plasma_runner_services.po`
- **Purpose:** Localization for application/service search runner.
- **Important symbols/config:** Jump-list formatting `%1 - %2`, app name/description query matching `:q:`.
- **Dependencies:** `servicerunner.cpp`.
- **Integration role:** Main application discovery path in KRunner.
- **Risks:** Low; formatting and separator semantics matter for readability.
- **Study notes:** Confirm `%1 - %2` order makes sense in Uyghur for action/app composition.

### `sources/desktop/plasma-workspace/po/ug/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control runner commands and trigger keywords.
- **Important symbols/config:** Multi-keyword semicolon lists (`logout`, `shutdown`, `restart`, `lock`, etc.), command labels.
- **Dependencies:** `sessionrunner.cpp`.
- **Integration role:** Enables command-style power/session operations via KRunner.
- **Risks:** Medium: keyword tokenization is strict; malformed separators/whitespace can break triggers.
- **Study notes:** Verify every keyword list keeps semicolon-separated format and includes expected Uyghur aliases.

### `sources/desktop/plasma-workspace/po/ug/plasma_runner_shell.po`
- **Purpose:** Localization for shell-command runner.
- **Important symbols/config:** “Run in Terminal Window”, “Run %1”, shell syntax description with `:q:`.
- **Dependencies:** `shellrunner.cpp`.
- **Integration role:** Command execution entrypoint from KRunner.
- **Risks:** Medium safety UX risk; execution wording must be clear and intentional.
- **Study notes:** Ensure imperative/action strings are concise and consistent with terminal terminology used elsewhere.

### `sources/desktop/plasma-workspace/po/ug/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcuts runner (including DuckDuckGo bang syntax/private search variants).
- **Important symbols/config:** Template `Search %1 for %2`, query `:q:`, private/incognito alternatives.
- **Dependencies:** `webshortcutrunner.cpp`.
- **Integration role:** Web search routing from KRunner to browser engines.
- **Risks:** Low-medium; placeholder order critical for engine/query readability.
- **Study notes:** Check `%1/%2` ordering in RTL context and verify private/incognito distinction.

### `sources/desktop/plasma-workspace/po/ug/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization for image wallpaper plugin, slideshow config, CLI wallpaper apply tool, and file-item action plugin.
- **Important symbols/config:** Fill/position modes, dynamic wallpaper switching criteria, slideshow ordering/timing, folder/image management, CLI errors (`invalid fill mode`, filename quote issue), desktop/lockscreen/both actions.
- **Dependencies:** QML UI under `imagepackage` and `slideshowpackage`, C++ tools (`plasma-apply-wallpaperimage.cpp`, `imagebackend.cpp`, `wallpaperfileitemaction.cpp`).
- **Integration role:** End-to-end wallpaper selection, slideshow behavior, and external “Set as Wallpaper” actions.
- **Risks:** High surface area; placeholder-heavy diagnostics and technical strings can regress easily. Also mixed legacy obsolete entries create maintenance noise.
- **Study notes:** Prioritize command-line error/output strings, dynamic wallpaper mode descriptions, and action labels shared with file manager context menus.

### `sources/desktop/plasma-workspace/po/ug/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt when accessing protected devices.
- **Important symbols/config:** Single active prompt with `%1` device/resource name.
- **Dependencies:** `soliduiserver.cpp`.
- **Integration role:** Appears during device access authentication flows.
- **Risks:** Low volume but high usability impact; prompt clarity affects user trust and successful device access.
- **Study notes:** Confirm `%1` placement and password-request politeness/clarity in Uyghur.

