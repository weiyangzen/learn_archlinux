# Research: sources/desktop/plasma-workspace/po/gu/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012816-04bd973744ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/gu/klipper.po`
- **Purpose:** Gujarati localization for Klipper (clipboard manager), spanning config dialogs, action system, history UI, QML views, and `klipper.kcfg` option labels/tooltips.
- **Important symbols/config:** Heavy coverage of `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, and many `klipper.kcfg` keys (`SyncClipboards`, `IgnoreSelection`, `MaxClipItems`, `URLGrabberEnabled`, etc.). Also includes pluralized entries and `msgctxt` for UI disambiguation.
- **Dependencies/integration role:** Consumed by KDE i18n runtime for Klipper C++ and QML surfaces; directly affects settings UX and action-popup behavior descriptions.
- **Risks:** Many entries are `fuzzy` or untranslated (`msgstr ""`), while `POT-Creation-Date` is 2026 but `PO-Revision-Date` is 2009; high risk of stale wording and partially English UI in Gujarati.
- **Study notes:** Prioritize untranslated explanatory tooltips and action/history strings first; verify plural handling (`%v entry/entries`, seconds) and context-specific terms (selection vs clipboard semantics).

## `sources/desktop/plasma-workspace/po/gu/krdb.po`
- **Purpose:** Gujarati translation for KRDB strings related to Plasma-generated config headers.
- **Important symbols/config:** Minimal active catalog; key string in `krdb.cpp:262` (“# created by KDE Plasma, %1”).
- **Dependencies/integration role:** Used when Plasma writes/exports theme/color-related config fragments (historically GTK interop comments).
- **Risks:** Very small catalog but current active string untranslated; old revision date vs newer POT can cause mixed-language comments.
- **Study notes:** Check whether obsolete multi-line guidance should be restored/reworded in current architecture.

## `sources/desktop/plasma-workspace/po/gu/ksmserver.po`
- **Purpose:** Gujarati localization for Plasma session manager (`ksmserver`) startup/logout/status/error messaging.
- **Important symbols/config:** `main.cpp` startup diagnostics (read/write access, Plasma unable to start), `logout.cpp`, and `server.cpp` resource exhaustion/restoration-failure notifications.
- **Dependencies/integration role:** Integrated with session lifecycle, XSMP messaging, and user-facing startup/shutdown notifications.
- **Risks:** Several critical runtime errors/status strings are untranslated; old localization base may not reflect current Plasma terminology.
- **Study notes:** Verify operational messages first (startup failure, resource exhaustion) since they are high-impact during incident states.

## `sources/desktop/plasma-workspace/po/gu/libkworkspace.po`
- **Purpose:** Gujarati strings for `libkworkspace` display/session labeling.
- **Important symbols/config:** `kdisplaymanager.cpp` labels for TTY login, remote X login, session/location formatting.
- **Dependencies/integration role:** Appears in session chooser/display manager context where concise labels are required.
- **Risks:** Mostly translated, but some entries marked `fuzzy`; punctuation/ellipsis-style context may drift from upstream UI style.
- **Study notes:** Confirm context markers like “user: …” and location templates are preserved exactly.

## `sources/desktop/plasma-workspace/po/gu/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Gujarati localization for Analog Clock applet config and tooltip text.
- **Important symbols/config:** `configGeneral.qml` toggles (`Show seconds hand`, `Show time zone`) and `main.qml` tooltip (“Current time/date…”).
- **Dependencies/integration role:** Used in applet settings panel and hover tooltip rendering.
- **Risks:** New tooltip remains untranslated; older legacy strings kept as obsolete may cause terminology inconsistency.
- **Study notes:** Ensure concise clock-related terminology and preserve `%1/%2` placeholders in tooltip.

## `sources/desktop/plasma-workspace/po/gu/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Gujarati localization for device notifier applet actions, status, and error flows.
- **Important symbols/config:** C++ actions (`Mount`, `Eject`, `Safely remove`, repair/check actions), `messageinfo.cpp` authorization/error diagnostics, and QML list/status text.
- **Dependencies/integration role:** Bridges Solid/UDisks device operations and Plasma applet UI feedback.
- **Risks:** Many new safety/error strings are untranslated or fuzzy; high UX risk during mount/unmount failures and permission denials.
- **Study notes:** Prioritize translations for authorization errors, “busy device” diagnostics, and transfer-in-progress warnings.

## `sources/desktop/plasma-workspace/po/gu/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Gujarati strings for lock/logout applet actions (lock, switch user, shutdown, restart, sleep/hibernate).
- **Important symbols/config:** `data.js` action labels + descriptions; `ConfigGeneral.qml` includes “Unavailable”.
- **Dependencies/integration role:** Feeds power/session action launcher UI.
- **Risks:** Some core actions now untranslated (shutdown/restart/logout), producing mixed-language critical power menu.
- **Study notes:** Keep imperative action labels short and consistent with session runner/ksmserver vocabulary.

## `sources/desktop/plasma-workspace/po/gu/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Gujarati localization for notifications/jobs applet (history, DND, job progress, reply UI).
- **Important symbols/config:** Extensive QML component strings (`HeadingButtons`, `JobDetails`, `FullRepresentation`, `main.qml`), plus file context menu C++ (`filemenu.cpp`, `fileinfo.cpp`) and global shortcuts.
- **Dependencies/integration role:** Core notification center UX, transfer jobs, quick actions, and DND states.
- **Risks:** Large number of untranslated strings and plurals; high visibility and high chance of inconsistent mixed UI.
- **Study notes:** Validate plural forms for files/folders/items and time-abbrev forms (`min`, `h`, `s`) to avoid grammatical errors.

## `sources/desktop/plasma-workspace/po/gu/plasma_containmentactions_contextmenu.po`
- **Purpose:** Gujarati localization for desktop context-menu containment action plugin.
- **Important symbols/config:** Menu entries such as `Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, `Display Configuration`.
- **Dependencies/integration role:** Integrated into Plasma containment right-click menu action set.
- **Risks:** Several key commands untranslated/fuzzy, reducing discoverability of system actions.
- **Study notes:** Keep plugin-prefixed contexts intact (`plasma_containmentactions_contextmenu`) to avoid collisions.

## `sources/desktop/plasma-workspace/po/gu/plasma_containmentactions_switchwindow.po`
- **Purpose:** Gujarati strings for switch-window containment action configuration and menu labels.
- **Important symbols/config:** `config.ui` radio-button behavior modes; `switch.cpp` menu labels (`Windows`, `All Desktops`).
- **Dependencies/integration role:** Controls window-list organization behavior from desktop actions.
- **Risks:** Mostly translated but fuzzy marks suggest potential stale terms.
- **Study notes:** Verify desktop/window terminology consistency with KWin and task manager language.

## `sources/desktop/plasma-workspace/po/gu/plasma_runner_bookmarksrunner.po`
- **Purpose:** Gujarati localization for KRunner bookmarks runner.
- **Important symbols/config:** Trigger keyword `bookmarks`, help text for listing/matching browser bookmarks.
- **Dependencies/integration role:** KRunner plugin metadata + result descriptions.
- **Risks:** Small file; limited risk, but duplicated keyword entries should remain identical for trigger reliability.
- **Study notes:** Confirm `:q:` placeholder semantics are preserved in Gujarati copy.

## `sources/desktop/plasma-workspace/po/gu/plasma_runner_kill.po`
- **Purpose:** Gujarati strings for KRunner “kill applications” plugin and its config UI.
- **Important symbols/config:** Actions `Send SIGTERM/SIGKILL`, trigger word `kill`, sorting options in `killrunner_config.cpp/ui`.
- **Dependencies/integration role:** KRunner process termination workflow + plugin settings module.
- **Risks:** Mostly translated; some technical strings may need modernization (“terminate” vs “kill”), and `Process ID` currently empty.
- **Study notes:** Ensure signal names remain untranslated literals while user-facing explanations stay clear.

## `sources/desktop/plasma-workspace/po/gu/plasma_runner_locations.po`
- **Purpose:** Gujarati localization for location/path runner (files, network locations, URLs).
- **Important symbols/config:** Actions `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`.
- **Dependencies/integration role:** KRunner location discovery and action rendering.
- **Risks:** One newer action (“Send email to %1”) untranslated; otherwise legacy translations may still hold.
- **Study notes:** Validate action verb consistency across file/open runners.

## `sources/desktop/plasma-workspace/po/gu/plasma_runner_placesrunner.po`
- **Purpose:** Gujarati strings for KRunner Places runner.
- **Important symbols/config:** Keyword `places`; list/find descriptions.
- **Dependencies/integration role:** Integrates with file manager “Places” data sources.
- **Risks:** Low complexity; mostly complete.
- **Study notes:** Keep keyword translation aligned with expected runner command behavior.

## `sources/desktop/plasma-workspace/po/gu/plasma_runner_recentdocuments.po`
- **Purpose:** Gujarati localization for recent documents runner.
- **Important symbols/config:** Descriptive matcher text and `Open Containing Folder`.
- **Dependencies/integration role:** KRunner recent-documents integration with file actions.
- **Risks:** “Open Containing Folder” untranslated; mixed language in result actions.
- **Study notes:** Check consistency with same phrase in notifications/wallpaper files.

## `sources/desktop/plasma-workspace/po/gu/plasma_runner_services.po`
- **Purpose:** Gujarati strings for application/services runner.
- **Important symbols/config:** Result format `%1 - %2` for jump-list action + app; search description string.
- **Dependencies/integration role:** KRunner app/service search and action launch.
- **Risks:** Format string untranslated; must preserve ordering and punctuation for action/app pairing.
- **Study notes:** Verify Gujarati rendering remains readable when `%1` is localized action text.

## `sources/desktop/plasma-workspace/po/gu/plasma_runner_sessions.po`
- **Purpose:** Gujarati localization for session-control KRunner commands (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** Keyword lists in `msgctxt` (semicolon-separated, no spaces around semicolons), command labels and descriptions.
- **Dependencies/integration role:** Command-trigger matching in KRunner for power/session operations.
- **Risks:** Fuzzy keyword entries are high-risk: malformed translations can break discoverability/trigger matching.
- **Study notes:** Preserve exact delimiter format and avoid adding whitespace in keyword lists.

## `sources/desktop/plasma-workspace/po/gu/plasma_runner_shell.po`
- **Purpose:** Gujarati strings for shell command runner.
- **Important symbols/config:** `Run in Terminal Window`, matcher description using shell syntax, `Run %1`.
- **Dependencies/integration role:** KRunner command execution surface.
- **Risks:** Minor; one key menu string fuzzy.
- **Study notes:** Ensure wording distinguishes command discovery vs execution action.

## `sources/desktop/plasma-workspace/po/gu/plasma_runner_webshortcuts.po`
- **Purpose:** Gujarati localization for web shortcuts runner (including DuckDuckGo bang and private/incognito actions).
- **Important symbols/config:** `Search %1 for %2`, provider description, private/incognito variants.
- **Dependencies/integration role:** KRunner web query dispatch and browser action variants.
- **Risks:** Newer privacy-related actions untranslated; could reduce clarity for security-conscious usage.
- **Study notes:** Preserve quoted provider `%1` and query placeholder `:q:` semantics.

## `sources/desktop/plasma-workspace/po/gu/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Gujarati localization for image wallpaper plugin UI, slideshow controls, CLI tool messaging, and file manager action plugin.
- **Important symbols/config:** QML config (`Positioning`, dynamic wallpaper switching modes, slideshow order/interval/folders), CLI `plasma-apply-wallpaperimage.cpp` errors/success, and context-menu “Set as Wallpaper” targets.
- **Dependencies/integration role:** Desktop wallpaper settings UX, automation CLI, and Dolphin/Nautilus-style file actions via plugin.
- **Risks:** Very large set with many untranslated modern strings; includes error-path text and option labels where incorrect translation can mislead configuration.
- **Study notes:** Focus on mode names (`Scaled and cropped`, day-night switching), interval plurals, and operational errors (invalid fill mode, file not found, DBus failures).

## `sources/desktop/plasma-workspace/po/gu/plasmashell.po`
- **Purpose:** Gujarati translation for core Plasma Shell runtime UI: banners, edit mode, OSD, panel actions, startup errors, shortcuts, and diagnostics.
- **Important symbols/config:** `desktopview.cpp` preview banner/version labeling, `main.cpp` startup flags/errors, `osd.cpp` status popups, `panelview.cpp` warnings, `shellcorona.cpp` desktop/panel actions.
- **Dependencies/integration role:** Central shell-level UX and system feedback; affects high-frequency global interactions.
- **Risks:** New file with recent revision but still mixed English strings (“Visit bugs.kde.org…”, debugger option text). Also version-specific hardcoded labels (`6.0 Dev/Alpha/Beta`) may age quickly.
- **Study notes:** Audit for untranslated English leftovers and ensure consistency with other Gujarati catalogs for shared actions (Lock, Restart, Configure).

## `sources/desktop/plasma-workspace/po/gu/soliduiserver.po`
- **Purpose:** Gujarati strings for Solid UI server prompts (device access/password).
- **Important symbols/config:** Main active string asks for password to access device/resource `%1`.
- **Dependencies/integration role:** Used in hardware/storage access authorization prompts within Plasma/Solid stack.
- **Risks:** Low volume; translation seems present, but obsolete entries indicate historical device-action dialog changes.
- **Study notes:** Confirm security prompt wording is clear and unambiguous in Gujarati.

