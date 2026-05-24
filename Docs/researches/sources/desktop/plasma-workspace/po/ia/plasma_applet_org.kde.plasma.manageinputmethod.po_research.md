# Research: sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012834-9b276ed34132`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ia/kfontinst.po`
- **Purpose:** Interlingua localization for KDE Font Installer stack (`apps/*`, `kcmfontinst/*`, `kio/KioFonts`, `lib/Fc*`, `viewpart/*`), covering install/move/enable/disable/print/preview/duplicate-scan flows.
- **Important symbols/config:** Heavy use of `%1/%2` placeholders, plurals (`msgid_plural`), and `msgctxt` for disambiguation (e.g., alphabet samples, unicode category labels, UI actions).
- **Dependencies/integration:** Tied to font management UI + backend/daemon error reporting and KIO font protocol messages.
- **Risks/study notes:** Very large surface area; placeholder/plural mistakes are high impact. Contains many obsolete entries (`#~`) and some punctuation/spacing inconsistencies that merit QA.

### `sources/desktop/plasma-workspace/po/ia/kio_applications.po`
- **Purpose:** Localization for KIO “applications:/” virtual location.
- **Important symbols/config:** Small set: “Applications/Programs”, “Unknown application folder”.
- **Dependencies/integration:** Maps to `kio_applications.cpp` labels/errors.
- **Risks/study notes:** `PO-Revision-Date` (2014) is far older than POT date, so translation freshness risk.

### `sources/desktop/plasma-workspace/po/ia/kio_desktop.po`
- **Purpose:** Localization for KIO desktop folder label.
- **Important symbols/config:** Single visible string (“Desktop Folder”).
- **Dependencies/integration:** `kio_desktop.cpp` display name.
- **Risks/study notes:** Minimal risk due to tiny scope; revision is old (2019).

### `sources/desktop/plasma-workspace/po/ia/klipper.po`
- **Purpose:** Interlingua localization for Klipper clipboard manager (C++ dialogs + QML UI + kcfg settings).
- **Important symbols/config:** Extensive config/help text, action-pattern/regexp UX, command placeholders (`%s`, `%0..%9`), menu actions, history management, barcode page.
- **Dependencies/integration:** `configdialog.cpp`, `editactiondialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, `declarative/qml/*`.
- **Risks/study notes:** Long explanatory strings and XML/KUIT markup are error-prone. Review for typos and mistranslations in critical UX text.

### `sources/desktop/plasma-workspace/po/ia/krdb.po`
- **Purpose:** Localization for KRDB-generated header comments.
- **Important symbols/config:** Template comment block with `%1`.
- **Dependencies/integration:** `krdb.cpp` output text for generated config files.
- **Risks/study notes:** Very small scope; mostly harmless if imperfect.

### `sources/desktop/plasma-workspace/po/ia/krunner.po`
- **Purpose:** Localization for KRunner app metadata, CLI flags, and run dialog QML labels.
- **Important symbols/config:** Command-line option descriptions (`-c`, plugin filtering/listing), query placeholder text, “Configure/Pin/Recent Queries”.
- **Dependencies/integration:** `main.cpp`, `qml/RunCommand.qml`.
- **Risks/study notes:** `PO-Revision-Date` (2023) predates POT (2026); newer strings may be untranslated in full file outside excerpt.

### `sources/desktop/plasma-workspace/po/ia/ksecretprompter.po`
- **Purpose:** Localization for wallet unlock/create password prompt service.
- **Important symbols/config:** Security-sensitive prompts with `<resource>%1</resource>`, instance replacement option.
- **Dependencies/integration:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Risks/study notes:** New file (2026) and concise; ensure auth wording is clear to avoid user confusion.

### `sources/desktop/plasma-workspace/po/ia/ksmserver.po`
- **Purpose:** Localization for session manager startup errors, logout status, and session resource exhaustion notifications.
- **Important symbols/config:** Critical diagnostics (“No read/write access”, “Session is exiting”), `%1` executable lists in notifications.
- **Dependencies/integration:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Risks/study notes:** Operationally important strings; mistranslation can hinder troubleshooting. Large obsolete block indicates legacy churn.

### `sources/desktop/plasma-workspace/po/ia/libkicker.po`
- **Purpose:** Localization for launcher/menu models (favorites, recent usage, system actions, app actions).
- **Important symbols/config:** Menu actions (“Pin to Task Manager”, “Forget All Files”, power/session commands).
- **Dependencies/integration:** `actionlist.cpp`, `rootmodel.cpp`, `recentusagemodel.cpp`, `systementry.cpp`.
- **Risks/study notes:** Frequent UX strings; consistency with other Plasma modules (Logout/Shutdown naming) is important.

### `sources/desktop/plasma-workspace/po/ia/libkmpris.po`
- **Purpose:** Localization for global media-control shortcut names.
- **Important symbols/config:** Play/pause/next/prev/seek ±5s/±30s/volume shortcuts.
- **Dependencies/integration:** `kded/mprisservice.cpp`.
- **Risks/study notes:** Short labels but high visibility in shortcut settings.

### `sources/desktop/plasma-workspace/po/ia/libkworkspace.po`
- **Purpose:** Localization for display manager session descriptors.
- **Important symbols/config:** TTY/X login labels, session formatting `%1 (%2)`.
- **Dependencies/integration:** `kdisplaymanager.cpp`.
- **Risks/study notes:** Old revision (2021); verify terminology for modern session types.

### `sources/desktop/plasma-workspace/po/ia/libnotificationmanager.po`
- **Purpose:** Core notification/job text localization (copy/move progress, unread summary).
- **Important symbols/config:** Multiple pluralized progress formats (`%2 of %1 files` etc.), notification rollups.
- **Dependencies/integration:** `job_p.cpp`, `jobsmodel*`, `notifications.cpp`.
- **Risks/study notes:** Plural/placeholders must be exact; formatting mistakes can break progress readability.

### `sources/desktop/plasma-workspace/po/ia/oom_notifier.po`
- **Purpose:** Localization for low-memory kill notifications and restart action.
- **Important symbols/config:** Kernel-terminated app/service warnings with `<command>%1</command>`.
- **Dependencies/integration:** `module.cpp`.
- **Risks/study notes:** User guidance quality matters; this is incident-response UX text.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity bar applet localization.
- **Important symbols/config:** Activity switching, activity manager/configure actions.
- **Dependencies/integration:** `qml/main.qml`.
- **Risks/study notes:** Minor string bug risk: translation for `Switch to activity %1` appears to have unmatched quote.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization (appearance options + tooltip).
- **Important symbols/config:** “Show seconds hand”, “Show time zone”, tooltip with time/date placeholders.
- **Dependencies/integration:** `qml/configGeneral.qml`, `qml/main.qml`.
- **Risks/study notes:** Small stable module; old revision (2022).

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Application menu applet localization.
- **Important symbols/config:** Search labels, single-button/full-menu options, multi-screen behavior.
- **Dependencies/integration:** `appmenumodel.cpp`, `qml/configGeneral.qml`, `qml/MenuDelegate.qml`.
- **Risks/study notes:** Newer translations present (2026); check typos in some translated strings.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet config localization.
- **Important symbols/config:** Week number display, compact icon mode (day vs week number).
- **Dependencies/integration:** `qml/configGeneral.qml`.
- **Risks/study notes:** Old revision (2020) vs newer POT; likely incomplete freshness.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera usage indicator applet localization.
- **Important symbols/config:** Device status states (Active/Idle/Error/Creating/Suspended/Unknown), plural tooltip for camera count.
- **Dependencies/integration:** `qml/main.qml`, `qml/FullRepresentation.qml`.
- **Risks/study notes:** Privacy-sensitive wording; keep state terms crisp.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Clipboard applet shell localization.
- **Important symbols/config:** Empty state, clear history, configure action.
- **Dependencies/integration:** `qml/main.qml`.
- **Risks/study notes:** Small wrapper around Klipper; old revision date suggests potential drift.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Device notifier applet localization for mount/eject/repair flows.
- **Important symbols/config:** Action verbs, authorization and busy-device errors, status text during checking/repairing/transfers.
- **Dependencies/integration:** `actions/*.cpp`, `messageinfo.cpp`, `qml/*`.
- **Risks/study notes:** High operational impact; inconsistent or incorrect wording can cause unsafe device removal behavior.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Digital clock/calendar applet localization including extensive config panels.
- **Important symbols/config:** Time/date format options, timezone switching, DND-style timezone warnings, clipboard exports, event panel.
- **Dependencies/integration:** Many QML config files + plugin helpers.
- **Risks/study notes:** Very large and option-heavy; ensure placeholder consistency and avoid regressions in specialized tooltip text.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget/local file launcher applet localization.
- **Important symbols/config:** File-copy/create failure errors, properties/open-containing-folder actions.
- **Dependencies/integration:** `iconapplet.cpp`, `qml/main.qml`.
- **Risks/study notes:** Small but includes filesystem error messages; clarity matters.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/logout applet localization for session/power actions.
- **Important symbols/config:** Action catalog in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate).
- **Dependencies/integration:** `ConfigGeneral.qml`, `data.js`.
- **Risks/study notes:** Ensure consistent terms with `ksmserver/libkicker` to reduce user confusion.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard management applet localization.
- **Important symbols/config:** States (unavailable/disabled/visible), show policies, settings link.
- **Dependencies/integration:** `qml/main.qml`.
- **Risks/study notes:** New/current translations (2026-05); low drift risk.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller applet localization (transport controls, playback speed, tooltips).
- **Important symbols/config:** Track controls, repeat/shuffle, player selection, rich tooltip instructions (middle-click/scroll).
- **Dependencies/integration:** `ExpandedRepresentation.qml`, `main.qml`.
- **Risks/study notes:** UX text is concise but interaction hints must stay accurate with behavior.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Notification center applet localization (notifications + jobs UI).
- **Important symbols/config:** Reply actions, job details/progress/plurals, DND durations, global shortcut labels, history clearing.
- **Dependencies/integration:** `components/*.qml`, `filemenu.cpp`, `globalshortcuts.cpp`, `main.qml`.
- **Risks/study notes:** Large dynamic UI surface; placeholder order/plurals and concise “short” strings are critical.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** System monitor widget localization.
- **Important symbols/config:** Appearance/details pages, sensor summary labels, “Open System Monitor”.
- **Dependencies/integration:** `package/contents/config/*`, `package/contents/ui/main.qml`.
- **Risks/study notes:** Small, stable; mostly naming consistency.

### `sources/desktop/plasma-workspace/po/ia/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** System tray applet localization including entry visibility policies and layout settings.
- **Important symbols/config:** Per-entry visibility modes, icon size/spacing/direction, warnings about disabling clipboard/notifications icons.
- **Dependencies/integration:** `qml/ConfigGeneral.qml`, `ExpandedRepresentation.qml`, hidden-items grid.
- **Risks/study notes:** Contains policy/warning text with behavioral implications; maintain precise caution wording.

### `sources/desktop/plasma-workspace/po/ia/plasma_containmentactions_applauncher.po`
- **Purpose:** Containment action plugin localization for app launcher behavior.
- **Important symbols/config:** “Show applications by name”, plugin config title.
- **Dependencies/integration:** `config.ui`, `launch.cpp`.
- **Risks/study notes:** Tiny scope; low risk.

### `sources/desktop/plasma-workspace/po/ia/plasma_containmentactions_contextmenu.po`
- **Purpose:** Desktop context-menu containment action localization.
- **Important symbols/config:** Actions like Show KRunner, Open Terminal, Lock Screen, Logout Screen, Display Configuration; synthetic entries (`[Separator]`, `[Other Actions]`).
- **Dependencies/integration:** `menu.cpp`.
- **Risks/study notes:** Action naming should match global Plasma terminology.

### `sources/desktop/plasma-workspace/po/ia/plasma_containmentactions_switchwindow.po`
- **Purpose:** Window-switch containment action plugin localization.
- **Important symbols/config:** Mode options (all windows list, submenu per desktop, current desktop only), “All Desktops”, plugin config title.
- **Dependencies/integration:** `config.ui`, `switch.cpp`.
- **Risks/study notes:** Very old revision (2017) vs recent POT; likely stale and should be prioritized for refresh.

