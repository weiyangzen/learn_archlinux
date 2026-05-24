# Research: sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012938-819ffab61149`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/pl/kfontinst.po`
- **Purpose:** Polish localization for the KDE font management stack (installer, printer, viewer, KCM, KIO backend, font engine/viewpart Unicode browsing).
- **Important symbols/config:** Extensive pluralized entries (`msgid_plural`), UI/action labels (install/move/enable/disable), backend error mapping, Unicode block/script names, `Plural-Forms` for Polish.
- **Dependencies:** Tied to many modules via source refs: `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`.
- **Integration role:** Provides user-facing text for nearly all font workflows (personal/system scope, duplicate scan, printing, filtering, Unicode preview, backend failures).
- **Risks / study notes:** Very large surface area means high regression risk on source string churn; PO revision (`2024-04-13`) lags POT (`2026-01-08`); at least one likely semantic mistranslation in disable plural branch (`...disable...` translated as “włączyć” in one plural form).

### FILE: `sources/desktop/plasma-workspace/po/pl/kio_applications.po`
- **Purpose:** Polish strings for the `applications:/` KIO worker.
- **Important symbols/config:** Minimal keys: “Applications/Programs”, “Unknown application folder”.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Labels and error text shown when browsing application entries virtually.
- **Risks / study notes:** Very small file but stale revision (`2016`) vs POT (`2025`), so untranslated/new strings are likely elsewhere.

### FILE: `sources/desktop/plasma-workspace/po/pl/kio_desktop.po`
- **Purpose:** Polish localization for the desktop KIO worker.
- **Important symbols/config:** Single visible label: “Desktop Folder”.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Naming of desktop virtual folder in file dialogs/browsers.
- **Risks / study notes:** Old PO revision (`2017`) vs POT (`2025`); easy to overlook despite low string count.

### FILE: `sources/desktop/plasma-workspace/po/pl/klipper.po`
- **Purpose:** Polish localization for Klipper (clipboard manager), including config dialogs and QML UI.
- **Important symbols/config:** Rich config semantics from `klipper.kcfg` (history size, sync selection/clipboard, image handling, action popup timeout), command templating (`%s`, `%0..%9`), action/regex UX.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, `declarative/qml/*`, `klipper.kcfg`.
- **Integration role:** Defines most user-facing behavior explanations for clipboard history/actions and applet interactions (QR, edit, starred items, clear history).
- **Risks / study notes:** Broad UX-critical text; some legacy/fuzzy obsolete entries indicate historical churn; verify consistency between applet strings and core Klipper strings to avoid duplicate wording drift.

### FILE: `sources/desktop/plasma-workspace/po/pl/krdb.po`
- **Purpose:** Polish translation for KRDB-generated header comments (resource database/theme bridge text).
- **Important symbols/config:** Template comment lines with `%1` timestamp/version insertion.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** User-visible only in generated config/comment files, but important for diagnostics.
- **Risks / study notes:** Tiny footprint; mostly stable; obsolete block shows removed guidance text about GTK color override.

### FILE: `sources/desktop/plasma-workspace/po/pl/krunner.po`
- **Purpose:** Polish localization for KRunner executable and QML shell.
- **Important symbols/config:** CLI options (`-c`, plugin filtering/listing), plugin listing header, query placeholder variants, “pin/keep open/configure”.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** Bridges command-line invocation and interactive search UI text.
- **Risks / study notes:** PO revision (`2023`) lags POT (`2026`); check for missing new shortcuts/actions introduced after recent KRunner UI changes.

### FILE: `sources/desktop/plasma-workspace/po/pl/ksecretprompter.po`
- **Purpose:** Polish strings for wallet/password prompt service.
- **Important symbols/config:** Unlock/create wallet prompts; app metadata (author/description); replace-instance switch.
- **Dependencies:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Integration role:** Security-sensitive authentication dialogs (KWallet-related flow).
- **Risks / study notes:** Newer file (2026) and close to POT; high trust wording should remain precise to avoid confusing auth prompts.

### FILE: `sources/desktop/plasma-workspace/po/pl/ksmserver.po`
- **Purpose:** Polish localization for Plasma session manager (startup, logout, restoration/resource warnings).
- **Important symbols/config:** Startup permission diagnostics, CLI options (restore session, remote, locked mode, no lock screen support), notifications about session resource exhaustion.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** Core session lifecycle messaging and failure reporting.
- **Risks / study notes:** Critical-path text for startup failures; ensure terminology consistency (“session/posiedzenie”) across system components.

### FILE: `sources/desktop/plasma-workspace/po/pl/libkicker.po`
- **Purpose:** Polish translations for launcher/menu models (`libkicker`) used by application launcher UIs.
- **Important symbols/config:** Context actions (pin, add to desktop/panel, edit app, recent usage forget actions), category roots (Favorites, Recent Files, Power/Session), system actions.
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `computermodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`, `systemmodel.cpp`.
- **Integration role:** Defines menu/navigation/action vocabulary across kickoff-like launchers.
- **Risks / study notes:** Large interaction surface; many behavior-specific strings (“Forget All X”) must remain semantically distinct to prevent destructive-action ambiguity.

### FILE: `sources/desktop/plasma-workspace/po/pl/libkmpris.po`
- **Purpose:** Polish strings for MPRIS media control service/global shortcuts.
- **Important symbols/config:** Shortcut names for play/pause/next/prev/seek ±5s/±30s/volume.
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** User-facing shortcut categories/titles in settings and OSD contexts.
- **Risks / study notes:** Compact file; verify verb style consistency (“odtwarzanie/wstrzymanie”) across media applets and shortcut settings.

### FILE: `sources/desktop/plasma-workspace/po/pl/libkworkspace.po`
- **Purpose:** Polish translations for display/session descriptions in workspace library.
- **Important symbols/config:** Session location labels (`TTY`, remote X, unused), formatted composites `%1: %2`, `%1 (%2)`.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Used in user/session switching and display manager related UI.
- **Risks / study notes:** Older PO (`2021`) vs POT (`2025`); placeholders must be preserved exactly due to formatted identity strings.

### FILE: `sources/desktop/plasma-workspace/po/pl/libnotificationmanager.po`
- **Purpose:** Polish localization for notification manager core, especially job/progress text.
- **Important symbols/config:** Plural-heavy progress strings (`n of m` files/items), unread notification summary, DND summary CTA.
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel.cpp`, `jobsmodel_p.cpp`, `notifications.cpp`.
- **Integration role:** Central wording for system notifications and transfer progress.
- **Risks / study notes:** Polish plural correctness is crucial here; many near-duplicate strings increase risk of subtle grammatical mismatch.

### FILE: `sources/desktop/plasma-workspace/po/pl/oom_notifier.po`
- **Purpose:** Polish strings for low-memory/OOM notifier module.
- **Important symbols/config:** Distinguishes app vs background service termination; restart action.
- **Dependencies:** `module.cpp`.
- **Integration role:** Communicates kernel-terminated process events and mitigation hinting.
- **Risks / study notes:** High user impact; wording should avoid panic while remaining explicit about process termination cause.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Polish localization for Activity Bar applet.
- **Important symbols/config:** Switch activity action, open manager, configure activities.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Activity switching and configuration entry points in panel UI.
- **Risks / study notes:** Small file; check accelerator/ellipsis conventions for consistency with other applets.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Polish strings for Analog Clock applet.
- **Important symbols/config:** Appearance/general options, seconds hand/time zone toggles, tooltip with current time/date.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Config and tooltip text for clock presentation.
- **Risks / study notes:** PO revision (`2022`) vs POT (`2026`) suggests potential drift in newer options.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Polish localization for global application menu applet.
- **Important symbols/config:** Search labels/placeholders, single-button mode, full menu toggle, cross-screen menu option, usage tip.
- **Dependencies:** `appmenumodel.cpp`, `qml/config*.qml`, `qml/MenuDelegate.qml`.
- **Integration role:** Controls discoverability and behavior labels for appmenu presentation.
- **Risks / study notes:** Recent PO update (2026) close to POT; lower freshness risk.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Polish strings for Calendar applet config.
- **Important symbols/config:** Week numbers, compact icon mode (day-of-month vs week number), calendar version.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`.
- **Integration role:** Configuration UX for calendar/clock compact display.
- **Risks / study notes:** Old revision (`2021`) vs POT (`2026`) implies likely missing/changed settings in newer builds.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Polish localization for camera activity indicator applet.
- **Important symbols/config:** Per-camera status labels (Active/Idle/Error/etc.), plural tooltip for number of active cameras.
- **Dependencies:** `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** Privacy/status signaling for camera use in system tray.
- **Risks / study notes:** State vocabulary should stay short/clear for compact UI; PO is older than POT.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Polish strings for Clipboard applet shell actions.
- **Important symbols/config:** Empty-state text, clear history, configure entry.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Thin applet wrapper around Klipper functionality.
- **Risks / study notes:** Limited active strings; many obsolete entries indicate features moved to shared Klipper QML/core and should be tracked there instead.

### FILE: `sources/desktop/plasma-workspace/po/pl/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Polish localization for Device Notifier applet and device actions.
- **Important symbols/config:** Mount/open/eject/safely remove/check/repair actions; busy-device diagnostics; auth failure messages; grouped device views.
- **Dependencies:** `actions/*.cpp`, `messageinfo.cpp`, `qml/DeviceItem.qml`, `qml/main.qml`, `qml/FullRepresentation.qml`.
- **Integration role:** Primary user messaging for removable storage lifecycle and errors.
- **Risks / study notes:** Safety-critical wording (“don’t unplug yet”, “safely remove”) must remain unambiguous; plural/app-list formatting in busy-device errors should be regression-tested.

