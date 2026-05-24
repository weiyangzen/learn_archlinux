# Research: sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012749-7f4d5479f7e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/da/kfontinst.po`
- Purpose: Danish localization for the full KDE font-management stack (installer, printer, viewer, KCM module, KIO backend, font engine/viewpart).
- Important symbols/configuration: Covers high-surface UI and error flows from `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `lib/KfiConstants.h`, and Unicode block/script labels in `viewpart/*`; includes plural handling and many `msgctxt` disambiguations.
- Dependencies/integration role: Bridges user-visible strings across font install/move/delete/enable workflows, backend daemon failures, preview text presets, and Unicode inspection UI.
- Risks: Very large catalog with mixed-era strings increases drift risk; visible wording inconsistencies/typos can affect UX clarity; translation correctness is critical for destructive actions (delete/move/enable/disable confirmations).
- Study notes: Treat as a cross-module “string map” for font stack behavior and failure modes; deprecated `#~` history is useful for tracing feature evolution.

## `sources/desktop/plasma-workspace/po/da/kio_applications.po`
- Purpose: Danish strings for KIO `applications:/` browsing.
- Important symbols/configuration: Minimal keys from `kio_applications.cpp` (`Applications`, `Programs`, unknown folder error).
- Dependencies/integration role: Labels virtual folder views exposed by KIO.
- Risks: `PO-Revision-Date` is very old (2008) vs recent POT, so stale translation risk is high.
- Study notes: Small but foundational; verify runtime wording in app-launcher and file-dialog contexts.

## `sources/desktop/plasma-workspace/po/da/kio_desktop.po`
- Purpose: Danish localization for KIO desktop folder naming.
- Important symbols/configuration: Single key from `kio_desktop.cpp` (“Desktop Folder”).
- Dependencies/integration role: Appears in virtual desktop-folder access points.
- Risks: Old revision timestamp (2017) may lag terminology updates.
- Study notes: Low complexity; check consistency with broader desktop/folder vocabulary.

## `sources/desktop/plasma-workspace/po/da/klipper.po`
- Purpose: Danish localization for Klipper (clipboard manager), including classic C++ config dialogs and modern QML UI.
- Important symbols/configuration: Extensive coverage of `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, and declarative `qml/*` pages (history, QR code, editing, starring, filtering).
- Dependencies/integration role: Localizes clipboard-history policy, regex action system, command output behavior, shortcuts, and popup/menu interactions.
- Risks: High semantic risk around regex/action-command explanations and clipboard policy toggles; mistranslation can mislead security/privacy behavior. Mixed legacy `#~` entries indicate frequent feature churn.
- Study notes: `klipper.kcfg` entries are key for mapping settings semantics; prioritize review of tooltip/whatsthis text and destructive confirmations.

## `sources/desktop/plasma-workspace/po/da/krdb.po`
- Purpose: Danish localization for KRDB-generated config header text.
- Important symbols/configuration: One active multi-line comment template in `krdb.cpp`.
- Dependencies/integration role: User-facing metadata in generated config fragments.
- Risks: Tiny surface, low functional risk.
- Study notes: Historical removed text shows older GTK color-override guidance that may matter for migration docs.

## `sources/desktop/plasma-workspace/po/da/krunner.po`
- Purpose: Danish localization for KRunner app and shell (`main.cpp`, `view.cpp`, `qml/RunCommand.qml`).
- Important symbols/configuration: CLI flags (`-c`-style clipboard query behavior, plugin filtering/listing), search placeholders, configure/pin/recent-query UI.
- Dependencies/integration role: Connects command-line invocation, plugin discovery, and QML runner UX.
- Risks: CLI/help strings must stay precise; outdated phrasing can break user understanding of options.
- Study notes: Good source to map KRunner startup modes and plugin-scoped search behavior.

## `sources/desktop/plasma-workspace/po/da/ksmserver.po`
- Purpose: Danish localization for Plasma session manager/logout flow.
- Important symbols/configuration: Startup access checks, session-management description, restore/lock/remote flags, runtime notifications from `logout.cpp`, `main.cpp`, `server.cpp`.
- Dependencies/integration role: Covers XSMP/session lifecycle messaging and resource-exhaustion warnings for app restore/management.
- Risks: Errors/warnings are operationally important; wording clarity affects troubleshooting.
- Study notes: Active strings emphasize modern resource exhaustion handling; `#~` block preserves older shutdown dialog vocabulary.

## `sources/desktop/plasma-workspace/po/da/libkicker.po`
- Purpose: Danish localization for launcher/menu backend models (Kickoff/Kicker-related libraries).
- Important symbols/configuration: Actions (`actionlist.cpp`), app entries, recent/favorites/root/system models, runner/system entries.
- Dependencies/integration role: Central to app-menu UX: pinning, hiding/unhiding apps, recent usage buckets, system power/session actions.
- Risks: High visibility and action-heavy labels; mistranslations can confuse destructive/organizational actions.
- Study notes: Model class names in references are a useful architecture index for menu data sources.

## `sources/desktop/plasma-workspace/po/da/libkmpris.po`
- Purpose: Danish localization for global media-control shortcut service.
- Important symbols/configuration: Shortcut titles in `kded/mprisservice.cpp` (play/pause/next/prev/seek/volume).
- Dependencies/integration role: Exposes MPRIS control actions to global shortcut system.
- Risks: Small surface; correctness matters for shortcut discoverability.
- Study notes: Good quick map of all shipped media-controller global actions.

## `sources/desktop/plasma-workspace/po/da/libkworkspace.po`
- Purpose: Danish localization for display manager/session-location descriptors.
- Important symbols/configuration: Session labels in `kdisplaymanager.cpp` (TTY/X login, remote host, unused session slots).
- Dependencies/integration role: Used in user/session switcher context.
- Risks: Old revision (2021) may miss newer session terminology.
- Study notes: Strings reveal canonical formatting patterns (`user: session type`, `session (location)`).

## `sources/desktop/plasma-workspace/po/da/libnotificationmanager.po`
- Purpose: Danish localization for notification/job progress framework.
- Important symbols/configuration: Job progress pluralized templates in `job_p.cpp`, unread-summary messages in `notifications.cpp`, crash/job notices in `jobsmodel*`.
- Dependencies/integration role: Shared notification text for file jobs and Do Not Disturb summaries across Plasma.
- Risks: Plural/context accuracy is important; ambiguous “item/file” mappings can degrade clarity.
- Study notes: Review `msgctxt` carefully; this file is a core linguistic dependency for many notification surfaces.

## `sources/desktop/plasma-workspace/po/da/oom_notifier.po`
- Purpose: Danish localization for out-of-memory kill notifications.
- Important symbols/configuration: User/service OOM kill messages and restart action in `module.cpp`.
- Dependencies/integration role: Communicates kernel-initiated process termination and suggested mitigation.
- Risks: High diagnostic importance; language must clearly distinguish app vs background service cases.
- Study notes: Tiny file but operationally sensitive.

## `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.activitybar.po`
- Purpose: Danish localization for Activity Bar applet.
- Important symbols/configuration: Activity switching tooltip and context-menu actions in `qml/main.qml`.
- Dependencies/integration role: Integrates with Activity Manager and Activities settings entry points.
- Risks: Minor UX risk; includes at least one apparent typo (“håndtør”).
- Study notes: Small, easy candidate for terminology cleanup.

## `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.analogclock.po`
- Purpose: Danish localization for analog clock applet and config UI.
- Important symbols/configuration: Appearance/general toggles (seconds hand, timezone) and runtime tooltip in `qml/*`.
- Dependencies/integration role: User-facing clock configuration and hover status.
- Risks: Old revision date (2024) vs newer POT; likely low but check for missing/new keys.
- Study notes: Straightforward settings vocabulary; keep aligned with digital/calendar applets.

## `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.appmenu.po`
- Purpose: Danish localization for global application-menu applet.
- Important symbols/configuration: Search labels, appearance options, multi-screen behavior, and usage tip in `appmenumodel.cpp`/`qml/*`.
- Dependencies/integration role: Connects appmenu model state with panel widget configuration.
- Risks: Option labels must be precise to avoid behavior misunderstanding.
- Study notes: Includes modern ellipsis and context-tagged strings; good quality baseline for similar applets.

## `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.calendar.po`
- Purpose: Danish localization for calendar applet configuration.
- Important symbols/configuration: Week numbers and compact icon mode toggles in `qml/configGeneral.qml`.
- Dependencies/integration role: Governs compact/expanded calendar display semantics.
- Risks: Very old revision (2019) compared to POT (2026) implies stale coverage risk.
- Study notes: Validate untranslated/new options first in runtime QA.

## `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.cameraindicator.po`
- Purpose: Danish localization for camera usage indicator applet.
- Important symbols/configuration: Camera state strings (active/idle/error/creating/suspended/unknown), plural tooltip for active cameras.
- Dependencies/integration role: Privacy/status indicator for camera resource usage.
- Risks: Status wording needs consistency and urgency clarity for privacy-sensitive UI.
- Study notes: Good minimal state-machine vocabulary reference.

## `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.clipboard.po`
- Purpose: Danish localization for Clipboard applet shell UI.
- Important symbols/configuration: Main labels (`Clipboard Contents`, empty state, clear history, configure action) in `qml/main.qml`.
- Dependencies/integration role: Front applet layer over Klipper/history backend.
- Risks: Small active set; removed `#~` block shows prior richer features now sourced elsewhere.
- Study notes: Check consistency with `klipper.po` terminology.

## `sources/desktop/plasma-workspace/po/da/plasma_applet_org.kde.plasma.devicenotifier.po`
- Purpose: Danish localization for removable-device notifier applet and actions.
- Important symbols/configuration: Mount/eject/remove/check/repair action labels, auth and busy errors, per-device status text, and view filters (`Removable/Non Removable/All`).
- Dependencies/integration role: Spans C++ action/message layer (`actions/*`, `messageinfo.cpp`) and QML device list UX (`qml/*`), including automounter settings link.
- Risks: Safety-critical phrasing for unplug/removal and repair; a few visible typos/capitalization issues can reduce trust (`TJek`, wording inconsistencies).
- Study notes: Prioritize review of states where user action could cause data loss (transfer-in-progress, unsafe removal, authorization failures).

