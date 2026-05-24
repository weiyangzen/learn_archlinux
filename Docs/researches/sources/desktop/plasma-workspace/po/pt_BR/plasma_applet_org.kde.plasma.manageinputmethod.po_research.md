# Research: sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012954-a93d9349dbf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/pt_BR/kfontinst.po`
- **Purpose:** Brazilian Portuguese localization for KDE Font Installer stack (`apps/*`, `kcmfontinst/*`, `kio/KioFonts`, `lib/FcEngine`, `viewpart/*`).
- **Important symbols/config:** Covers install scope prompts (personal vs system), duplicate scan UX, font job lifecycle states (`Installing`, `Moving`, `Disabling`), backend/daemon errors, and large Unicode block/script labels.
- **Dependencies/integration:** Tightly bound to font-management modules, KIO fonts protocol, fontconfig-facing engine text, and font viewer UI. Placeholders (`%1`, `%2`), plurals, and rich text (`<p>`, `<i>`, `<qt>`) are heavily used.
- **Risks:** Very large catalog increases placeholder/plural mismatch risk; mixed terminology for “backend/infraestrutura” and some wording can drift from technical meaning; old obsolete entries (`#~`) suggest legacy churn.
- **Study notes:** Prioritize QA on destructive actions (delete/move/enable/disable), backend failure strings, and long HTML-formatted messages that can break layout or meaning if malformed.

### `sources/desktop/plasma-workspace/po/pt_BR/kio_applications.po`
- **Purpose:** pt_BR strings for the `applications:/` KIO worker.
- **Important symbols/config:** Minimal set: folder labels (`Applications`, `Programs`) and error (`Unknown application folder`).
- **Dependencies/integration:** Used by `kio_applications.cpp` when exposing app menus/filesystem-like views.
- **Risks:** Very old PO revision vs newer POT indicates likely untranslated/fuzzy additions in future updates.

### `sources/desktop/plasma-workspace/po/pt_BR/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO worker.
- **Important symbols/config:** Single visible string: `Desktop Folder`.
- **Dependencies/integration:** Consumed by `kio_desktop.cpp` when presenting desktop virtual folder.
- **Risks:** Stale translation metadata; low surface area but easy to overlook during sync.

### `sources/desktop/plasma-workspace/po/pt_BR/klipper.po`
- **Purpose:** Full pt_BR translation for Klipper daemon/applet (clipboard history, actions, regex commands, QML UI, config schema).
- **Important symbols/config:** `klipper.kcfg` options for history retention, sync selection/clipboard, image handling, action popup timing, regex action engine placeholders (`%s`, `%0..%9`).
- **Dependencies/integration:** Integrates C++ dialogs, QML pages, shortcut actions, and config backend; rich `kde-kuit` markup and contextual msgctxt are common.
- **Risks:** Complex behavior text can desync from actual UX; many security-sensitive command/action descriptions must preserve exact meaning; old `#~` blocks show frequent feature evolution.
- **Study notes:** Validate tooltip/help accuracy for selection vs clipboard semantics and output-handling modes (`Ignore`, `Replace`, `Add`).

### `sources/desktop/plasma-workspace/po/pt_BR/krdb.po`
- **Purpose:** Localization for `krdb` generated header text.
- **Important symbols/config:** Only template comment text `# created by KDE Plasma, %1`.
- **Dependencies/integration:** Used during X resource/db generation output.
- **Risks:** Very small file; main risk is formatting placeholder integrity.

### `sources/desktop/plasma-workspace/po/pt_BR/krunner.po`
- **Purpose:** pt_BR translation for KRunner executable and main QML UI.
- **Important symbols/config:** CLI options (`-c` clipboard query, replace instance, plugin filtering/listing), search placeholders, pin/keep-open actions.
- **Dependencies/integration:** Binds `main.cpp` command-line behavior and `qml/RunCommand.qml` interaction strings.
- **Risks:** CLI help must match real flags exactly; mistranslation can mislead scripting/automation users.

### `sources/desktop/plasma-workspace/po/pt_BR/ksecretprompter.po`
- **Purpose:** Localization for wallet/password prompt service.
- **Important symbols/config:** Unlock/create wallet titles and authentication prompts with `<resource>%1</resource>`.
- **Dependencies/integration:** Used by `ksecretprompter` service and `main.cpp` app metadata.
- **Risks:** Security-critical prompts; wording clarity directly affects user trust and phishing resistance.

### `sources/desktop/plasma-workspace/po/pt_BR/ksmserver.po`
- **Purpose:** Translation for Plasma session manager (`ksmserver`) startup/logout/session restore flows.
- **Important symbols/config:** Access checks (`No write/read access`), startup failure diagnostics, restore/remote/lockscreen options, resource-exhaustion notifications.
- **Dependencies/integration:** Connected to session lifecycle (`main.cpp`, `logout.cpp`, `server.cpp`) and XSMP behavior.
- **Risks:** Error-path strings are operationally important; mistranslation can obscure recovery steps.

### `sources/desktop/plasma-workspace/po/pt_BR/libkicker.po`
- **Purpose:** pt_BR strings for app launcher/menu backend models (`libkicker`).
- **Important symbols/config:** Context actions (pin, add to panel/desktop, uninstall addons), model categories (`Favorites`, `Recent Files`, `Power / Session`), system actions (`Lock`, `Sleep`, `Shut Down`).
- **Dependencies/integration:** Drives Kickoff/Kicker menu data models and action lists; consumed by launcher widgets.
- **Risks:** Terminology consistency across launcher/system actions is critical; mistranslating power/session items can cause destructive misclicks.

### `sources/desktop/plasma-workspace/po/pt_BR/libkmpris.po`
- **Purpose:** Localization for MPRIS global media control service shortcuts.
- **Important symbols/config:** Shortcut labels for play/pause, next/previous, seek ±5s/±30s, stop, volume up/down.
- **Dependencies/integration:** Bound to `kded/mprisservice.cpp` global shortcut category.
- **Risks:** Shortcut naming must stay concise and unambiguous for keybinding UI.

### `sources/desktop/plasma-workspace/po/pt_BR/libkworkspace.po`
- **Purpose:** pt_BR translation for workspace/session display-manager descriptors.
- **Important symbols/config:** Session labels (`TTY login`, `X login on %1`, `Unused`), composite formatting (`%1 (%2)`).
- **Dependencies/integration:** Used by `kdisplaymanager.cpp` when presenting active sessions.
- **Risks:** Older PO metadata; placeholder ordering must remain exact.

### `sources/desktop/plasma-workspace/po/pt_BR/libnotificationmanager.po`
- **Purpose:** Core notification/job-model localization for Plasma notification backend library.
- **Important symbols/config:** Transfer progress pluralization (`%2 of %1 files`), unexpected close message, Do Not Disturb unread summary.
- **Dependencies/integration:** Shared by notification UI consumers and job progress reporting layers.
- **Risks:** High plural/placeholder density; errors propagate to multiple applets.

### `sources/desktop/plasma-workspace/po/pt_BR/oom_notifier.po`
- **Purpose:** Translation for low-memory/OOM kill notifier.
- **Important symbols/config:** Title (`Memory Shortage Avoided`), user app vs background service kill notices, restart action.
- **Dependencies/integration:** Consumed by OOM notifier module (`module.cpp`).
- **Risks:** Needs clear causality (“kernel terminated due to low memory”); weak phrasing can misattribute blame.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Localization for Activity Bar applet.
- **Important symbols/config:** Activity switching action, context menu entries to open/configure activity manager.
- **Dependencies/integration:** QML-only strings tied to activity management shell components.
- **Risks:** Low complexity; ensure accelerator markers (`&`) remain appropriate.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** pt_BR strings for Analog Clock applet and config.
- **Important symbols/config:** Appearance section, show seconds/time zone toggles, tooltip date-time sentence.
- **Dependencies/integration:** QML config and main tooltip rendering.
- **Risks:** Older translation date; potential missing newer options from updated POT.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global app menu widget.
- **Important symbols/config:** Search field labels, single-button mode, full menu visibility, cross-screen menus.
- **Dependencies/integration:** `appmenumodel.cpp` + QML config/delegate.
- **Risks:** UX-sensitive wording for menu behavior toggles.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Translation for standalone calendar applet config.
- **Important symbols/config:** Week number toggles, compact icon mode (day-of-month vs week number), calendar version.
- **Dependencies/integration:** QML config pages.
- **Risks:** Very old PO revision compared to recent POT; likely outdated coverage.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Localization for camera usage/privacy indicator applet.
- **Important symbols/config:** Device state labels (`Active`, `Idle`, `Error`, etc.), tooltip plural for active cameras.
- **Dependencies/integration:** QML representation of camera status service.
- **Risks:** Status terminology should stay precise to avoid privacy misunderstanding.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Lightweight applet-level clipboard strings (distinct from full Klipper catalog).
- **Important symbols/config:** Main title, empty state, clear history, open clipboard config.
- **Dependencies/integration:** QML wrapper applet around clipboard backend.
- **Risks:** Feature split between this file and `klipper.po` can cause duplicate/uneven terminology.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Translation for removable-device notifier UI/actions.
- **Important symbols/config:** Mount/eject/remove/check/repair actions, authorization errors, busy-device diagnostics, grouped views (removable/non-removable/all).
- **Dependencies/integration:** C++ action/message logic + QML device list/status components.
- **Risks:** Safety-critical wording (“don’t unplug yet”, “safely remove”) must be exact; plural app-blocker lists are easy to break.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Major localization set for digital clock/calendar popup, time zone management, tooltip, formatting options.
- **Important symbols/config:** Time/date format controls (12/24/regional/custom), timezone display modes, DND-like warnings for missing timezone, event/calendar integration, clipboard conversions.
- **Dependencies/integration:** Extensive QML config + plugin helpers (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Risks:** Very large and dynamic string set; formatting docs links and date/time placeholders are fragile; mistranslation can misconfigure regional/time behavior.
- **Study notes:** Verify consistency between “switch displayed timezone” vs “systemwide timezone” to prevent user confusion.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for desktop icon applet internals.
- **Important symbols/config:** File operation failures, open containing folder, properties title.
- **Dependencies/integration:** `iconapplet.cpp` and QML context menu.
- **Risks:** Old translation date; error text should preserve source/destination semantics.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Strings for lock/logout quick-action applet.
- **Important symbols/config:** Action catalog from `data.js` (lock, switch user, shut down, restart, log out, sleep, hibernate) and availability state.
- **Dependencies/integration:** Config QML + action metadata consumed by shell UI.
- **Risks:** Power/session verbs must match system-level dialogs to avoid accidental shutdown/logout.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Localization for virtual keyboard/input method tray applet.
- **Important symbols/config:** States (`unavailable`, `disabled`, `visible`), display policies (non-mouse input vs all devices), settings launcher.
- **Dependencies/integration:** QML applet tied to virtual keyboard service/settings module.
- **Risks:** Terminology around enable/visibility/policy can be confused if not consistent.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** pt_BR strings for media controller applet UI.
- **Important symbols/config:** Playback controls, rate menus, shuffle/repeat, player auto-select, compact tooltip interactions (middle-click/scroll).
- **Dependencies/integration:** QML expanded/compact representations backed by MPRIS data.
- **Risks:** Control labels must map exactly to player state transitions; tooltip instructions are interaction-critical.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Full notification center applet localization (jobs + message notifications + DND).
- **Important symbols/config:** Reply/send actions, copy/select context menu, relative times, remaining-time counters, job details, DND scheduling presets, global shortcut OSD labels.
- **Dependencies/integration:** QML components + helper C++ (`filemenu.cpp`, `fileinfo.cpp`, `globalshortcuts.cpp`) + notification manager backend.
- **Risks:** High-density pluralization and short status strings (space-constrained); mistranslation impacts accessibility and user trust in job progress.
- **Study notes:** Check grammar in short forms (`%1 min ago`, `%1 h remaining`) and consistency with `libnotificationmanager.po`.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor plasmoid wrapper.
- **Important symbols/config:** Config tabs (`Appearance`, `%1 Details`, `Sensors Details`) and launcher action (`Open System Monitor…`).
- **Dependencies/integration:** QML package UI referencing system monitor app.
- **Risks:** Small set; low risk beyond placeholder integrity.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Large translation set for System Tray behavior/configuration.
- **Important symbols/config:** Per-entry visibility policies, risk warnings for disabling tray icons/clipboard/notifications, panel icon size/spacing/direction, hidden-items popup semantics.
- **Dependencies/integration:** QML config and tray popup UI; interacts with many hosted applets/services.
- **Risks:** Configuration text has behavioral caveats and warnings; mistranslation may cause data loss/confusing disablement; many context-specific labels must stay short.
- **Study notes:** Prioritize QA on cautionary `kde-kuit` messages and directional/layout labels.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for containment action plugin that launches apps.
- **Important symbols/config:** Config toggle `Show applications by name`; plugin config dialog title.
- **Dependencies/integration:** `config.ui` + `launch.cpp` plugin integration into containment actions.
- **Risks:** Minimal; mostly UI clarity.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_containmentactions_contextmenu.po`
- **Purpose:** Translation for desktop/context-menu containment actions plugin.
- **Important symbols/config:** Actions for KRunner, terminal, lock screen, logout screen, display config, separators/wallpaper/other-actions placeholders.
- **Dependencies/integration:** `menu.cpp` constructing contextual action menu.
- **Risks:** Action naming consistency with other Plasma components is important.

### `sources/desktop/plasma-workspace/po/pt_BR/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for containment action plugin that lists/switches windows.
- **Important symbols/config:** Display mode radio options (all windows, per-desktop submenu, current desktop only), plugin config title, `Windows` and `All Desktops` labels.
- **Dependencies/integration:** `config.ui` + `switch.cpp` action provider.
- **Risks:** Very old PO revision; potential mismatch with newer behavior/options in recent POT.

