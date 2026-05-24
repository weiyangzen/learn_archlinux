# Research: sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012711-e6d4737a960d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/be/kfontinst.po`
- Purpose: Belarusian localization for KDE font management stack (`kfontinst`) including installer, viewer, printer, KCM, KIO, and font preview components.
- Important symbols/configuration: Rich use of `msgctxt`, HTML/kuit strings, and Belarusian plural forms (`nplurals=4`) for counts like duplicate fonts and batch actions.
- Dependencies: Tied to strings from `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, and `viewpart/*`.
- Integration role: Provides user-facing text across font install/move/delete/enable flows, Unicode block/script names, and error reporting.
- Risks: Very large surface area increases drift risk when upstream adds/changes strings; some legacy `#~` and fuzzy history shows ongoing churn.
- Study notes: Prioritize QA on destructive actions (delete/move/enable/disable prompts), backend error messages, and plural correctness in high-count operations.

### `sources/desktop/plasma-workspace/po/be/kio_applications.po`
- Purpose: Belarusian strings for the `applications:/` KIO worker.
- Important symbols/configuration: Minimal catalog (`Applications`, `Programs`, unknown folder error); standard 4-form plural header present though not used.
- Dependencies: `kio_applications.cpp`.
- Integration role: Labels virtual application folders in file dialogs and file managers.
- Risks: Small file but any untranslated key is highly visible in navigation.
- Study notes: Watch for naming consistency between “Applications” and “Programs” in Belarusian UI conventions.

### `sources/desktop/plasma-workspace/po/be/kio_desktop.po`
- Purpose: Belarusian localization for `desktop:/` KIO worker.
- Important symbols/configuration: Single primary label (`Desktop Folder`) with standard PO metadata/plural header.
- Dependencies: `kio_desktop.cpp`.
- Integration role: Names desktop virtual location in KIO-enabled tools.
- Risks: Low complexity; breakage would be immediately visible because it is a core location label.
- Study notes: Confirm terminology alignment with the rest of Plasma (“працоўны стол” usage).

### `sources/desktop/plasma-workspace/po/be/klipper.po`
- Purpose: Belarusian localization for Klipper clipboard manager (classic UI + QML popup).
- Important symbols/configuration: Mix of config/KCFG text, action-pattern dialogs, command placeholders (`%s`, `%0..%9`), and new QR/star/history-filter UI strings.
- Dependencies: `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, and `declarative/qml/*`.
- Integration role: Drives configuration UX, clipboard action automation, and popup interaction text.
- Risks: Several new entries appear untranslated/fuzzy (e.g., star/filter/QR copy-status), causing English fallback in recent features.
- Study notes: Validate translation coverage in QML pages and plural/tooltip phrasing around history counts and timeouts.

### `sources/desktop/plasma-workspace/po/be/krdb.po`
- Purpose: Belarusian translation for KRDB-generated comment header text.
- Important symbols/configuration: Contains formatted multi-line comment template with `%1` substitution.
- Dependencies: `krdb.cpp`.
- Integration role: Localizes generated config/comment preamble shown in produced files.
- Risks: Minimal functional risk; formatting/newline fidelity matters.
- Study notes: Keep line breaks and comment markers exactly intact.

### `sources/desktop/plasma-workspace/po/be/krunner.po`
- Purpose: Belarusian localization for KRunner executable and main QML UI.
- Important symbols/configuration: CLI option strings (`-c`, plugin filtering/listing), search placeholder variants, and config/pin actions.
- Dependencies: `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- Integration role: Covers both terminal help output and interactive runner interface text.
- Risks: Plugin-related strings and command-line descriptions must stay precise to avoid user confusion.
- Study notes: Check Belarusian wording for “plugin” and the semantics of “replace existing instance”.

### `sources/desktop/plasma-workspace/po/be/ksmserver.po`
- Purpose: Belarusian localization for session manager (`ksmserver`) startup/logout/resource warnings.
- Important symbols/configuration: Status/notification texts for session exit and resource exhaustion, with `%1` executable lists.
- Dependencies: `logout.cpp`, `main.cpp`, `server.cpp`.
- Integration role: Communicates session lifecycle and failure modes at critical system moments.
- Risks: Error wording quality is high-stakes; mistranslation can hinder troubleshooting.
- Study notes: Verify clarity of “resource exhaustion” notifications and app-developer reporting guidance.

### `sources/desktop/plasma-workspace/po/be/libkicker.po`
- Purpose: Belarusian strings for launcher/menu models (`libkicker`) used by app launchers.
- Important symbols/configuration: Actions for pinning, hiding, recents, “forget” operations, and power/session entries.
- Dependencies: `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`.
- Integration role: Supplies menu labels and contextual actions in Kickoff/Application Dashboard style menus.
- Risks: Some new strings look untranslated/fuzzy (e.g., Places/Folders variants), causing mixed-language menus.
- Study notes: Review consistency between “recent/often used” and “forget” actions across apps/files/folders/places.

### `sources/desktop/plasma-workspace/po/be/libkmpris.po`
- Purpose: Belarusian localization for global media control shortcut names.
- Important symbols/configuration: Shortcut titles for play/pause/next/previous/stop/volume and seek ±5s/±30s.
- Dependencies: `kded/mprisservice.cpp`.
- Integration role: Names actions in shortcut settings and UI surfaces exposing media controls.
- Risks: Newly added seek strings are marked fuzzy; unclear phrasing can mislead users.
- Study notes: Normalize verb style across “playback”, “seek forward/backward”, and volume actions.

### `sources/desktop/plasma-workspace/po/be/libkworkspace.po`
- Purpose: Belarusian strings for display/session labeling in workspace support library.
- Important symbols/configuration: Session location formats (`TTY`, remote X login, `%1 (%2)` composition).
- Dependencies: `kdisplaymanager.cpp`.
- Integration role: Labels sessions/users in login/session-switch contexts.
- Risks: Context-sensitive formats must preserve placeholders and punctuation.
- Study notes: Validate grammar when `%1/%2` are usernames vs session type/location.

### `sources/desktop/plasma-workspace/po/be/libnotificationmanager.po`
- Purpose: Belarusian localization for notification/job backend models.
- Important symbols/configuration: Transfer progress pluralization patterns and unread-notification summary strings.
- Dependencies: `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel*.cpp`, `notifications.cpp`.
- Integration role: Feeds text shown by notifications applet and job progress UIs.
- Risks: Some critical new strings are empty (unread summary/button), producing missing or fallback text.
- Study notes: Prioritize completion of `Unread Notification(s)` block and verify file/item plural forms in progress messages.

### `sources/desktop/plasma-workspace/po/be/oom_notifier.po`
- Purpose: Belarusian localization for OOM-kill notifier module.
- Important symbols/configuration: Distinguishes app vs background service termination messages and includes restart action.
- Dependencies: `module.cpp`.
- Integration role: Explains low-memory kills to users and offers recovery action.
- Risks: Message clarity is essential; users need actionable guidance under stress.
- Study notes: Ensure command placeholder formatting remains clear and safe (`<command>%1</command>`).

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.activitybar.po`
- Purpose: Belarusian strings for Activities bar applet.
- Important symbols/configuration: Activity switch action text and context menu entries.
- Dependencies: `qml/main.qml`.
- Integration role: Labels quick activity switching UI in panel.
- Risks: Low complexity; errors directly affect navigation affordance.
- Study notes: Keep “activity/room” terminology consistent with broader Belarusian Plasma vocabulary.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.analogclock.po`
- Purpose: Belarusian localization for Analog Clock applet configuration and tooltip.
- Important symbols/configuration: Appearance options for seconds hand/time zone and tooltip with `%1/%2` date-time.
- Dependencies: `qml/config*.qml`, `qml/main.qml`.
- Integration role: Provides settings text and hover info for analog clock widget.
- Risks: Small file; inconsistency with digital clock terminology may confuse users.
- Study notes: Confirm “seconds hand” and “time zone” phrasing matches clock-related applets.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.appmenu.po`
- Purpose: Belarusian localization for global application menu applet.
- Important symbols/configuration: Search labels and behavior toggles (single-button/full menu/cross-screen menu display).
- Dependencies: `appmenumodel.cpp`, `qml/configGeneral.qml`, `qml/MenuDelegate.qml`.
- Integration role: Controls menu widget text for appmenu-based workflows.
- Risks: One newer option appears untranslated (“different screens”), causing partial English UI.
- Study notes: Verify wording of multi-screen behavior to avoid ambiguity.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.calendar.po`
- Purpose: Belarusian strings for standalone calendar applet config.
- Important symbols/configuration: Week-number and compact-icon display options.
- Dependencies: `qml/configGeneral.qml`.
- Integration role: Localizes calendar settings panel and icon-info behavior.
- Risks: Limited scope; mismatch with digital clock calendar settings could create UX inconsistency.
- Study notes: Cross-check identical option names with digital clock translations.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.cameraindicator.po`
- Purpose: Belarusian localization for camera-usage indicator applet.
- Important symbols/configuration: Camera states (`Active/Idle/Error/...`) and plural tooltip for cameras in use.
- Dependencies: `qml/main.qml`, `qml/FullRepresentation.qml`.
- Integration role: Provides privacy-status text in tray/popup.
- Risks: State labels must be unambiguous; this is privacy/security-adjacent UI.
- Study notes: Validate plural forms for camera count and status-state consistency.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.clipboard.po`
- Purpose: Belarusian strings for Clipboard applet shell (separate from Klipper core).
- Important symbols/configuration: Basic labels for contents-empty state, clear history, and configure action.
- Dependencies: `qml/main.qml`.
- Integration role: Localizes panel widget wrapper around clipboard manager.
- Risks: Low complexity; divergence from Klipper naming can feel inconsistent.
- Study notes: Keep “Configure Clipboard…” aligned with Klipper configuration phrasing.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.devicenotifier.po`
- Purpose: Belarusian localization for removable-device notifier applet and actions.
- Important symbols/configuration: Mount/eject/remove/repair/check actions, device status/error explanations, busy-app lists, and state text in QML.
- Dependencies: `actions/*.cpp`, `messageinfo.cpp`, `qml/*.qml`.
- Integration role: Drives user messaging for storage lifecycle and filesystem health.
- Risks: Multiple new/fuzzy/empty entries (repair/check-related) can degrade critical recovery workflows.
- Study notes: Prioritize translation completeness for repair/error paths and authorization failures.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.digitalclock.po`
- Purpose: Belarusian localization for Digital Clock applet, calendar/events popup, and timezone management.
- Important symbols/configuration: Extensive config options (time/date format, text style, timezone list), tooltip/help text, and offset-from-local phrases.
- Dependencies: `qml/*`, `plugin/clipboardmenu.cpp`, `plugin/timezonemodel.cpp`.
- Integration role: Covers one of the most frequently visible panel widgets and its settings.
- Risks: Several new strings are untranslated/empty (later/earlier offsets, missing-timezone warnings, some buttons), causing visible fallback gaps.
- Study notes: QA high-priority paths: tooltip, timezone switching, DND-like tips, and dynamic offset phrases with plurals/placeholders.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.icon.po`
- Purpose: Belarusian localization for Icon widget applet.
- Important symbols/configuration: File-operation error messages and context actions (`Properties`, `Open Containing Folder`).
- Dependencies: `iconapplet.cpp`, `qml/main.qml`.
- Integration role: Localizes desktop/panel icon widget interactions and diagnostics.
- Risks: Path placeholder handling (`%1/%2`) must remain exact in failure messages.
- Study notes: Validate consistency with file manager wording for “properties” and containing folder.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.lock_logout.po`
- Purpose: Belarusian strings for lock/logout actions applet.
- Important symbols/configuration: Action labels/descriptions in `data.js` for lock, switch user, shutdown, restart, logout, sleep, hibernate.
- Dependencies: `ConfigGeneral.qml`, `data.js`.
- Integration role: Supplies quick session/power actions in panel widgets.
- Risks: Some newer strings are untranslated/fuzzy (`Unavailable`, casing/punctuation variants), causing mixed UI.
- Study notes: Harmonize action capitalization and ellipsis usage with systementry/libkicker equivalents.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.manageinputmethod.po`
- Purpose: Belarusian localization for virtual keyboard/input-method management applet.
- Important symbols/configuration: Status modes (unavailable/disabled/visible) and visibility policy toggles.
- Dependencies: `qml/main.qml`.
- Integration role: Text for controlling on-screen keyboard behavior from tray/panel.
- Risks: New policy strings (non-mouse/all devices) need clarity to avoid misconfiguration.
- Study notes: Review translations for nuanced behavior differences between “show on non-mouse input” and “all input devices”.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.mediacontroller.po`
- Purpose: Belarusian localization for media controller applet UI.
- Important symbols/configuration: Transport controls, shuffle/repeat, playback-rate display/menu, player selection.
- Dependencies: `main.qml`, `ExpandedRepresentation.qml`, `AlbumArtStackView.qml`.
- Integration role: Presents per-player control text in panel and expanded popup.
- Risks: Some newer playback-rate strings are empty/fuzzy, weakening discoverability of speed features.
- Study notes: Ensure consistent terminology with `libkmpris` shortcut names.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.notifications.po`
- Purpose: Belarusian localization for notifications applet UI and job-progress presentation.
- Important symbols/configuration: Action buttons, relative-time labels, job stats/speed chart text, DND scheduling strings, and global shortcut OSD messages.
- Dependencies: `components/*.qml`, `main.qml`, `fileinfo.cpp`, `filemenu.cpp`, `globalshortcuts.cpp`.
- Integration role: Front-end localization layered on top of libnotificationmanager backend messages.
- Risks: Some new strings are fuzzy/untranslated (active notifications, view/speed labels), causing partial English in high-visibility UI.
- Study notes: Cross-check consistency with `libnotificationmanager.po` and validate plural/time-shortening correctness.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.systemmonitor.po`
- Purpose: Belarusian localization for System Monitor widget shell/config.
- Important symbols/configuration: Applet title, sensor display format `%1: %2`, and action to open full monitor.
- Dependencies: `package/contents/config/*.qml`, `package/contents/ui/main.qml`.
- Integration role: Labels compact sensor widget and bridge action to full app.
- Risks: Low risk; placeholder format must be preserved.
- Study notes: Keep terminology aligned with standalone System Monitor app translations.

### `sources/desktop/plasma-workspace/po/be/plasma_applet_org.kde.plasma.systemtray.po`
- Purpose: Belarusian localization for System Tray container and configuration UI.
- Important symbols/configuration: Visibility modes, category labels, icon size/spacing/direction controls, warnings about disabling core tray items.
- Dependencies: `qml/*.qml`.
- Integration role: Governs wording of tray behavior and entry management across panel/popup.
- Risks: Many new cautionary/help strings are untranslated, which is risky because these texts prevent misconfiguration.
- Study notes: Prioritize translating risk/disclaimer blocks and visibility-mode descriptions for safe user decisions.

### `sources/desktop/plasma-workspace/po/be/plasma_containmentactions_applauncher.po`
- Purpose: Belarusian strings for containment action plugin that launches applications.
- Important symbols/configuration: Single checkbox option (“show applications by name”) and plugin config title.
- Dependencies: `config.ui`, `launch.cpp`.
- Integration role: Localizes right-click/desktop action plugin settings.
- Risks: Very small scope; low maintenance cost.
- Study notes: Confirm plugin name phrasing matches other containmentaction modules.

### `sources/desktop/plasma-workspace/po/be/plasma_containmentactions_contextmenu.po`
- Purpose: Belarusian localization for desktop/panel context-menu containment action plugin.
- Important symbols/configuration: Entries for KRunner, terminal, lock/logout, display config, separators, and wallpaper actions.
- Dependencies: `menu.cpp`.
- Integration role: Defines default contextual actions shown on containment right-click.
- Risks: Action naming consistency matters with equivalent entries elsewhere (KRunner, lock screen, logout).
- Study notes: Keep imperative style uniform across command-like menu entries.

### `sources/desktop/plasma-workspace/po/be/plasma_containmentactions_switchwindow.po`
- Purpose: Belarusian strings for “switch window” containment action plugin.
- Important symbols/configuration: List/submenu/current-desktop display modes and labels for all desktops/windows.
- Dependencies: `config.ui`, `switch.cpp`.
- Integration role: Localizes window-switch context action behavior options.
- Risks: Low complexity; terminology around desktop scope must remain precise.
- Study notes: Validate that “desktop” wording matches other workspace modules.

### `sources/desktop/plasma-workspace/po/be/plasma_interactiveconsole.po`
- Purpose: Belarusian localization for Plasma interactive scripting console.
- Important symbols/configuration: Mode switches (`Plasma`/`KWin`), template/load/use workflow, open/save script file dialogs, execution/runtime output.
- Dependencies: `interactiveconsole.cpp`.
- Integration role: Localizes developer-facing scripting/debugging tool inside Plasma workspace.
- Risks: Technical terms and error messages must stay exact for troubleshooting.
- Study notes: Check consistency of scripting terminology (“script”, “runtime”, “output”) with other KDE dev tools.

