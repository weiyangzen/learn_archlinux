# Research: sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012771-6b19501335a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/en_GB/kfontinst.po`
- **Purpose:** en_GB localisation for KDE Font Installer stack (`apps/*`, `kcmfontinst/*`, `kio/KioFonts`, `lib/*`, `viewpart/*`).
- **Important symbols/config:** Rich use of `msgctxt`, plural forms, and many HTML/KUIT strings; header shows `Plural-Forms: nplurals=2; plural=n != 1;`.
- **Dependencies:** KDE i18n pipeline (`kde-format`), Fontconfig-facing UI/backend strings, KIO fonts protocol messages.
- **Integration role:** Provides all user-facing text for font install/enable/disable/move/print flows, duplicate scanning, Unicode preview blocks/scripts.
- **Risks:** Very large catalog increases placeholder/markup mismatch risk (`%1`, `%2`, `<b>`, `<i>`, `<p>`); contains many obsolete `#~` entries and some historical fuzzy lines that can hide drift.
- **Study notes:** Good file to map end-to-end font-management UX states and backend error taxonomy from only translation keys.

### `sources/desktop/plasma-workspace/po/en_GB/kio_applications.po`
- **Purpose:** en_GB strings for `kio_applications` worker.
- **Important symbols/config:** Minimal active strings (`Applications`, `Programs`, unknown-folder error); very old `PO-Revision-Date` vs newer POT date.
- **Dependencies:** KIO applications protocol implementation.
- **Integration role:** Labels virtual folder browsing of app entries.
- **Risks:** Staleness likely due old revision metadata; low surface but easy to miss newly added strings.
- **Study notes:** Small, high-signal file for checking catalog freshness practices.

### `sources/desktop/plasma-workspace/po/en_GB/kio_desktop.po`
- **Purpose:** en_GB localisation for `kio_desktop`.
- **Important symbols/config:** Single active message: `Desktop Folder`.
- **Dependencies:** KIO desktop worker.
- **Integration role:** Names desktop virtual path/folder in UI.
- **Risks:** Single-string files can silently fall out of sync if source meaning changes.
- **Study notes:** Useful as a minimal PO example.

### `sources/desktop/plasma-workspace/po/en_GB/klipper.po`
- **Purpose:** en_GB localisation for Klipper (clipboard manager) C++ and QML UI.
- **Important symbols/config:** Covers config pages, action/command dialogs, history model, `klipper.kcfg` entries, and applet UI; heavy `msgctxt` use for UX specificity.
- **Dependencies:** Plasma applet QML, Klipper core, KConfig (`.kcfg`) metadata.
- **Integration role:** Drives clipboard history UX, action popup behavior, regex-based commands, QR code view/edit/star features.
- **Risks:** Several new entries are empty or fuzzy (`Copy`, `Starred Only`, star actions, tooltip sizes, starred-item prompts), indicating incomplete translation and possible mixed-locale UI.
- **Study notes:** Strong source for understanding selection-vs-clipboard semantics and policy knobs exposed to users.

### `sources/desktop/plasma-workspace/po/en_GB/krdb.po`
- **Purpose:** en_GB strings for `krdb` (resource/database sync text snippets).
- **Important symbols/config:** Active content is generated comment header text for config output.
- **Dependencies:** Plasma theme/color propagation tooling.
- **Integration role:** User-visible comment block in generated config files.
- **Risks:** Old revision date; obsolete text mentions GTK color override behavior no longer active in current entries.
- **Study notes:** Mostly maintenance-level; low functional risk.

### `sources/desktop/plasma-workspace/po/en_GB/krunner.po`
- **Purpose:** en_GB localisation for KRunner executable and QML interface.
- **Important symbols/config:** CLI option help (`-c`, plugin filtering/listing), QML placeholders, “Configure/Pin/Keep Open”, recent-query labels.
- **Dependencies:** KRunner core, plugin system, QML frontend.
- **Integration role:** Text for command-line usage and runtime launcher/search UI.
- **Risks:** Needs strict placeholder preservation (`%1`) and context fidelity for search placeholders.
- **Study notes:** Useful for mapping CLI flags to visible runtime states.

### `sources/desktop/plasma-workspace/po/en_GB/ksmserver.po`
- **Purpose:** en_GB localisation for Plasma session manager (`ksmserver`).
- **Important symbols/config:** Startup diagnostics, access errors, session flags (restore, remote, locked, no lockscreen), resource-exhaustion notifications.
- **Dependencies:** Session management (XSMP), logout flow, notification layer.
- **Integration role:** Communicates boot/session failure conditions and session control semantics.
- **Risks:** Operationally sensitive messaging; wording clarity matters during startup failures.
- **Study notes:** Strings expose modern session-resource exhaustion handling and app blame reporting.

### `sources/desktop/plasma-workspace/po/en_GB/libkicker.po`
- **Purpose:** en_GB localisation for launcher/menu models (`libkicker`) used by app menu-style plasmoids.
- **Important symbols/config:** Actions for pinning, desktop/panel add, recent usage categories, system/session entries, “forget” actions.
- **Dependencies:** App models (`appsmodel`, `recentusagemodel`, `rootmodel`), system actions.
- **Integration role:** Defines category/action labels in launcher UIs.
- **Risks:** Multiple fuzzy/empty new strings (`Folders`, `Recent Places`, forget-all variants) may produce untranslated items.
- **Study notes:** Good for tracing launcher information architecture (Favorites, Recent, Power/Session).

### `sources/desktop/plasma-workspace/po/en_GB/libkmpris.po`
- **Purpose:** en_GB strings for global media control shortcuts via MPRIS service.
- **Important symbols/config:** Shortcut labels for play/pause/next/previous/seek/volume.
- **Dependencies:** KDED MPRIS service, global shortcut system.
- **Integration role:** Names shortcut actions shown in settings/UI.
- **Risks:** Seek-forward/backward entries are fuzzy and currently copied from wrong old strings, likely mislabeled.
- **Study notes:** Small but correctness-critical for shortcut discoverability.

### `sources/desktop/plasma-workspace/po/en_GB/libkworkspace.po`
- **Purpose:** en_GB localisation for workspace/session display manager helper text.
- **Important symbols/config:** Session/TTY/X-login formatting with context-driven templates.
- **Dependencies:** `kdisplaymanager` session enumeration.
- **Integration role:** Labels sessions/users/locations in display-management UIs.
- **Risks:** Format-string ordering (`%1`, `%2`) must stay intact.
- **Study notes:** Compact file with high context reliance (`msgctxt` disambiguation).

### `sources/desktop/plasma-workspace/po/en_GB/libnotificationmanager.po`
- **Purpose:** en_GB strings for notification/job progress models.
- **Important symbols/config:** Pluralized copy-progress phrases, DND unread summary notification texts.
- **Dependencies:** Notification manager core, jobs model.
- **Integration role:** Human-readable progress and unread-notification summaries.
- **Risks:** Several active entries are empty (`Unread Notification(s)`, DND summary, “Show Notifications”), causing fallback/blank UI risk.
- **Study notes:** Check plural grammar and item/file wording consistency (some contexts mix “file” vs “item”).

### `sources/desktop/plasma-workspace/po/en_GB/oom_notifier.po`
- **Purpose:** en_GB localisation for OOM kill notifier module.
- **Important symbols/config:** Title/info texts and “Restart Application” action.
- **Dependencies:** Kernel OOM event reporting, Plasma notifications/actions.
- **Integration role:** User guidance after kernel terminates app/service due to low memory.
- **Risks:** High user-impact context; must clearly distinguish app vs background service paths.
- **Study notes:** Small, modern module with actionable recovery messaging.

### `sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** en_GB strings for Activity Bar applet.
- **Important symbols/config:** Activity switch tooltip and context menu actions.
- **Dependencies:** Activities subsystem and applet QML.
- **Integration role:** Activity switching and navigation affordances.
- **Risks:** Low; mostly static labels.
- **Study notes:** Minimal applet catalog.

### `sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** en_GB localisation for analog clock applet/config.
- **Important symbols/config:** Appearance/general options, tooltip with current time/date.
- **Dependencies:** Clock applet QML/config pages.
- **Integration role:** Settings labels and runtime tooltip text.
- **Risks:** Old PO revision compared to newer POT date suggests potential missing new strings.
- **Study notes:** Straightforward configuration vocabulary.

### `sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** en_GB strings for global application menu applet.
- **Important symbols/config:** Search UI, single-button/full-menu options, multi-screen menu behavior.
- **Dependencies:** App menu model/QML.
- **Integration role:** Controls and labels for top-level app menu presentation.
- **Risks:** One active empty translation (`Show menus for apps on different screens`) may surface untranslated text.
- **Study notes:** Useful for tracking multi-display behavior exposure in UI.

### `sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** en_GB localisation for calendar applet config.
- **Important symbols/config:** Week-number options and compact icon content mode.
- **Dependencies:** Calendar applet QML/config UI.
- **Integration role:** Labels for calendar display preferences.
- **Risks:** Very old PO revision; likely lagging newer source additions.
- **Study notes:** Small settings-focused catalog.

### `sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** en_GB strings for camera usage indicator applet.
- **Important symbols/config:** Per-camera status labels and pluralized tooltip for active camera count.
- **Dependencies:** Camera/pipewire-like state provider + applet QML.
- **Integration role:** Privacy/status visibility for camera usage.
- **Risks:** State vocabulary must stay consistent with backend enum states.
- **Study notes:** Clean, modern status-centric localization.

### `sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** en_GB strings for clipboard applet shell UI.
- **Important symbols/config:** Empty-state text, clear history, configure action.
- **Dependencies:** Clipboard applet QML and Klipper backend integration.
- **Integration role:** Top-level clipboard widget labels (separate from full Klipper catalog).
- **Risks:** Limited active coverage; many older feature strings now obsolete in this file.
- **Study notes:** Acts as thin wrapper vocabulary around richer `klipper.po`.

### `sources/desktop/plasma-workspace/po/en_GB/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** en_GB localisation for removable device notifier applet and actions.
- **Important symbols/config:** Mount/eject/remove/open/fix/check actions; detailed error/status messages; device list filters and popup behavior.
- **Dependencies:** Solid/storage actions, notifier QML, authorization/error reporting layers.
- **Integration role:** Core UX for removable media lifecycle and diagnostics.
- **Risks:** Multiple new strings are empty/fuzzy (error-check/repair flow, unknown error, “Try to Fix”, “Checking…”, etc.), so new filesystem-repair features may show mixed or incorrect text.
- **Study notes:** High-change file reflecting recent shift from basic mount/eject to health-check/repair workflows.

