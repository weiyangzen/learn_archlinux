# Research: sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012813-d98a498a5764`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/gl/kfontinst.po`
- **Purpose:** Galician localization for KDE font management stack (`kfontinst`): installer, printer, viewer, KCM, KIO font protocol, and font preview components.
- **Important symbols/config:** Covers install scope prompts (personal vs system), duplicate-font workflow, enable/disable/move/delete actions, backend error mapping, Unicode block/script labels, font style/weight constants, and preview sample strings.
- **Dependencies/integration role:** String references span `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`; this file is central for all user-visible font-management UX in Plasma.
- **Risks:** Very large surface area increases drift risk; mixed HTML/KUIT markup and placeholders (`%1`, `%2`, plural forms) require strict placeholder fidelity; some legacy obsolete entries indicate ongoing churn.
- **Study notes:** Prioritize QA on high-impact flows: install/move/delete/enable, backend failure messages, and Unicode preview labels; check consistency of “font” terminology across KCM/KIO/viewer paths.

## `sources/desktop/plasma-workspace/po/gl/kio_applications.po`
- **Purpose:** Localization for KIO `applications:/` virtual directory labels/errors.
- **Important symbols/config:** `Applications`, `Programs`, and unknown-folder error.
- **Dependencies/integration role:** Tied to `kio_applications.cpp`; affects app-browser/folder naming in KIO consumers.
- **Risks:** Very small file but old PO revision vs newer POT suggests potential missing strings.
- **Study notes:** Verify if new upstream keys exist beyond the 3 translated entries.

## `sources/desktop/plasma-workspace/po/gl/kio_desktop.po`
- **Purpose:** Localization for desktop-folder KIO naming.
- **Important symbols/config:** Single key `Desktop Folder`.
- **Dependencies/integration role:** `kio_desktop.cpp`; impacts filesystem/places UI labeling.
- **Risks:** Minimal coverage; stale PO revision likely means untranslated additions if upstream grew.
- **Study notes:** Quick sync candidate; low complexity.

## `sources/desktop/plasma-workspace/po/gl/klipper.po`
- **Purpose:** Major localization file for Klipper (clipboard manager) UI, config dialogs, actions/regex commands, history, and QML applet pages.
- **Important symbols/config:** Clipboard/selection sync semantics, history policies (text/non-text), action popup behavior/timeouts, command output handling, starred/history filters, QR page strings.
- **Dependencies/integration role:** References C++ (`configdialog`, `editactiondialog`, `historymodel`, `klipper`) + QML (`declarative/qml/*`) + `klipper.kcfg` config schema.
- **Risks:** Contains untranslated/fuzzy new entries (e.g., some QR copy/status, starred/history labels); high placeholder/markup density (`@info`, `<interface>`, `<shortcut>`) raises formatting break risk.
- **Study notes:** Focus review on newly added starred-item and QR-copy UX, then on config explanatory text accuracy (selection vs clipboard semantics are easy to mistranslate).

## `sources/desktop/plasma-workspace/po/gl/krdb.po`
- **Purpose:** Localization for `krdb` generated header comments.
- **Important symbols/config:** Startup-generated comment text (`# created by KDE Plasma, %1`).
- **Dependencies/integration role:** `krdb.cpp`; affects generated config/comment output.
- **Risks:** Small file; obsolete block suggests prior GTK-color guidance text was removed upstream.
- **Study notes:** Ensure `%1` date/version insertion still reads naturally in Galician comments.

## `sources/desktop/plasma-workspace/po/gl/krunner.po`
- **Purpose:** Localization for KRunner executable and main QML interface.
- **Important symbols/config:** CLI options (`-c`, plugin listing/filter), “available plugins” header, search placeholder variants, pin/keep-open/recent-queries actions.
- **Dependencies/integration role:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`; impacts command-line and launcher UI.
- **Risks:** PO revision older than POT; likely missing newer strings (some appear fuzzy/obsolete).
- **Study notes:** Validate CLI wording precision and plugin-filter phrasing; these strings are user-facing for scripting/automation users.

## `sources/desktop/plasma-workspace/po/gl/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (`ksmserver`): startup diagnostics, logout/session state, resource exhaustion notifications.
- **Important symbols/config:** Read/write access failures, locked/no-lock start modes, remote connections, XSMP description, app/session resource exhaustion notices.
- **Dependencies/integration role:** `logout.cpp`, `main.cpp`, `server.cpp`; surfaces critical session reliability messages.
- **Risks:** High severity if mistranslated because messages guide recovery/reporting; includes notification text with executable lists and app names.
- **Study notes:** Check clarity of failure diagnostics and “resource exhausted” wording; these are incident-response messages.

## `sources/desktop/plasma-workspace/po/gl/libkicker.po`
- **Purpose:** Localization for launcher/menu backend (`libkicker`): app actions, recents/favorites, system/session entries.
- **Important symbols/config:** Context-menu actions (pin, add to panel/desktop, uninstall/manage add-ons), recents taxonomy (files/places/apps/folders), power/session actions.
- **Dependencies/integration role:** Covers multiple models/entries (`actionlist`, `appsmodel`, `computermodel`, `recentusagemodel`, `rootmodel`, `systementry`).
- **Risks:** Several fuzzy/new strings around “Recent Places / Forget Folder / Forget All Folders”; taxonomy consistency can regress UX coherence.
- **Study notes:** Normalize “recent vs often used” terms across root sections and actions; verify system action labels match broader Plasma terminology.

## `sources/desktop/plasma-workspace/po/gl/libkmpris.po`
- **Purpose:** Localization for global media control shortcut category and action names.
- **Important symbols/config:** Shortcut titles for play/pause/next/previous/seek ±5s/±30s/stop/volume.
- **Dependencies/integration role:** `kded/mprisservice.cpp`; appears in global shortcuts UI.
- **Risks:** New seek-related entries are fuzzy; directional wording must be unambiguous.
- **Study notes:** Verify consistency between short title style and existing media shortcut vocabulary.

## `sources/desktop/plasma-workspace/po/gl/libkworkspace.po`
- **Purpose:** Localization for display/session descriptors in workspace library.
- **Important symbols/config:** TTY/X login status strings, remote host formatting, session/location composites.
- **Dependencies/integration role:** `kdisplaymanager.cpp`; shown in user/session selection and status views.
- **Risks:** Context-sensitive `msgctxt` strings rely on exact format interpretation.
- **Study notes:** Confirm `%1/%2` order remains natural for “user: session/location” constructions.

## `sources/desktop/plasma-workspace/po/gl/libnotificationmanager.po`
- **Purpose:** Localization for notification manager internals: unread summaries, job progress phrases, crash notices.
- **Important symbols/config:** Complex pluralized transfer progress templates (`%1/%2/%3`), unread notification summary during DND, “Show Notifications” action.
- **Dependencies/integration role:** `abstractnotificationsmodel`, `job_p`, `jobsmodel`, `notifications.cpp`.
- **Risks:** Placeholder-heavy progress grammar is fragile; one fuzzy new action string indicates pending translation QA.
- **Study notes:** Test pluralization with file/item variants and mixed “to location” forms; these are frequently displayed and easy to spot if awkward.

## `sources/desktop/plasma-workspace/po/gl/oom_notifier.po`
- **Purpose:** Localization for low-memory/OOM notification module.
- **Important symbols/config:** “Memory Shortage Avoided”, app/service terminated by kernel, restart action.
- **Dependencies/integration role:** `module.cpp`; used for critical system-health notifications.
- **Risks:** High user-impact messaging; must clearly distinguish foreground app vs background service termination.
- **Study notes:** Ensure advisory text (“close unused apps/tabs”) remains concise and actionable.

## `sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Localization for Activity Bar applet.
- **Important symbols/config:** Switch activity action, context menu entries for activity manager/config.
- **Dependencies/integration role:** `qml/main.qml`; affects panel widget interactions.
- **Risks:** Low complexity; accelerator key (`&`) must remain valid.
- **Study notes:** Confirm activity naming style aligns with other Plasma activity UIs.

## `sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock applet config and tooltip.
- **Important symbols/config:** Show seconds hand, show time zone, combined current time/date tooltip.
- **Dependencies/integration role:** `qml/config*.qml`, `qml/main.qml`.
- **Risks:** Stale PO vs newer POT may miss newer options.
- **Study notes:** Validate tooltip punctuation/time-date readability in compact contexts.

## `sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global application-menu applet.
- **Important symbols/config:** Search label/placeholder, single-button/full-menu options, cross-screen menu display option.
- **Dependencies/integration role:** `appmenumodel.cpp`, `qml/configGeneral.qml`, delegate usage tip.
- **Risks:** One empty translation (`Show menus for apps on different screens`) appears untranslated.
- **Study notes:** Fill missing translation and verify wording around multi-screen behavior.

## `sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for Calendar applet configuration.
- **Important symbols/config:** Calendar version mode, week numbers, compact icon content mode (day vs week number).
- **Dependencies/integration role:** `qml/configGeneral.qml`.
- **Risks:** Very old PO revision implies likely drift with modern calendar features.
- **Study notes:** Reconcile terminology for “compact version” and icon content to avoid ambiguity.

## `sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Localization for camera usage indicator applet.
- **Important symbols/config:** Per-camera in-use status, camera state machine labels (active/idle/error/creating/suspended/unknown), tooltip pluralization.
- **Dependencies/integration role:** `qml/main.qml`, `qml/FullRepresentation.qml`.
- **Risks:** Status labels include punctuation style differences; consistency matters for compact notifications.
- **Study notes:** Check plural tooltip and state terms against other hardware-indicator applets.

## `sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Minimal applet-level localization for clipboard widget shell (not full Klipper internals).
- **Important symbols/config:** Empty-state label, clear history action, open configuration.
- **Dependencies/integration role:** `qml/main.qml` for clipboard applet.
- **Risks:** PO old relative to POT; many moved/obsolete strings suggest feature migration to Klipper domain.
- **Study notes:** Confirm current applet strings are complete and aligned with `klipper.po` terminology.

## `sources/desktop/plasma-workspace/po/gl/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier applet and storage actions.
- **Important symbols/config:** Mount/open/eject/safely remove, filesystem check/repair flow, authorization errors, busy-device diagnostics, “Remove All”, section filters (removable/non-removable/all).
- **Dependencies/integration role:** C++ actions/message layer (`actions/*`, `messageinfo.cpp`) + QML UI (`DeviceItem`, `FullRepresentation`, `main.qml`).
- **Risks:** Multiple new/fuzzy/empty translations (e.g., “Check for Errors”, “Unknown error type”, device-check status text); error-path clarity is crucial for safe device handling.
- **Study notes:** Prioritize translation completion for repair/check workflow and permission/busy errors; verify short progressive-status strings fit narrow UI surfaces.

