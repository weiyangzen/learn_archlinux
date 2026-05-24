# Research: sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012875-bf622bcb6ed4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-workspace/po/ka/kfontinst.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/kfontinst.po)
- **Purpose / key symbols:** Georgian localization for KDE Font Installer stack (`apps/Installer`, `Printer`, `Viewer`, `kcmfontinst/*`, `kio/KioFonts`, `viewpart/*`), covering install scope prompts, duplicate scan UI, enable/disable/move/delete flows, print dialogs, and Unicode block/script names.
- **Dependencies / integration:** Tied to fontconfig/font backend daemon and KIO font ioslave messages; shared across standalone tools, KCM module, and font viewer part.
- **Risks / study notes:** Very high string volume with plurals, HTML/kuit markup, and technical style labels; good candidate for QA passes on plural correctness, terminology consistency, and malformed translated markup.

### [sources/desktop/plasma-workspace/po/ka/kio_applications.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/kio_applications.po)
- **Purpose / key symbols:** Translates `kio_applications.cpp` labels for the Applications virtual folder (`Applications`, `Programs`, unknown folder error).
- **Dependencies / integration:** Used by the `applications:/` KIO layer exposed in file dialogs and file managers.
- **Risks / study notes:** Small surface area; mainly verify noun consistency with other app-menu modules.

### [sources/desktop/plasma-workspace/po/ka/kio_desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/kio_desktop.po)
- **Purpose / key symbols:** Single key UI label for `Desktop Folder`.
- **Dependencies / integration:** Consumed by `kio_desktop.cpp` desktop virtual location handling.
- **Risks / study notes:** Low risk; keep wording aligned with Plasma shell’s desktop terminology.

### [sources/desktop/plasma-workspace/po/ka/klipper.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/klipper.po)
- **Purpose / key symbols:** Georgian localization for Klipper core + QML UI + config dialogs (`configdialog`, `editactiondialog`, `editcommanddialog`, `historymodel`, `klipper.kcfg`), including clipboard/selection sync policy, action regex rules, command output handling, and QR-code page texts.
- **Dependencies / integration:** Bridges C++ backend and QML applet; interacts with global shortcuts and KConfig (`klipper.kcfg`) options.
- **Risks / study notes:** Security-sensitive wording (user-defined command execution), many long explanatory tooltips and placeholders; validate markup placeholders (`%s`, `%0..%9`) and clipboard terminology consistency.

### [sources/desktop/plasma-workspace/po/ka/krdb.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/krdb.po)
- **Purpose / key symbols:** Localizes generated header comment for files created by Plasma (`# created by KDE Plasma, %1`).
- **Dependencies / integration:** Used by `krdb.cpp` when writing config/resource output.
- **Risks / study notes:** Minimal; verify format placeholder `%1` stays untouched.

### [sources/desktop/plasma-workspace/po/ka/krunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/krunner.po)
- **Purpose / key symbols:** KRunner app/UI localization for CLI flags (`--clipboard`, `--daemon`, plugin filtering/listing) and `RunCommand.qml` controls (search box, configure, pin/keep-open, recent queries).
- **Dependencies / integration:** Connects executable (`main.cpp`) and QML front-end behavior.
- **Risks / study notes:** Flag/argument descriptions must remain technically exact; check command-line help clarity and plugin terminology.

### [sources/desktop/plasma-workspace/po/ka/ksecretprompter.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/ksecretprompter.po)
- **Purpose / key symbols:** Prompts for wallet unlock/create (`Unlock Wallet`, `Create Wallet`) and service metadata.
- **Dependencies / integration:** Used by `ksecretprompter` service fronting wallet authentication UI.
- **Risks / study notes:** Security UX wording should be explicit and unambiguous; keep `<resource>%1</resource>` intact.

### [sources/desktop/plasma-workspace/po/ka/ksmserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/ksmserver.po)
- **Purpose / key symbols:** Session manager localization for startup checks, logout status, XSMP description, resource exhaustion notifications, and restore-failure warnings.
- **Dependencies / integration:** Backed by `main.cpp`, `logout.cpp`, and `server.cpp`; appears during login/session lifecycle.
- **Risks / study notes:** High impact operational messages; verify error tone/accuracy and executable/resource warnings.

### [sources/desktop/plasma-workspace/po/ka/libkicker.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/libkicker.po)
- **Purpose / key symbols:** Translates launcher/library models (`rootmodel`, `appsmodel`, `recentusagemodel`, `systementry`) for favorites, recents, app actions, and power/session commands.
- **Dependencies / integration:** Shared by Kickoff/Kicker-style menus and related applets.
- **Risks / study notes:** Many context-dependent labels (“Forget”, “Hide”, “Recent vs Often Used”); ensure consistent semantics across menu variants.

### [sources/desktop/plasma-workspace/po/ka/libkmpris.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/libkmpris.po)
- **Purpose / key symbols:** Global media shortcut category and action labels (play/pause/seek/volume).
- **Dependencies / integration:** From `kded/mprisservice.cpp`; integrates with Plasma global shortcut registry.
- **Risks / study notes:** Short labels must stay concise for shortcut UIs and OSD readability.

### [sources/desktop/plasma-workspace/po/ka/libkworkspace.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/libkworkspace.po)
- **Purpose / key symbols:** Session display formatting strings for TTY/X logins and location composition.
- **Dependencies / integration:** Used in `kdisplaymanager.cpp` session listing.
- **Risks / study notes:** `%1/%2` formatting context is critical; preserve concise status wording (“Unused”, remote host variants).

### [sources/desktop/plasma-workspace/po/ka/libnotificationmanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/libnotificationmanager.po)
- **Purpose / key symbols:** Backend notification/job text templates for copy progress and unread summary, plus “Show Notifications”.
- **Dependencies / integration:** Comes from `job_p.cpp`, `jobsmodel*`, `notifications.cpp`; consumed by notifications UI.
- **Risks / study notes:** Plural-heavy progress text with multiple counters/orderings; verify grammatical correctness and `%1/%2/%3` ordering.

### [sources/desktop/plasma-workspace/po/ka/oom_notifier.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/oom_notifier.po)
- **Purpose / key symbols:** OOM-kill notification texts and restart action.
- **Dependencies / integration:** `module.cpp` notifier module tied to Linux kernel OOM events.
- **Risks / study notes:** User guidance needs clarity and non-alarmist tone; preserve command/resource markup.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.activitybar.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.activitybar.po)
- **Purpose / key symbols:** Activity switch and activity-manager context actions.
- **Dependencies / integration:** QML activity bar applet menu/shortcut text.
- **Risks / study notes:** Low complexity; verify accelerator markers (`&`) and action phrasing.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.analogclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.analogclock.po)
- **Purpose / key symbols:** Analog clock config labels (seconds hand, timezone) and tooltip date/time sentence.
- **Dependencies / integration:** QML config and main clock tooltip.
- **Risks / study notes:** Keep compact tooltip format and punctuation natural.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.appmenu.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.appmenu.po)
- **Purpose / key symbols:** App menu search fields and appearance options (single button, full menu, multi-screen behavior).
- **Dependencies / integration:** `appmenumodel.cpp` + QML config/delegate.
- **Risks / study notes:** UI options are similar; check translation distinguishes each toggle clearly.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.calendar.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.calendar.po)
- **Purpose / key symbols:** Calendar applet general settings (week numbers, compact icon mode).
- **Dependencies / integration:** QML config pages.
- **Risks / study notes:** Ensure “compact version” choices map cleanly to icon behavior.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.cameraindicator.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.cameraindicator.po)
- **Purpose / key symbols:** Camera-in-use indicator status strings and tooltips.
- **Dependencies / integration:** QML representation for privacy/status reporting.
- **Risks / study notes:** Status vocabulary must remain short and clearly state active vs idle vs unavailable.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.clipboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.clipboard.po)
- **Purpose / key symbols:** Minimal clipboard applet labels (`Clipboard Contents`, empty state, clear history, configure).
- **Dependencies / integration:** QML wrapper around Klipper functionality.
- **Risks / study notes:** Align wording with `klipper.po` to avoid mixed terms for clipboard/history.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.devicenotifier.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.devicenotifier.po)
- **Purpose / key symbols:** Device notifier action/status/error strings for mount/open/eject/remove/check/repair flows.
- **Dependencies / integration:** C++ action/message layers plus QML device list UI and popup behavior.
- **Risks / study notes:** Safety-critical wording (“Don’t unplug yet”, authorization failures); validate short in-progress labels and plural app-blocker messages.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.digitalclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.digitalclock.po)
- **Purpose / key symbols:** Large digital clock localization: event list, timezone management, date/time formats, manual font style, clipboard export formats, missing-timezone warnings.
- **Dependencies / integration:** Multiple QML config pages + plugin helpers (`timezonemodel`, `clipboardmenu`) + tooltip/main views.
- **Risks / study notes:** High complexity with many option semantics and rich text links; verify format-option labels, timezone offset strings, and plural offsets (“hour(s) earlier/later”).

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.icon.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.icon.po)
- **Purpose / key symbols:** Icon widget operation/error strings (create folder, copy desktop file, open containing folder, properties).
- **Dependencies / integration:** `iconapplet.cpp` plus simple QML context menu.
- **Risks / study notes:** File-operation failure messages should remain explicit for troubleshooting.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.lock_logout.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.lock_logout.po)
- **Purpose / key symbols:** Lock/logout applet quick-action labels/descriptions (`Lock`, `Switch user`, `Shut down`, `Restart`, `Sleep`, `Hibernate`).
- **Dependencies / integration:** `data.js` action catalog and config shell.
- **Risks / study notes:** Action verbs must be unambiguous; keep consistency with `ksmserver`/`lookandfeel` power-session terms.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.manageinputmethod.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.manageinputmethod.po)
- **Purpose / key symbols:** Virtual keyboard state and policy labels (unavailable/disabled/visible/show-on-input modes).
- **Dependencies / integration:** QML input-method tray/plasmoid UI.
- **Risks / study notes:** Mode descriptions are close in meaning; check user can distinguish trigger policies.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.mediacontroller.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.mediacontroller.po)
- **Purpose / key symbols:** Media controller applet text for playback controls, rate, repeat/shuffle, player chooser, and tooltip interaction hints.
- **Dependencies / integration:** QML compact/expanded representations tied to MPRIS.
- **Risks / study notes:** Control labels must be short and action-oriented; verify play/pause context strings and multiline tooltip clarity.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.notifications.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.notifications.po)
- **Purpose / key symbols:** Full notifications plasmoid localization including actions, time-ago/remaining badges, job details/speeds, reply UI, DND scheduling, history actions, and global shortcut OSD text.
- **Dependencies / integration:** QML component set + C++ helpers (`filemenu`, `fileinfo`, `globalshortcuts`) + notification backend.
- **Risks / study notes:** Very plural/placeholder heavy and timing-sensitive; verify `%1/%2/%3` counters, short labels, and DND expiry phrasing.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.systemmonitor.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.systemmonitor.po)
- **Purpose / key symbols:** System monitor applet labels and config section names.
- **Dependencies / integration:** QML package config + launcher action to open full System Monitor.
- **Risks / study notes:** Low risk; ensure sensor label format `%1: %2` remains intact.

### [sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.systemtray.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_applet_org.kde.plasma.systemtray.po)
- **Purpose / key symbols:** System tray configuration and runtime strings: visibility policies, category headers, icon size/spacing/direction, risk warnings for disabling key tray items, popup navigation.
- **Dependencies / integration:** QML config and expanded tray representations.
- **Risks / study notes:** Many nuanced policy texts and warnings; ensure cautionary notes stay precise and non-misleading.

### [sources/desktop/plasma-workspace/po/ka/plasma_containmentactions_applauncher.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_containmentactions_applauncher.po)
- **Purpose / key symbols:** Containment action plugin config text (“Show applications by name”) and plugin configuration title.
- **Dependencies / integration:** `config.ui` + `launch.cpp` plugin action hook.
- **Risks / study notes:** Small scope; verify plugin naming consistency with launcher terminology.

### [sources/desktop/plasma-workspace/po/ka/plasma_containmentactions_contextmenu.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_containmentactions_contextmenu.po)
- **Purpose / key symbols:** Desktop context-menu action labels (KRunner, terminal, lock/logout, display config, separators/group labels).
- **Dependencies / integration:** `menu.cpp` containment action plugin.
- **Risks / study notes:** Context-sensitive action names should align with actual invoked dialogs/modules.

### [sources/desktop/plasma-workspace/po/ka/plasma_containmentactions_switchwindow.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_containmentactions_switchwindow.po)
- **Purpose / key symbols:** Window-switch containment action options (flat list, per-desktop submenu, current desktop only).
- **Dependencies / integration:** `config.ui` + `switch.cpp` plugin.
- **Risks / study notes:** Option wording must clearly differentiate scope across desktops.

### [sources/desktop/plasma-workspace/po/ka/plasma_interactiveconsole.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_interactiveconsole.po)
- **Purpose / key symbols:** Interactive scripting console UI strings (`Execute`, mode toggles Plasma/KWin, templates/load/save/output/runtime).
- **Dependencies / integration:** `interactiveconsole.cpp` scripting tool for shell/window-manager scripts.
- **Risks / study notes:** Error/load/save messages should remain actionable; keep technical terms intact.

### [sources/desktop/plasma-workspace/po/ka/plasma_lookandfeel_org.kde.lookandfeel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_lookandfeel_org.kde.lookandfeel.po)
- **Purpose / key symbols:** Look-and-feel package strings for logout/restart/shutdown countdowns, firmware/boot-loader notices, multi-user warnings, and splash tagline.
- **Dependencies / integration:** `contents/logout/Logout.qml` and `contents/splash/Splash.qml`.
- **Risks / study notes:** Countdown/plural correctness is critical; verify power-action labels match session-management modules.

### [sources/desktop/plasma-workspace/po/ka/plasma_runner_appstream.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_runner_appstream.po)
- **Purpose / key symbols:** KRunner AppStream runner descriptions and action (“Get %1…”).
- **Dependencies / integration:** `appstreamrunner.cpp` query-help text and result action.
- **Risks / study notes:** Query syntax hint `:q:` should remain understandable and unbroken.

### [sources/desktop/plasma-workspace/po/ka/plasma_runner_baloosearch.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_runner_baloosearch.po)
- **Purpose / key symbols:** Baloo file-search runner strings: runner name, open-containing-folder action, media/document category names.
- **Dependencies / integration:** `baloosearchrunner.cpp` integrates with KRunner search results.
- **Risks / study notes:** Category labels should stay plural/category-like for filter chips and grouped results.

### [sources/desktop/plasma-workspace/po/ka/plasma_runner_bookmarksrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_runner_bookmarksrunner.po)
- **Purpose / key symbols:** Bookmark runner help texts and keyword trigger (`bookmarks`).
- **Dependencies / integration:** `bookmarksrunner.cpp` query assistance in KRunner.
- **Risks / study notes:** Keep trigger-word and help sentence aligned to actual runner behavior.

### [sources/desktop/plasma-workspace/po/ka/plasma_runner_calculatorrunner.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/ka/plasma_runner_calculatorrunner.po)
- **Purpose / key symbols:** Calculator runner strings for expression support description, clipboard copy action, math function hint, and approximation label.
- **Dependencies / integration:** `calculatorrunner.cpp` result actions and help text.
- **Risks / study notes:** Operator list and approximation semantics should remain exact for user trust.

