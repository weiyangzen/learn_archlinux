# Research: sources/desktop/plasma-workspace/po/kk/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012878-7171b9071f7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/kk/klipper.po`
- **Purpose:** Kazakh localization for Klipper (clipboard manager) UI across config dialogs, QML popup/history UI, action/command editors, and `klipper.kcfg` settings text.
- **Important symbols/config:** Strings map to `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, QML files, and config keys like `SyncClipboards`, `IgnoreSelection`, `MaxClipItems`, `URLGrabberEnabled`, `ReplayActionInHistory`.
- **Dependencies/integration role:** Bridges C++/QML i18n calls (`kde-format`, `kde-kuit-format`) and KConfig schema descriptions into localized UI/tooltip/help text.
- **Risks:** Many `#, fuzzy` and empty `msgstr` entries; `PO-Revision-Date` (2013) is far older than `POT-Creation-Date` (2026), so likely high untranslated/incorrect string surface.
- **Study notes:** Review changed clipboard semantics (selection vs clipboard sync, action popup behavior, QR code flows) first; these are UX-critical and verbose.

## `sources/desktop/plasma-workspace/po/kk/krdb.po`
- **Purpose:** Localization for `krdb` messages, mainly generated GTK/color-sync header text.
- **Important symbols/config:** Active string at `krdb.cpp:262` (“# created by KDE Plasma, %1…”); older longer guidance text is obsolete (`#~`).
- **Dependencies/integration role:** Used when Plasma writes config snippets for non-Qt/GTK theming interoperability.
- **Risks:** Very small file but stale translation metadata (2010 vs 2025 POT); comment/help text drift can confuse users about current settings location/naming.
- **Study notes:** Check whether legacy “KDE4/non-Qt applications” wording should be modernized if resurrected.

## `sources/desktop/plasma-workspace/po/kk/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (`ksmserver`) startup, logout, session restore, and resource exhaustion notifications.
- **Important symbols/config:** `logout.cpp`, `main.cpp`, `server.cpp` strings include install access errors, XSMP description, lock-screen support modes, and restoration-failure notifications.
- **Dependencies/integration role:** User-visible text for session lifecycle and failure diagnostics.
- **Risks:** New critical errors/status strings are untranslated; stale PO (2013) vs POT (2025) can degrade troubleshooting clarity.
- **Study notes:** Prioritize translating startup failure and resource-exhaustion notifications; they impact recoverability.

## `sources/desktop/plasma-workspace/po/kk/libkworkspace.po`
- **Purpose:** Localization for display/session labeling in `kdisplaymanager`.
- **Important symbols/config:** Context-heavy status labels: `%1: TTY login`, `Unused`, remote X login, composite session/location strings.
- **Dependencies/integration role:** Used by session/user display management UI where concise labels matter.
- **Risks:** Minor fuzzy markers; context strings (`msgctxt`) are punctuation-sensitive and easy to mistranslate.
- **Study notes:** Validate terminology consistency for TTY/X login and “Unused” across session-switcher surfaces.

## `sources/desktop/plasma-workspace/po/kk/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock applet configuration and tooltip text.
- **Important symbols/config:** `configGeneral.qml` options (“Show seconds hand”, “Show time zone”), tooltip template in `main.qml`.
- **Dependencies/integration role:** Drives settings labels in applet config UI and runtime hover text.
- **Risks:** Some new strings untranslated (`Current time/date` tooltip); stale 2013 translation.
- **Study notes:** Ensure time/date phrasing is natural and short; tooltip appears frequently.

## `sources/desktop/plasma-workspace/po/kk/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable device notifier actions, status, and errors.
- **Important symbols/config:** Action labels (`Mount`, `Eject`, `Safely remove`, `Try to Fix`), `messageinfo.cpp` authorization/busy/error states, QML device state text (`Checking…`, `Repairing…`, transfer warning).
- **Dependencies/integration role:** Integrates with Solid/UDisks workflows and device applet UI states.
- **Risks:** Many untranslated/fuzzy strings in safety-critical contexts (mount/unmount/repair/auth failures); pluralized app-list error message must be accurate.
- **Study notes:** Prioritize auth and data-safety strings (“don’t unplug yet”, busy/open files) to prevent user mistakes.

## `sources/desktop/plasma-workspace/po/kk/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for Lock/Logout applet actions and descriptions.
- **Important symbols/config:** `data.js` action catalog: Lock, Switch user, Shut down, Restart, Log out, Sleep, Hibernate, plus tooltip text.
- **Dependencies/integration role:** Provides quick-session-control labels in panel widget and config surface.
- **Risks:** Core action strings partially untranslated; ellipsis/punctuation modernized in source, older localized forms may be inconsistent.
- **Study notes:** Verify verb consistency with `ksmserver`/session runner terms to avoid conflicting phrasing.

## `sources/desktop/plasma-workspace/po/kk/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for notifications/jobs applet (history, DND, actions, transfer progress, reply UI).
- **Important symbols/config:** Extensive QML/C++ coverage: `FullRepresentation.qml`, `main.qml`, `components/*`, `filemenu.cpp`, `globalshortcuts.cpp`.
- **Dependencies/integration role:** Central text layer for notification service UX, job tracking, and DND scheduling.
- **Risks:** Large untranslated set including DND duration presets, action buttons, and status summaries; plural/short-format strings (`%1 min ago`, `%1%`) need careful localization.
- **Study notes:** Triage by frequency: tray tooltip/status, DND toggles, job controls, then deeper menu items.

## `sources/desktop/plasma-workspace/po/kk/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for system tray applet UI and configuration.
- **Important symbols/config:** Entry visibility modes, icon size/spacing/direction options, risk warning texts for disabling tray components, expanded popup controls.
- **Dependencies/integration role:** Used in panel tray config dialog and runtime expanded representation.
- **Risks:** Safety-warning strings are untranslated; incorrect localization could cause users to disable critical widgets (clipboard/notifications) unintentionally.
- **Study notes:** Keep warnings clear and non-technical; verify accessibility-related strings (`whatsthis`) remain descriptive.

## `sources/desktop/plasma-workspace/po/kk/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop containment context-menu actions.
- **Important symbols/config:** Actions include KRunner, terminal, lock screen, logout screen, display config, plugin configuration placeholders (`[Other Actions]`, `[Separator]`).
- **Dependencies/integration role:** Injected into right-click desktop/panel contextual menus.
- **Risks:** Some key actions untranslated/fuzzy; ambiguity between lock/logout labels can cause wrong action selection.
- **Study notes:** Confirm terminology matches lock/logout applet and session runner.

## `sources/desktop/plasma-workspace/po/kk/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for switch-window containment action and its config UI.
- **Important symbols/config:** `config.ui` modes (single list, submenu per desktop, current desktop only), `switch.cpp` labels (“Windows”, “All Desktops”).
- **Dependencies/integration role:** Controls how window lists are presented from containment actions.
- **Risks:** Mostly translated; fuzzy tags indicate potential drift in plugin/config naming.
- **Study notes:** Validate desktop-related terminology consistency with workspace/session strings.

## `sources/desktop/plasma-workspace/po/kk/plasma_runner_bookmarksrunner.po`
- **Purpose:** Localization for KRunner bookmarks plugin queries and descriptions.
- **Important symbols/config:** Trigger keyword `bookmarks`; descriptions for listing/finding browser bookmarks.
- **Dependencies/integration role:** Appears in KRunner help/intents and query matching hints.
- **Risks:** Duplicate keyword contexts (general vs konqueror) need consistent translation; old metadata.
- **Study notes:** Ensure command/help text stays concise for runner UX.

## `sources/desktop/plasma-workspace/po/kk/plasma_runner_calculatorrunner.po`
- **Purpose:** Localization for calculator runner actions/help.
- **Important symbols/config:** “Copy to Clipboard”, expression operator list (includes `!`), “Approximation”, prompt to enter math function.
- **Dependencies/integration role:** KRunner computational query UX and result actions.
- **Risks:** Newly added operators/function prompts may be untranslated, reducing discoverability.
- **Study notes:** Confirm mathematical terminology and approximation warning clarity.

## `sources/desktop/plasma-workspace/po/kk/plasma_runner_kill.po`
- **Purpose:** Localization for process-kill runner and its config UI.
- **Important symbols/config:** Actions (`SIGTERM`, `SIGKILL`), trigger word (`kill`), sorting modes (`CPU usage`, inverted, none), config labels in `.ui`.
- **Dependencies/integration role:** KRunner administrative action plugin for terminating apps.
- **Risks:** Sensitive operation; mistranslation of signals/terminate wording can lead to accidental hard kills.
- **Study notes:** Keep distinction between graceful terminate and force kill explicit.

## `sources/desktop/plasma-workspace/po/kk/plasma_runner_locations.po`
- **Purpose:** Localization for location/path runner (files, dirs, URLs, email targets).
- **Important symbols/config:** Action verbs: Open, Launch with app, Go to, Send email.
- **Dependencies/integration role:** KRunner path/location intent resolution.
- **Risks:** Minimal but action verb nuance matters (open vs launch vs navigate).
- **Study notes:** Ensure `%1` placeholder placement remains natural in Kazakh.

## `sources/desktop/plasma-workspace/po/kk/plasma_runner_placesrunner.po`
- **Purpose:** Localization for “places” runner (file manager locations).
- **Important symbols/config:** Trigger `places`; list/find descriptions.
- **Dependencies/integration role:** Integrates KRunner with file manager bookmarks/places.
- **Risks:** Translation typo quality (“қіру”) may need cleanup.
- **Study notes:** Short keyword strings should align with user search habits.

## `sources/desktop/plasma-workspace/po/kk/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for recent-documents runner.
- **Important symbols/config:** “Open Containing Folder” action and query description.
- **Dependencies/integration role:** KRunner access to recently used documents.
- **Risks:** New action untranslated; otherwise small surface.
- **Study notes:** Keep “recent” semantics consistent with notifications/history language.

## `sources/desktop/plasma-workspace/po/kk/plasma_runner_services.po`
- **Purpose:** Localization for application/service runner search.
- **Important symbols/config:** Jump-list result format `%1 - %2`; app name/description matching text.
- **Dependencies/integration role:** Core KRunner app-launch discovery path.
- **Risks:** Formatting string untranslated; must preserve placeholder order.
- **Study notes:** Check whether separator style should remain hyphen for readability.

## `sources/desktop/plasma-workspace/po/kk/plasma_runner_sessions.po`
- **Purpose:** Localization for session-control runner commands.
- **Important symbols/config:** Keyword lists (`logout;log out`, `shutdown;...`, `restart;reboot`, `lock;lock screen`, `save session`, `switch user`), action labels (Log Out, Shut Down, Restart, Lock, Save Session, Switch User).
- **Dependencies/integration role:** Maps typed runner commands to session/power operations.
- **Risks:** Keyword translation strategy is critical; altering expected command tokens can break discoverability.
- **Study notes:** Decide policy: keep command keywords in English for command compatibility, localize descriptions/UI labels.

## `sources/desktop/plasma-workspace/po/kk/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner.
- **Important symbols/config:** “Run in Terminal Window”, command-matching description, `Run %1`.
- **Dependencies/integration role:** KRunner execution pathway for shell commands.
- **Risks:** Typo/noise in legacy translation suggests quality drift; command execution wording should remain unambiguous.
- **Study notes:** Verify “terminal window” phrasing aligns with context-menu “Open Terminal”.

## `sources/desktop/plasma-workspace/po/kk/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcut runner (search providers, bang syntax, private/incognito variants).
- **Important symbols/config:** `Search %1 for %2`, provider query description, DuckDuckGo bang hint, private/incognito action variants.
- **Dependencies/integration role:** Bridges KRunner queries to browser search URLs.
- **Risks:** Newly added privacy-mode strings untranslated; subtle distinction private vs incognito may be lost.
- **Study notes:** Keep provider placeholders clear; preserve branded terms where appropriate.

## `sources/desktop/plasma-workspace/po/kk/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image wallpaper plugin, slideshow UI, CLI wallpaper apply tool, and file manager wallpaper actions.
- **Important symbols/config:** QML config options (positioning, dynamic switching modes, blur/background color, slideshow order/interval/folders), CLI diagnostics in `plasma-apply-wallpaperimage.cpp`, context actions (`Set as Wallpaper` Desktop/Lockscreen/Both).
- **Dependencies/integration role:** Touches desktop personalization stack across settings UI, command-line utility, and file item action plugin.
- **Risks:** Very large untranslated modern surface (dynamic wallpapers, fill mode validation, error messages); safety/error strings must be precise.
- **Study notes:** Prioritize command-line errors and irreversible actions (“Remove Wallpaper”, set lockscreen/desktop) before cosmetic strings.

## `sources/desktop/plasma-workspace/po/kk/soliduiserver.po`
- **Purpose:** Localization for Solid UI server prompts (device access password request).
- **Important symbols/config:** Primary active prompt at `soliduiserver.cpp:63`.
- **Dependencies/integration role:** Used in hardware/device access flows requiring authentication.
- **Risks:** Small file, low breadth; but authentication prompt must be clear and trusted.
- **Study notes:** Check consistency with device notifier authorization/error wording for a unified storage UX.

